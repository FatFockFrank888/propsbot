#!/usr/bin/env python3
"""Bygger shadow-dashboardens HTML med data inbäddad direkt i sidan.

En vanlig Claude-artefakt kan INTE göra fetch() mot externa domäner
(bekräftat i artefakt-plattformens egen guide: "Other hosts can't be
fetched"). Datan måste därför hämtas och bakas in HÄR (servercode, inte
sidans egen JS) varje gång dashboarden ska uppdateras.

Användning (körs i en checkout av propsbot-repot):
    git fetch origin shadow-data
    python3 tools/build_shadow_dashboard.py > dashboard.html

Resultatet publiceras sedan med Claude Artifacts-verktyget
(publish_version, slug 62b27f31-a257-4e47-9b5a-c017db9cbc39) - det här
skriptet bakar bara in datan, det publicerar inte själv.

Läser via `git show origin/shadow-data:...`, INTE raw.githubusercontent.com
- den vägen cachar GitHub:s CDN (Fastly) aggressivt (max-age=300) och
ignorerar cache-busting-query-parametrar, så en nyss gjord commit kunde
visa sig som gammal data i flera minuter. git-objekt är alltid exakta.
"""
from __future__ import annotations

import csv
import io
import json
import subprocess
import sys
import time

CSV_PATH = "shadow_output/{name}"


def fetch_csv(name: str) -> list[dict]:
    try:
        subprocess.run(["git", "fetch", "--depth", "1", "origin", "shadow-data"],
                        check=True, capture_output=True, text=True)
        result = subprocess.run(
            ["git", "show", f"origin/shadow-data:{CSV_PATH.format(name=name)}"],
            check=True, capture_output=True, text=True,
        )
        text = result.stdout
    except subprocess.CalledProcessError as exc:  # git-fel ska inte krascha dashboard-bygget
        print(f"kunde inte hämta {name}: {exc.stderr}", file=sys.stderr)
        return []
    return list(csv.DictReader(io.StringIO(text)))


