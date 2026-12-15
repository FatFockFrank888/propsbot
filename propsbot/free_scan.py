"""Skanning med öppna källor (Kambi-bolagen + Pinnacle), utan krediter.

Flöde per körning:
1. Lista kommande matcher från Kambi (en offering räcker – alla Kambi-bolag har samma matcher).
2. Hämta spelarprops från varje Kambi-bolag (Unibet, Paf, ATG, LeoVegas …).
3. Hämta Pinnacles matcher i samma ligor, para ihop med Kambi-matcherna och hämta props.
4. Para ihop spelarnamn mellan källorna.
5. (Valfritt) The Odds API som komplement om use_the_odds_api = true.
6. Utvärdera: bästa spelbara pris mot konsensus från de ANDRA källorna (Pinnacle väger tyngst).
7. Skriv CSV, logga i SQLite, skicka mobilnotis för nya spelbara ben.

Allt som går fel per källa skrivs i diagnos/diagnos.txt, och råsvar sparas i diagnos/
så att tolkningen kan rättas om ett bolag ändrar format.
"""
from __future__ import annotations

import json
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path

from .config import Config
from .models import OddsQuote
from .notify import SeenStore, send
from .pipeline import MARKET_LABEL
from .scan import ScanRow, evaluate_event_market_only, format_scan, load_settings, write_csv
from .sources.http import JsonClient, SourceError
from .sources.kambi_public import KambiEvent, KambiPublic
from .sources.pinnacle_public import PinnaclePublic
from .line_adjust import evaluate_line_adjusted, kambi_match_lines, pinnacle_match_lines
from .sources.props_text import same_match, same_person
from .store import Store


SECRET_ENVS = ("PROPLINE_API_KEY", "SGO_API_KEY", "ODDS_API_KEY", "TELEGRAM_TOKEN", "SPORTSCORE_API_KEY",
               "NTFY_TOPIC", "API_FOOTBALL_KEY", "LIVESCORE")


def redact(msg: str) -> str:
    """Byter ut hemligheters värden (och deras 'strippade' form) mot ***."""
    import os
    for name in SECRET_ENVS:
        v = os.environ.get(name, "")
        for cand in {v, v.strip()}:
            if len(cand) >= 8:
                msg = msg.replace(cand, "***")
    return msg


@dataclass
class Diag:
    lines: list[str] = field(default_factory=list)
    dir: Path = Path("diagnos")

    def log(self, msg: str) -> None:
        msg = redact(msg)      # 25/11: loggen publiceras på data-grenen – hemligheter får aldrig hamna där
        print(msg)
        self.lines.append(msg)

    def raw(self, name: str, data) -> None:
        self.dir.mkdir(exist_ok=True)
        f = self.dir / f"{name}.json"
        if not f.exists() or f.stat().st_size < 50:
            f.write_text(json.dumps(data, ensure_ascii=False)[:2_000_000], encoding="utf-8")

    def save(self) -> None:
        self.dir.mkdir(exist_ok=True)
        (self.dir / "diagnos.txt").write_text(redact("\n".join(self.lines)), encoding="utf-8")


def _unify_players(quotes: list[OddsQuote], names: dict[str, str]) -> None:
    """Para ihop spelarnamn som stavas olika i olika källor (Kambi är facit)."""
    kambi_ids = {q.player_id for q in quotes if q.provider == "kambi"}
    canon: dict[str, str] = {}
    for q in quotes:
        if q.player_id in kambi_ids or q.player_id in canon:
            continue
        match = next((k for k in kambi_ids if same_person(q.player_id, k)), None)
        canon[q.player_id] = match or q.player_id
    for q in quotes:
        if q.player_id in canon:
            q.player_id = canon[q.player_id]
    for old, new in canon.items():
        if old != new and old in names:
            names.setdefault(new, names[old])


def collect(settings: dict, diag: Diag, cache_dir: Path) -> list[tuple[dict, list[OddsQuote], dict]]:
    hours = settings["hours_ahead"]
    out: list[tuple[dict, list[OddsQuote], dict]] = []
    offerings: dict[str, str] = settings["kambi_offerings"]

    # ---------------------------------------------------------------- Kambi
    kambi = KambiPublic(JsonClient(cache_dir, ttl_s=90), market=settings["kambi_market"])
    events: list[KambiEvent] = []
    working: dict[str, str] = {}
    if settings["use_kambi"]:
        for code, book in offerings.items():
            try:
                evs, raw = kambi.football_events(code, hours, settings["league_words"])
            except SourceError as e:
                diag.log(f"Kambi {book} ({code}): FEL {e}")
                continue
            if raw is None:
                diag.log(f"Kambi {book} ({code}): finns inte (404) – hoppas över")
                continue
            working[code] = book
            if not events:
                events = evs
                diag.raw(f"kambi_{code}_lista", raw)
                diag.log(f"Kambi {book} ({code}): OK, {len(evs)} matcher i valda ligor")
            else:
                diag.log(f"Kambi {book} ({code}): OK")
        events.sort(key=lambda e: e.start)
        events = events[: settings["max_kambi_events"]]
        if not working:
            diag.log("VARNING: inget Kambi-bolag svarade.")

    per_event: dict[int, tuple[dict, list[OddsQuote], dict]] = {}
    for ev in events:
        evd = {"id": f"k{ev.event_id}", "home_team": ev.home, "away_team": ev.away,
               "commence_time": ev.start, "league": ev.league}
        quotes: list[OddsQuote] = []
        names: dict[str, str] = {}
        for code, book in working.items():
            try:
                qs, nm, raw = kambi.event_props(code, book, ev, evd["id"])
            except SourceError as e:
                diag.log(f"  {ev.home} – {ev.away}: Kambi {book} FEL {e}")
                continue
            if raw is not None and qs:
                diag.raw(f"kambi_{code}_match", raw)
            if raw is not None:
                try:   # sides & totals: Kambis 1X2/total/handikapp per bolag
                    from .sides import kambi_main
                    evd.setdefault("kambi_main", {})[book] = kambi_main(raw, ev.home, ev.away)
                except Exception:  # noqa: BLE001
                    pass
            if raw is not None and "kambi_lines" not in evd:
                kl = kambi_match_lines(raw)
                if kl:
                    evd["kambi_lines"] = kl
            quotes += qs
            names.update(nm)
        per_event[ev.event_id] = (evd, quotes, names)

    # -------------------------------------------------------------- Pinnacle
    if settings["use_pinnacle"] and per_event:
        try:
            pin = PinnaclePublic(JsonClient(cache_dir, ttl_s=60, min_interval_s=0.6))
            leagues = pin.leagues(settings["pinnacle_league_words"])
            diag.log(f"Pinnacle: OK, {len(leagues)} ligor")
            pevs = []
            failed = []
            for lg in leagues:
                try:
                    pevs += pin.events(lg, hours)
                except SourceError as e:
                    failed.append(f"{lg.get('name')} ({e})")
            if failed:
                diag.log(f"Pinnacle: {len(failed)} ligor svarade inte och hoppas över: "
                         + "; ".join(failed)[:300])
            # avbrottslarm: nere om ligalistan eller alla ligor fallerar
            _pin_status(cache_dir, settings, not (leagues and len(failed) == len(leagues)),
                        "alla ligor svarade inte: " + "; ".join(failed)[:150] if failed else "")
            n_props = 0
            for kid, (evd, quotes, names) in per_event.items():
                pe = next((p for p in pevs if same_match(evd["home_team"], evd["away_team"],
                                                         evd["commence_time"], p.home, p.away,
                                                         p.start)), None)
                if not pe:
                    continue
                try:
                    qs, nm, raw = pin.event_props(pe, evd["id"])
                except SourceError as e:
                    diag.lines.append(f"  {evd['home_team']} – {evd['away_team']}: Pinnacle FEL {e}")
                    continue
                try:   # sides & totals: Pinnacle utan marginal
                    from .sides import pinnacle_main
                    evd["pin_main"] = pinnacle_main(raw.get("markets") or [], pe.matchup_id)
                except Exception:  # noqa: BLE001
                    pass
                pl = pinnacle_match_lines(raw.get("markets") or [], pe.matchup_id)
                if pl:
                    evd["pin_lines"] = pl
                trusted = set(settings.get("pinnacle_trusted_markets", []))
                qs = [q for q in qs if q.market in trusted]
                if qs:
                    diag.raw("pinnacle_match", raw)
                elif raw.get("related"):
                    diag.raw("pinnacle_match_utan_props", raw)
                n_props += len(qs)
                quotes += qs
                names.update(nm)
            n_lines = sum("pin_lines" in v[0] for v in per_event.values())
            diag.log(f"Pinnacle: {len(pevs)} matcher, matchlinjer för {n_lines} av "
                     f"{len(per_event)} Kambi-matcher, {n_props} spelarodds som används")
            from .sources.pinnacle_public import SEEN_SPECIALS
            if SEEN_SPECIALS:
                diag.lines.append("Pinnacles specialmarknader (beskrivning -> tolkning), exempel:")
                for k, v in list(SEEN_SPECIALS.items())[:60]:
                    diag.lines.append(f"  {k}  ->  {v}")
        except SourceError as e:
            diag.log(f"Pinnacle: FEL {e} (kan vara geoblockerat från er uppkoppling)")
            _pin_status(cache_dir, settings, False, str(e))
        except Exception as e:  # inofficiellt format – logga och fortsätt
            diag.log(f"Pinnacle: oväntat format ({type(e).__name__}: {e})")
            _pin_status(cache_dir, settings, False, f"oväntat format ({type(e).__name__})")
            diag.lines.append(traceback.format_exc())

    # --------------------------------------------------------- The Odds API
    if settings["use_the_odds_api"] and per_event:
        try:
            from .sources.the_odds_api import TheOddsApi, parse_props
            api = TheOddsApi(cache_dir=cache_dir)
            for sport in settings["sports"]:
                for oe in api.events(sport, hours):
                    from datetime import datetime
                    st = datetime.fromisoformat(oe["commence_time"].replace("Z", "+00:00")).timestamp()
                    hit = next((v for v in per_event.values()
                                if same_match(v[0]["home_team"], v[0]["away_team"],
                                              v[0]["commence_time"], oe["home_team"],
                                              oe["away_team"], st)), None)
                    if not hit:
                        continue
                    data = api.event_odds(sport, oe["id"], settings["prop_markets"],
                                          settings["regions"], settings["bookmakers"] or None)
                    if data:
                        qs, nm = parse_props(data)
                        for q in qs:
                            q.match_id = hit[0]["id"]
                        hit[1].extend(qs)
                        hit[2].update(nm)
            diag.log(f"The Odds API: krediter kvar {api.usage.remaining}")
        except Exception as e:
            diag.log(f"The Odds API: {e}")

    for evd, quotes, names in per_event.values():
        _unify_players(quotes, names)
        out.append((evd, quotes, names))
    return out