TEMPLATE = r"""<!DOCTYPE html>
<html lang="sv">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Formmotorn — Shadow</title>
<style>
  .viz-root {
    color-scheme: light;
    --surface-1:      #ffffff;
    --surface-2:      #f6f7f9;
    --surface-raised: #ffffff;
    --border:         #e3e5e8;
    --text-primary:   #191919;
    --text-secondary: #666666;
    --series-1:       #257de0;
    --series-2:       #6a4ce2;
    --good:           #0aac23;
    --good-bg:        #e7f8ea;
    --critical:       #dc3c3d;
    --critical-bg:    #fbe9e9;
  }
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) .viz-root {
      color-scheme: dark;
      --surface-1:      #14161a;
      --surface-2:      #1d2026;
      --surface-raised: #20232a;
      --border:         #2c2f36;
      --text-primary:   #efefef;
      --text-secondary: #9c9c9c;
      --series-1:       #338ced;
      --series-2:       #9887ef;
      --good:           #0aac23;
      --good-bg:        #10331a;
      --critical:       #eb6263;
      --critical-bg:    #3a1f1f;
    }
  }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  .viz-root { background: var(--surface-1); color: var(--text-primary); min-height: 100vh; }
  .wrap { max-width: 1100px; margin: 0 auto; padding: 0 20px 64px; }
  .hero {
    background: linear-gradient(135deg, #10172b 0%, #1b2a4a 55%, #1f3a63 100%);
    color: #f4f7fb; padding: 36px 20px 30px; margin-bottom: 28px; border-radius: 0 0 20px 20px;
  }
  .hero-inner { max-width: 1100px; margin: 0 auto; }
  .hero-top { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  h1 { font-size: 26px; margin: 0; font-weight: 700; letter-spacing: -0.01em; }
  .badge-shadow {
    display: inline-flex; align-items: center; gap: 6px; font-size: 11px; font-weight: 700;
    letter-spacing: .06em; text-transform: uppercase; padding: 4px 10px; border-radius: 20px;
    background: rgba(255,255,255,0.12); color: #cfe0ff; border: 1px solid rgba(255,255,255,0.18);
  }
  .dot { width: 7px; height: 7px; border-radius: 50%; background: #4ad66d; }
  .sub { color: #aebdd6; font-size: 13px; margin-top: 8px; }
  .tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; margin-top: 22px; }
  .tile { background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12); border-radius: 12px; padding: 14px 16px; }
  .tile .glyph { font-size: 15px; opacity: .85; }
  .tile .n { font-size: 28px; font-weight: 700; line-height: 1.15; margin-top: 2px; color: #fff; }
  .tile .l { font-size: 11.5px; color: #aebdd6; margin-top: 2px; }
  section { margin-bottom: 36px; }
  .section-head { display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 12px; }
  h2 { font-size: 16px; margin: 0; font-weight: 700; }
  .section-note { font-size: 12px; color: var(--text-secondary); }
  .empty { color: var(--text-secondary); font-size: 13px; padding: 28px 20px; text-align: center; border: 1px dashed var(--border); border-radius: 10px; background: var(--surface-2); }
  .cards { display: grid; gap: 10px; }
  .pick-card { display: grid; grid-template-columns: 1fr auto; gap: 4px 16px; align-items: center; background: var(--surface-raised); border: 1px solid var(--border); border-radius: 10px; padding: 12px 16px; box-shadow: 0 1px 2px rgba(0,0,0,.03); }
  .pick-name { font-weight: 700; font-size: 14px; }
  .pick-line { font-size: 12.5px; color: var(--text-secondary); margin-top: 1px; }
  .pick-meta { font-size: 11.5px; color: var(--text-secondary); margin-top: 4px; display: flex; gap: 10px; flex-wrap: wrap; }
  .pick-stake { text-align: right; }
  .pick-stake .amt { font-size: 17px; font-weight: 700; color: var(--series-1); }
  .pick-stake .pct { font-size: 11px; color: var(--text-secondary); }
  .conviction-bar { grid-column: 1 / -1; height: 6px; border-radius: 4px; background: var(--surface-2); overflow: hidden; margin-top: 8px; }
  .conviction-bar > span { display: block; height: 100%; background: linear-gradient(90deg, var(--series-1), var(--series-2)); }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--border); white-space: nowrap; }
  th { color: var(--text-secondary); font-weight: 600; font-size: 11px; text-transform: uppercase; letter-spacing: .03em; }
  tbody tr:hover { background: var(--surface-2); }
  .pill { display: inline-flex; align-items: center; gap: 4px; font-size: 11px; font-weight: 600; padding: 2px 7px; border-radius: 10px; }
  .pill-good { background: var(--good-bg); color: var(--good); }
  .pill-critical { background: var(--critical-bg); color: var(--critical); }
  .flags { color: var(--text-secondary); font-size: 11px; max-width: 320px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .table-scroll { overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; }
  details > summary { cursor: pointer; font-size: 13px; color: var(--text-secondary); padding: 4px 0; }
  footer { color: var(--text-secondary); font-size: 12px; margin-top: 8px; line-height: 1.6; border-top: 1px solid var(--border); padding-top: 16px; }
  code { background: var(--surface-2); padding: 1px 5px; border-radius: 4px; font-size: 12px; }
</style>
</head>
<body>
<div class="viz-root">
  <div class="hero">
    <div class="hero-inner">
      <div class="hero-top">
        <h1>Formmotorn</h1>
        <span class="badge-shadow"><span class="dot"></span>Shadow — inga riktiga insatser</span>
      </div>
      <div class="sub" id="subtitle">Laddar…</div>
      <div class="tiles" id="tiles"></div>
    </div>
  </div>
  <div class="wrap">
    <section>
      <div class="section-head">
        <h2>Rekommenderade singlar</h2>
        <span class="section-note">rankade efter övertygelse (avstånd från 50/50)</span>
      </div>
      <div id="singlesBox"></div>
    </section>
    <section>
      <details>
        <summary>Alla utvärderade ben — full insyn (kvalificerade och avslagna)</summary>
        <div id="legsBox" style="margin-top:12px;"></div>
      </details>
    </section>
    <footer>
      Data: <code>shadow-data</code>-grenen i <code>FatFockFrank888/propsbot</code> — helt separat
      från den skarpa botens <code>data</code>-gren och notiser. En vanlig artefakt-sida kan inte
      hämta externa URL:er live (blockerat av sandboxen) — datan här är ett ögonblicksfoto, bakat in
      av Claude vid senaste uppdatering, se tidsstämpeln ovan. Se <a href="https://docs.google.com/spreadsheets/d/1fvTaipbMJa-7niSNwOgPwRnR0COz4MGp0SLeB1xdOrI/edit" target="_blank">Google Sheet</a> för en alltid färsk vy (IMPORTDATA uppdaterar sig löpande).
      Singlar är huvudläget — bygg själv en parlay hos ditt bolag om du vill kombinera.
    </footer>
  </div>
</div>

<script type="application/json" id="legs-data">__LEGS_JSON__</script>
<script type="application/json" id="singles-data">__SINGLES_JSON__</script>
<script>
const LEGS = JSON.parse(document.getElementById("legs-data").textContent);
const SINGLES = JSON.parse(document.getElementById("singles-data").textContent);
const GENERATED_AT = __GENERATED_AT__;

function fmtTime(ts) {
  const n = parseFloat(ts);
  if (!n) return "-";
  return new Date(n * 1000).toLocaleString("sv-SE", { dateStyle: "short", timeStyle: "short" });
}
function pct(x) {
  const n = parseFloat(x);
  return isNaN(n) ? "-" : (n * 100).toFixed(0) + "%";
}
function tile(glyph, n, l) {
  return `<div class="tile"><div class="glyph">${glyph}</div><div class="n">${n}</div><div class="l">${l}</div></div>`;
}
function emptyBox(msg) { return `<div class="empty">${msg}</div>`; }
function capitalize(s) { return s ? s.charAt(0).toUpperCase() + s.slice(1) : s; }

function render() {
  document.getElementById("subtitle").innerHTML =
    "Ögonblicksfoto uppdaterat: " + fmtTime(GENERATED_AT) + " · NBA · Paf / Svenska Spel / ATG";

  const qualifying = LEGS.filter(r => r.qualifies === "True").length;
  const totalStake = SINGLES.reduce((s, r) => s + (parseFloat(r.stake_amount) || 0), 0);

  document.getElementById("tiles").innerHTML = [
    tile("◆", LEGS.length, "utvärderade ben"),
    tile("✓", qualifying, "kvalificerade"),
    tile("★", SINGLES.length, "rekommenderade singlar"),
    tile("Σ", totalStake.toFixed(0), "föreslagen insats (tänkt)"),
  ].join("");

  const singlesBox = document.getElementById("singlesBox");
  if (SINGLES.length === 0) {
    singlesBox.innerHTML = emptyBox("Inga singlar föreslagna i det senaste ögonblicksfotot.");
  } else {
    const rows = SINGLES.slice().reverse().slice(0, 30).map(r => {
      const conv = Math.min(100, Math.abs((parseFloat(r.model_probability) || 0.5) - 0.5) * 200);
      return `
      <div class="pick-card">
        <div>
          <div class="pick-name">${r.player_id}</div>
          <div class="pick-line">${capitalize(r.market)} ${r.side} ${r.line} · odds ${parseFloat(r.odds).toFixed(2)} (${r.book})</div>
          <div class="pick-meta">
            <span>Hit rate ${pct(r.hit_rate)} (n=${r.sample_size})</span>
            <span>Modell ${pct(r.model_probability)}</span>
          </div>
        </div>
        <div class="pick-stake">
          <div class="amt">${parseFloat(r.stake_amount).toFixed(0)}</div>
          <div class="pct">${pct(r.stake_fraction)} av bankroll</div>
        </div>
        <div class="conviction-bar"><span style="width:${conv.toFixed(0)}%"></span></div>
      </div>`;
    }).join("");
    singlesBox.innerHTML = `<div class="cards">${rows}</div>`;
  }

  const legsBox = document.getElementById("legsBox");
  if (LEGS.length === 0) {
    legsBox.innerHTML = emptyBox("Inga ben i det senaste ögonblicksfotot.");
  } else {
    const rows = LEGS.slice().reverse().slice(0, 150).map(r => {
      const pill = r.qualifies === "True"
        ? `<span class="pill pill-good">Kvalificerad</span>`
        : `<span class="pill pill-critical">Avslagen</span>`;
      return `<tr>
        <td>${fmtTime(r.ts)}</td>
        <td>${r.player_id}</td>
        <td>${r.market} ${r.side} ${r.line}</td>
        <td>${pct(r.hit_rate)} (n=${r.sample_size})</td>
        <td>${pct(r.model_probability)}</td>
        <td>${r.injury_status}</td>
        <td>${pill}</td>
        <td class="flags" title="${r.flags}">${r.flags}</td>
      </tr>`;
    }).join("");
    legsBox.innerHTML = `<div class="table-scroll"><table>
      <thead><tr><th>Tid</th><th>Spelare</th><th>Lina</th><th>Hit rate</th>
      <th>Modell</th><th>Skadestatus</th><th>Status</th><th>Signaler</th></tr></thead>
      <tbody>${rows}</tbody></table></div>`;
  }
}
render();
</script>
</body>
</html>
"""


def main() -> None:
    legs = fetch_csv("legs.csv")
    singles = fetch_csv("singles.csv")
    generated_at = time.time()

    html = (
        TEMPLATE
        .replace("__LEGS_JSON__", json.dumps(legs, ensure_ascii=False))
        .replace("__SINGLES_JSON__", json.dumps(singles, ensure_ascii=False))
        .replace("__GENERATED_AT__", json.dumps(generated_at))
    )
    sys.stdout.write(html)
    print(f"({len(legs)} legs, {len(singles)} singles)", file=sys.stderr)


if __name__ == "__main__":
    main()