def player_models(evd: dict, settings: dict, pm, diag: Diag) -> dict | None:
    """Spelarmodell för båda lagen, skalad med Pinnacles väntade mål per lag."""
    from .player_model import model_probs
    try:
        hit = pm.find_upcoming(evd["home_team"], evd["away_team"], evd["commence_time"])
        if not hit:
            diag.lines.append(f"  {evd['home_team']} – {evd['away_team']}: modell – hittar inte matchen hos ESPN")
            return None
        lg, _eid, hid, aid, _ = hit
        lh, la = evd["pin_lines"].lambdas()
        out = {}
        tms = {}
        for tid, lam in ((hid, lh), (aid, la)):
            tm = pm.team(lg, tid, evd["commence_time"])
            tms[tid] = tm
            if tm:
                out.update(model_probs(tm, lam))
        try:   # F4 (skugga): motståndare och hemmaplan ovanpå per 90-modellen -> mu_fb2k / p_fb2k
            from .player_model import apply_fb2_context
            lc = pm.league_conceded(lg)
            for tid, opp, home in ((hid, aid, True), (aid, hid, False)):
                if tms.get(tid):
                    apply_fb2_context(tms[tid], tms.get(opp), home, lc, settings.get("fb2_ctx_opp_e", {}),
                                      settings.get("fb2_ctx_home_h", {}))
        except Exception as e:  # noqa: BLE001
            diag.lines.append(f"  fb2-kontext FEL {type(e).__name__}: {e}")
        n = len({k for k, _ in out})
        diag.lines.append(f"  {evd['home_team']} – {evd['away_team']}: modell {lg}, {n} spelare")
        return out or None
    except Exception as e:  # modellen får aldrig stoppa skanningen
        diag.lines.append(f"  {evd['home_team']} – {evd['away_team']}: modell FEL {type(e).__name__}: {e}")
        return None


def apply_lineups(root: Path, rows: list[ScanRow], data: list, settings: dict) -> str:
    """Spelarprops: spärr tills startelvan är känd; spelare utanför startelvan stoppas.
    Gäller spelbara ben (även modelltest). Returnerar en kort sammanfattning för loggen."""
    from .clv_signal import _block
    from .lineups import Lineups, gate
    if not settings.get("lineup_required", True):
        return "spärren avstängd"
    evds = {evd["id"]: evd for evd, _q, _n in data}
    lus = Lineups(JsonClient(root / ".cache_odds", ttl_s=480, min_interval_s=0.25))
    now = time.time()
    n_wait = n_bench = n_ok = 0
    for r in rows:
        d = r.row.decision
        if not d.playable:
            continue
        evd = evds.get(d.cand.match_id)
        if not evd:
            continue
        mtk = (evd["commence_time"] - now) / 60
        r.lu_state = "okänd"      # start = bekräftad startspelare, bänk, väntar (spärr), okänd (ingen elva att gå på)
        # Startelvan används när den finns (ESPN har matchen); annars bortser vi från den.
        lu = lus.get(evd["id"], evd["home_team"], evd["away_team"], evd["commence_time"])
        why = gate(lu, mtk, settings)
        if why:
            r.lu_state = "väntar"
            _block(d, why)
            n_wait += 1
            continue
        if lu is not None and lu.published and lu.starts(d.cand.player_name) is False:
            r.lu_state = "bänk"
            _block(d, "inte i startelvan")
            n_bench += 1
            continue
        if lu is not None and lu.published and lu.starts(d.cand.player_name):
            r.lu_state = "start"
        n_ok += 1
    return f"{n_ok} spelbara ben klara, {n_wait} väntar på startelvan, {n_bench} stoppade (inte i startelvan)"


def _pin_status(cache_dir, settings: dict, ok: bool, detail: str = "") -> None:
    """15/12: avbrottslarm för Pinnacle (telegram_bot.source_status). Får aldrig stoppa skanningen."""
    try:
        from .telegram_bot import source_status
        source_status(Path(cache_dir).parent, settings, "Pinnacle", ok, detail)
    except Exception as e:  # noqa: BLE001
        print(f"Avbrottslarm: fel {type(e).__name__}: {e}")


def scan_once(root: Path, settings_path: Path, notify: bool = True) -> list[ScanRow]:
    settings = load_settings(settings_path)
    # Alla Kambi-bolag är en leverantörsgrupp.
    settings["kambi_hint_prefixes"] = list(set(settings["kambi_hint_prefixes"])
                                           | set(settings["kambi_offerings"].values()))
    cfg = Config()
    diag = Diag(dir=root / "diagnos")
    diag.log(time.strftime("Skanning %Y-%m-%d %H:%M"))
    t0 = time.time()
    data = collect(settings, diag, root / ".cache_odds")
    # Fouls hålls utanför den vanliga kedjan (egen modell, egen testbokföring).
    fouls_data = [(evd, [q for q in qs if q.market == "fouls"], nm) for evd, qs, nm in data]
    data = [(evd, [q for q in qs if q.market != "fouls"], nm) for evd, qs, nm in data]
    if settings.get("sides_enabled", True):
        try:   # sides & totals (1X2, mål över/under, asiatiskt handikapp) mot Pinnacle
            from .sides import extra_events, run as run_sides
            try:
                extra = extra_events(settings, diag, root / ".cache_odds", {evd["id"] for evd, _q, _n in data})
            except Exception as e:  # noqa: BLE001
                diag.log(f"Sides mindre ligor: FEL {type(e).__name__}: {e}")
                extra = []
            run_sides(root, data + extra, settings, diag, notify=notify)
            if settings.get("corners_enabled", True):
                try:   # hörnmodell i bakgrunden (football-data.co.uk) mot Unibets hörnlinjer – bara testbokföring
                    from .corners import run as corners_run
                    corners_run(root, data + extra, settings, diag)
                except Exception as e:  # noqa: BLE001
                    diag.log(f"Hörnmodell: FEL {type(e).__name__}: {e}")
        except Exception as e:  # noqa: BLE001 – får aldrig stoppa skanningen
            diag.log(f"Sides/totals: FEL {type(e).__name__}: {e}")
            diag.lines.append(traceback.format_exc())
    try:   # fler bolag (William Hill, 1xBet, FanDuel, Betfair, Coolbet …) via The Odds API, inom kreditbudget
        from .sources.us_books import add_football_books
        add_football_books(root, data, settings, diag)
        try:   # PropLine: oberoende bolag (DraftKings, FanDuel, Bovada …) för spelarprops, bara referens
            from .sources.propline import add_propline
            add_propline(root, data, settings, diag)
        except Exception as e:  # noqa: BLE001
            diag.log(f"PropLine: FEL {type(e).__name__}: {str(e)[:120]}")
        try:   # OddsPapi: bet365:s spelarprops (bulk, 250 anrop/månad), standard bara datainsamling
            from .sources.oddspapi import add_oddspapi
            add_oddspapi(root, data, settings, diag)
        except Exception as e:  # noqa: BLE001
            diag.log(f"OddsPapi: FEL {type(e).__name__}: {str(e)[:120]}")
        for _evd, _qs, _nm in data:
            _unify_players(_qs, _nm)
    except Exception as e:
        diag.log(f"Fotboll extra bolag: FEL {type(e).__name__}: {str(e)[:200]}")
    diag.log(f"Tid: hämtning {time.time() - t0:.0f} s")
    t1 = time.time()
    rows: list[ScanRow] = []
    shadow_rows: list[ScanRow] = []
    hyb_rows: list[ScanRow] = []     # Spelarprops-testet: hybridmodellen (egen bokföring, inga notiser)
    margin_logged = False
    books: set[str] = set()
    store = Store(root / "propsbot.sqlite")
    try:   # nivåkalibrering mot utfall (startvärden + egna avgjorda ben), används av line_adjust
        from . import benlogg
        benlogg.load_cal(root)
    except Exception as e:  # noqa: BLE001
        diag.log(f"Nivåkalibrering: FEL {type(e).__name__}: {str(e)[:120]}")
    pm = None
    if settings.get("use_player_model"):
        from .player_model import PlayerModel
        pm = PlayerModel(JsonClient(root / ".cache_odds", ttl_s=3600, min_interval_s=0.25),
                         root / "espn", fb2_matches=settings.get("fb2_matches", 15),
                         fb2_backfill=settings.get("fb2_backfill_per_run", 150))
    # Skottmarginal mätt över alla matcher (reserv när en enskild match har för lite underlag).
    from .line_adjust import measure_margins
    all_q = [q for _, qs, _ in data for q in qs]
    global_mm = measure_margins(all_q, 0.0, cfg)
    diag.log("Marginal över alla matcher: " + global_mm.info)
    # Förpass: modellens nivåavvikelse mot marknaden per marknad (median i log-odds).
    models: dict[str, dict | None] = {}
    offsets: dict[str, float] = {}
    if pm:
        gaps: list = []
        for evd, quotes, names in data:
            if quotes and "pin_lines" in evd and "kambi_lines" in evd \
                    and not any(q.book == settings["sharp_book"] for q in quotes):
                models[evd["id"]] = player_models(evd, settings, pm, diag)
                if models[evd["id"]]:
                    evaluate_line_adjusted(evd, quotes, names, settings, cfg, time.time(),
                                           evd["pin_lines"], evd["kambi_lines"],
                                           models[evd["id"]], None, gaps, global_mm)
        from statistics import median
        for mk in {m for m, *_ in gaps}:
            g = sorted(x for m, x in gaps if m == mk)
            if len(g) >= 30:
                cut = len(g) // 5
                core = g[cut:len(g) - cut] or g
                offsets[mk] = max(-0.7, min(0.7, sum(core) / len(core)))
        diag.log("Modellens nivåavvikelse mot marknaden (log-odds, dras bort): "
                 + ", ".join(f"{k} {v:+.2f}" for k, v in sorted(offsets.items())))
    for evd, quotes, names in data:
        if not quotes:
            continue
        books |= {q.book for q in quotes}
        has_pin_props = any(q.book == settings["sharp_book"] for q in quotes)
        if has_pin_props:
            res = evaluate_event_market_only(evd, quotes, names, settings, cfg, time.time(), "fotboll")
        elif "pin_lines" in evd and "kambi_lines" in evd:
            model = models.get(evd["id"]) if pm else None
            active = settings.get("model_mode") == "aktiv"
            res, info = evaluate_line_adjusted(evd, quotes, names, settings, cfg, time.time(),
                                               evd["pin_lines"], evd["kambi_lines"],
                                               model if active else None, offsets, None, global_mm)
            if model and not active:
                # Modelltestet mäter modellen med uppmätt marginal (utan försiktighetsgolvet).
                test_settings = dict(settings, min_power_k_shots=0.0)
                shadow, _ = evaluate_line_adjusted(evd, quotes, names, test_settings, cfg, time.time(),
                                                   evd["pin_lines"], evd["kambi_lines"], model,
                                                   offsets, None, global_mm)
                shadow_rows += shadow
                try:   # Spelarprops-test 25/11: hybridelasticiteter (mitt emellan vår och brorsens modell)
                    model_h = {k: (pr.mu_hyb[k[1]], pr) for k, (_mu, pr) in model.items() if k[1] in pr.mu_hyb}
                    hyb, _ = evaluate_line_adjusted(evd, quotes, names, test_settings, cfg, time.time(),
                                                    evd["pin_lines"], evd["kambi_lines"], model_h,
                                                    offsets, None, global_mm)
                    hyb_rows += hyb
                except Exception as e:  # noqa: BLE001 – testet får aldrig stoppa skanningen
                    diag.log(f"Spelarprops-test: FEL {type(e).__name__}: {str(e)[:160]}")
            # Dubbelkoll: finns andra bolags spelarodds (William Hill, 1xBet, FanDuel …) måste
            # även de visa edge. Annars är det troligen Kambis marginal vi mäter, inte en verklig edge.
            if any(q.provider == "oddsapi" for q in quotes):
                other = evaluate_event_market_only(evd, quotes, names, settings, cfg, time.time(), "fotboll")
                p_other = {(o.row.decision.cand.player_id, o.row.decision.cand.market, o.row.decision.cand.line,
                            o.row.decision.cand.best.side): o.row.decision.cand for o in other}
                need = settings.get("min_edge_all", 0.05)
                for r in res:
                    c = r.row.decision.cand
                    oc = p_other.get((c.player_id, c.market, c.line, c.best.side))
                    if oc is None:
                        continue
                    r.sharp_ref = True
                    e2 = oc.p * c.best.odds - 1
                    if r.row.decision.playable and e2 < need:
                        d_ = r.row.decision
                        d_.playable, d_.stake = False, 0.0
                        d_.reasons.append(f"andra bolag håller inte med: edge mot dem {e2:+.1%}")
            diag.lines.append(f"  {evd['home_team']} – {evd['away_team']}: {info}")
            if "uppmätt marginal" in info and not margin_logged:
                diag.log("Exempel " + info.split("; ", 1)[-1])
                margin_logged = True
        else:
            miss = "Pinnacle" if "pin_lines" not in evd else "Kambi"
            diag.lines.append(f"  {evd['home_team']} – {evd['away_team']}: saknar matchlinjer från {miss}")
            continue
        for r in res:
            r.sharp_ref = has_pin_props
        rows += res
        for r in res:
            d = r.row.decision
            store.log_prediction(dict(
                ts=time.time(), match_id=d.cand.match_id, player_id=d.cand.player_id,
                player_name=d.cand.player_name, market=d.cand.market, line=d.cand.line,
                p_model=None, p_market=r.row.p_market, p_final=d.cand.p, w_model=0.0,
                lineup_confirmed=0, best_book=d.cand.best.book, best_odds=d.cand.best.odds,
                edge=d.cand.edge, play_from=d.play_from, playable=int(d.playable),
                shown=int(d.show), stake=d.stake, reasons="; ".join(d.reasons)))
    rows.sort(key=lambda r: -r.row.decision.cand.edge)
    if pm:
        n_fb2 = sum(1 for tm in pm._teams.values() if tm for pr in tm.players.values() if pr.fb2)
        diag.log(f"Spelarmodell per 90 (fb2, skugga): {n_fb2} spelare med takt per 90, "
                 f"{pm.store.refetched} gamla ESPN-utdrag kompletterade med minuter/position (högst "
                 f"{settings.get('fb2_backfill_per_run', 150)} per körning), ligor med positionssnitt: "
                 + (", ".join(sorted(k for k, v in pm._priors.items() if v)) or "inga än"))
    diag.log(f"Tid: modell och utvärdering {time.time() - t1:.0f} s")
    diag.log(f"Bolag med spelarodds: {', '.join(sorted(books)) or 'inga'}")
    from collections import Counter
    mc = Counter(q.market for _, qs, _ in data for q in qs)
    diag.log("Spelarodds per marknad: " + ", ".join(f"{k} {v}" for k, v in sorted(mc.items())))
    vc = Counter((q.market, q.variant) for _, qs, _ in data for q in qs if q.provider == "kambi")
    diag.log("Kambi-marknader: " + "; ".join(f"{m}={v!r}:{n}" for (m, v), n in sorted(vc.items())))
    if "pinnacle" not in books:
        diag.log("Pinnacle har inga spelarprops här – använder linjejustering mot Pinnacles matchlinjer.")
    from .clv_signal import History, apply as clv_apply
    hist = History(root / "pinnacle_historik.json")
    hist.update(rows, time.time())
    n_clv = clv_apply(rows, hist, settings)
    hist.save(time.time())
    diag.log(f"CLV-signal: {n_clv} ben släppta (Pinnacle rör sig åt vårt håll)")
    from .clv_signal import pause_live
    n_paused = pause_live(rows, settings)
    if n_paused:
        diag.log(f"Live pausat: {n_paused} spelbara ben bokförs som skuggspel")
    # Fotboll: bara de marknader vi valt (3/11: endast skott på mål). Övriga odds används
    # fortfarande för att mäta Kambis marginal, men blir aldrig spel eller bokföring.
    allowed = set(settings.get("football_markets", ["shots_on_target"]))
    rows = [r for r in rows if r.row.decision.cand.market in allowed]
    shadow_rows = [r for r in shadow_rows if r.row.decision.cand.market in allowed]
    try:   # startelvor: inget spel förrän elvan är känd, och spelaren måste starta
        n_lu = apply_lineups(root, rows + shadow_rows, data, settings)
        diag.log(f"Startelvor: {n_lu}")
    except Exception as e:  # noqa: BLE001
        diag.log(f"Startelvor: FEL {type(e).__name__}: {e}")
    playable = [r for r in rows if r.row.decision.playable and r.row.decision.show]
    from .clv_signal import final_rules, taken_players
    from .ledger import Ledger as _L
    taken = taken_players(_L(root / "bokforing_v3.json"))
    nr = final_rules(rows, settings, hist, "fotboll", taken)
    nt = final_rules(shadow_rows, settings, None, "", taken_players(_L(root / "bokforing_modell_v4.json")))
    diag.log(f"Spelregler: stoppade {nr} (modelltest {nt})")
    # Fotboll LIVE: insatsen följer styrkan 1–10u (strength.py, som NBA) men skalas med football_kelly_scale
    # (0,5 = halva storleken) tills CLV har visats, och högst football_live_max_units (10u, samma tak som NBA).
    scale = settings.get("football_kelly_scale", 0.5)
    from .graduation import check as _grad
    from .ledger import Ledger as _L2
    # CLV mot skarp stängning (Pinnacle-referensen), inte mot Unibets eget stängningsodds
    _clv = [b["clv_skarp_pp"] for b in _L2(root / "bokforing_v3.json").counted
            if b.get("clv_skarp_pp") is not None and b.get("avspark") and b["avspark"] < time.time()]
    if settings.get("football_live", False) and _grad(root, "fotboll_props", _clv, settings, "Fotbollsprops", notify, diag.log):
        scale = 1.0   # bevisad CLV: full ¼ Kelly som NBA
    cap_u = settings.get("football_live_max_units", 10)
    from .strength import sharp_signal, units_from
    for r in rows:
        d = r.row.decision
        if d.playable and d.stake:
            p_m = getattr(r.row, "p_model", None)
            me = p_m * d.cand.best.odds - 1 if p_m is not None and p_m == p_m else None
            u = units_from(d.cand.edge, me, sharp_signal("; ".join(d.reasons)), cap=cap_u)
            d.stake = max(1, round(u * scale)) * 0.002
    playable = [r for r in rows if r.row.decision.playable and r.row.decision.show]
    if pm:
        n_mod = sum(1 for r in rows if r.row.p_model == r.row.p_model)  # inte NaN
        n_mod_t = sum(1 for r in shadow_rows if r.row.p_model == r.row.p_model)
        act = settings.get("model_mode") == "aktiv"
        diag.log(f"Spelarmodell ({'aktiv: styr spelen' if act else 'testläge: styr inte spelen'}): "
                 f"{n_mod} av {len(rows)} huvudben, {n_mod_t} av {len(shadow_rows)} testben har modell, "
                 f"{pm.store.fetched} nya matcher hämtade från ESPN")
    for label_, rr in (("marknad", rows), ("modelltest", shadow_rows)):
        for mk in ("goal", "assist", "shots_on_target", "shots"):
            es = sorted((r.row.decision.cand.edge for r in rr
                         if r.row.decision.cand.market == mk and r.row.decision.show), reverse=True)
            if es:
                diag.log(f"Bästa edge {label_} {mk}: " + ", ".join(f"{e:+.1%}" for e in es[:3])
                         + f" (av {len(es)} ben)")
    diag.log(f"{len(playable)} spelbara ben.")
    for r in playable:
        c, d = r.row.decision.cand, r.row.decision
        diag.log(f"SPEL: {r.match} ({r.kickoff} UTC) | {c.player_name} | "
                 f"{MARKET_LABEL.get(c.market, c.market)} över {c.line} | {c.best.book} {c.best.odds:.2f} | "
                 f"Kambi rättvis {r.row.p_market:.1%} -> justerad {c.p:.1%} | edge {c.edge:.1%} | "
                 f"spela från {d.play_from:.2f} | {'; '.join(d.reasons)}")
    if not __import__("os").environ.get("GITHUB_ACTIONS"):   # CSV bara vid lokal körning
        out_dir = root / "resultat"
        out_dir.mkdir(exist_ok=True)
        write_csv(rows, out_dir / f"spel_{time.strftime('%Y%m%d_%H%M')}.csv", settings["bankroll"], False)
    # ---- bokföring, stängningsodds, rättning och webbsida
    from .export import write_site
    from .ledger import Ledger
    from .results import settle_open
    def _skarp(lg):   # CLV mot skarp stängning (Pinnacle-referensen), även bakåt
        try:
            from .skarp_clv import refresh as skarp_refresh
            skarp_refresh((lg,), hist.d, time.time(), [q for _e, qs, _n in data for q in qs])
        except Exception as e:  # noqa: BLE001 – får aldrig stoppa skanningen
            diag.log(f"Skarp stängning: FEL {type(e).__name__}: {e}")
    ledger = Ledger(root / "bokforing_v3.json")   # v3: ren start 3/11 (bara skott på mål, nya regler)
    evd_by_id = {evd["id"]: evd for evd, _, _ in data}
    new_bets = ledger.record(rows, evd_by_id)
    ledger.update_closing(rows, time.time())
    if settings.get("football_live", False):   # lagnyheter: startelvan för öppna LIVE-spel
        from .lineups import Lineups
        from .news import football_status_fn, recheck
        recheck(ledger, football_status_fn(Lineups(JsonClient(root / ".cache_odds", ttl_s=480, min_interval_s=0.25)),
                                           settings), settings, "Fotboll", notify, diag.log)
    try:
        for line in settle_open(ledger, JsonClient(root / ".cache_odds", ttl_s=900)):
            diag.log(line)
    except Exception as e:  # rättningen får aldrig stoppa skanningen
        diag.log(f"Rättning: oväntat fel {type(e).__name__}: {e}")
    _skarp(ledger)
    ledger.save()
    diag.log(f"Bokförda nya spel: {len(new_bets)}")
    # Skuggspel: ben med minst 2 % edge inom oddsramen som stoppades av reglerna.
    shadow_ledger = Ledger(root / "bokforing_skugga_v4.json")
    new_shadow = shadow_ledger.record(
        rows, evd_by_id,
        predicate=lambda r: (not r.row.decision.playable and r.row.decision.show
                             and (r.row.decision.cand.edge >= 0.02
                                  or any("live pausat" in x for x in r.row.decision.reasons))
                             and not any("kunde inte mätas" in x for x in r.row.decision.reasons)))
    shadow_ledger.update_closing(rows, time.time())
    try:
        settle_open(shadow_ledger, JsonClient(root / ".cache_odds", ttl_s=900))
    except Exception as e:
        diag.log(f"Rättning (skuggspel): {type(e).__name__}: {e}")
    _skarp(shadow_ledger)
    shadow_ledger.save()
    diag.log(f"Skuggspel: {len(new_shadow)} nya bokförda (stoppade av reglerna, minst 2 % edge)")
    test_ledger = Ledger(root / "bokforing_modell_v4.json")   # v4: ren start 3/11
    new_test = test_ledger.record(shadow_rows, evd_by_id)
    test_ledger.update_closing(shadow_rows, time.time())
    try:
        settle_open(test_ledger, JsonClient(root / ".cache_odds", ttl_s=900))
    except Exception as e:
        diag.log(f"Rättning (modelltest): {type(e).__name__}: {e}")
    _skarp(test_ledger)
    test_ledger.save()
    try:   # Spelarprops-test: alla ben med minst 2 % edge under hybridmodellen, bara startande spelare
        from .spelarprops import record_hyb
        record_hyb(root, hyb_rows, shadow_rows, evd_by_id, data, settings, diag, skarp=_skarp)
    except Exception as e:  # noqa: BLE001
        diag.log(f"Spelarprops-test: FEL {type(e).__name__}: {str(e)[:200]}")
    n_test = sum(r.row.decision.playable and r.row.decision.show for r in shadow_rows)
    diag.log(f"Modelltest: {n_test} spelbara enligt modellen, {len(new_test)} nya testspel bokförda")
    if settings.get("fouls_enabled", True) and pm:
        try:
            from .fouls import run as fouls_run
            fouls_run(root, fouls_data, pm, settings, cfg, diag)
        except Exception as e:
            diag.log(f"Fouls (test): FEL {type(e).__name__}: {str(e)[:200]}")
    write_site(root / "site", rows, ledger, settings, test_ledger, shadow_ledger=shadow_ledger)

    if notify and settings.get("ntfy_topic"):
        # Första körningen mot en ny kanal: skicka ett test så att man ser att det fungerar.
        import hashlib
        th = hashlib.sha1(settings["ntfy_topic"].encode()).hexdigest()[:12]
        tf = root / "ntfy_kanal.txt"   # bara en hash – kanalnamnet ska inte synas publikt
        if not tf.exists() or tf.read_text(encoding="utf-8").strip() != th:
            ok = send(settings["ntfy_topic"], "propsbot är igång",
                      "Notiser fungerar. Du får en notis för varje nytt spelbart ben (odds 1,40–6,00).",
                      priority=3, tags="white_check_mark")
            if ok:
                tf.write_text(th, encoding="utf-8")
                diag.log("Testnotis skickad till mobilen.")
        # Fotbollen är inte live (bara datainsamling) tills den visar edge och CLV.
        n = notify_new(playable, settings, root, live=True) if settings.get("football_live", False) and not settings.get("tiers_on", True) else 0
        diag.log(f"Notiser skickade: {n}")
    diag.save()
    import os
    if os.environ.get("GITHUB_ACTIONS"):
        keep = [l for l in diag.lines if l.startswith(("Kambi", "Pinnacle", "Bolag", "VARNING"))
                or l.startswith(("SPEL:", "Fouls", "CLV-signal", "Tid:", "Exempel", "Marginal över", "Bästa edge", "Spelarodds", "Spelarmodell", "Modellens", "Modelltest", "Skuggspel", "Rätt",
                                 "Struken", "Bokförda"))
                or "spelbara" in l or "otis" in l][:45]
        print("::notice title=diagnos::" + "%0A".join(x.replace("%", "%25") for x in keep))
    return rows


def notify_new(playable: list[ScanRow], settings: dict, root: Path, live: bool = False) -> int:
    # Separat minne per kanal, så att byte av kanal inte tappar notiser.
    import hashlib
    from .notify import PlayerGuard
    th = hashlib.sha1(settings["ntfy_topic"].encode()).hexdigest()[:12]
    seen = SeenStore(root / f"notifierade_{th}.json")
    guard = PlayerGuard(root / "notis_spelare.json")
    sent = 0
    for r in playable:
        c = r.row.decision.cand
        d = r.row.decision
        key = f"{c.match_id}|{c.player_id}|{c.market}|{c.line}" + ("|under" if c.best.side == "under" else "")
        nba = c.market in ("points", "rebounds", "assists", "threes", "steals", "blocks", "pra", "pr", "ra", "pa")
        sport = "nba" if nba else "fotboll"
        # Ett spel per spelare och match, över allt: samma ben skickas aldrig igen (inte ens vid
        # bättre odds eller annat bolag) och ingen annan marknad/linje/sida på samma spelare.
        if key in seen.seen or guard.already_sent(sport, c.match_id, c.player_name):
            continue
        title = (f"{'LIVE ' if live else ''}{'NBA ' if nba else 'FOTBOLL '}SPELA: {c.player_name} "
                 f"{MARKET_LABEL.get(c.market, c.market)} {'under' if c.best.side == 'under' else 'över'} {c.line}")
        from .clv_signal import units
        from .strength import stake_text
        clv = getattr(r, "clv_pp", None)
        from .msg import format_bet, kickoff_from_utc_text
        u_old = units(getattr(r, 'live_stake', None) or d.stake)       # gammal skala 1–10 (0,2 %/u)
        u_new = round(u_old * 0.2, 1)                                  # → 1u = 1 % av kassan
        title, msg = format_bet(
            {"match": r.match, "bolag": c.best.book, "odds": c.best.odds, "spela_fran": d.play_from, "edge": c.edge,
             "sannolikhet": c.p, "forv_clv_pp": clv, "clv_signal": any("CLV-signal" in x for x in d.reasons),
             "stopp": "sharp money med oss" if any(x.startswith("sharp money med") for x in d.reasons) else ""},
            tier="", sport="nba" if nba else "fotboll", who=c.player_name,
            spel=f"{MARKET_LABEL.get(c.market, c.market)} {'under' if c.best.side == 'under' else 'över'} {c.line}",
            ko_text=kickoff_from_utc_text(r.kickoff), units_txt=f"{str(u_new).replace('.', ',')}u (1u = 1 % av kassan)")
        title = ("LIVE · " if live else "") + title
        from .msg import unibet_url
        _ub = unibet_url(c.match_id, c.best.book)
        if send(settings["ntfy_topic"], title, msg, tags="basketball" if nba else "soccer",
                link=("Hos Unibet", _ub) if _ub else None):
            seen.mark(key, c.best.odds)
            guard.mark(sport, c.match_id, c.player_name, key)
            sent += 1
    seen.save()
    guard.save()
    if sent:
        print(f"Skickade {sent} notiser till mobilen.")
    return sent


def watch(root: Path, settings_path: Path) -> None:
    settings = load_settings(settings_path)
    interval = max(3, float(settings["watch_interval_minutes"]))
    if settings.get("ntfy_topic"):
        send(settings["ntfy_topic"], "propsbot är igång",
             f"Bevakar var {interval:.0f}:e minut. Du får en notis för varje nytt spelbart ben.",
             priority=3, tags="white_check_mark")
    while True:
        try:
            rows = scan_once(root, settings_path)
            print()
            print(format_scan(rows, limit=15))
        except KeyboardInterrupt:
            raise
        except Exception as e:
            print(f"Fel i skanningen: {e}")
            traceback.print_exc()
        print(f"\nNästa skanning om {interval:.0f} minuter (Ctrl+C avslutar).")
        time.sleep(interval * 60)
