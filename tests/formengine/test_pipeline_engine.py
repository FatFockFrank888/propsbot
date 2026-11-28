import time

from formengine.pipeline.engine import run_shadow_cycle
from formengine.reporting.shadow_log import ShadowLogger
from formengine.schema import Book, Game, GameLog, InjuryStatus, Odds, PropLine, Sport, Team
from formengine.staking.kelly import StakingConfig


def _game(gid: str) -> Game:
    return Game(id=gid, sport=Sport.NBA, start_ts=time.time() + 3600,
                home=Team(id=f"{gid}h", name="H"), away=Team(id=f"{gid}a", name="A"))


def _prop(game: Game, player_id: str, price: float = 1.9) -> PropLine:
    return PropLine(id=f"{game.id}:{player_id}", game=game, market="points", line=20.5, side="over",
                     player_id=player_id, odds=(Odds(book=Book.PAF, price=price, fetched_ts=time.time()),))


def _good_logs(player_id: str) -> list[GameLog]:
    return [GameLog(game_id=f"g{i}", player_id=player_id, stat="points", value=25.0,
                     minutes_played=32.0, is_home=True, opponent_id="opp", game_ts=float(i))
            for i in range(10)]


def test_run_shadow_cycle_stakes_and_logs_singles_as_primary_output(tmp_path) -> None:
    games = [_game("g1"), _game("g2")]
    props_by_game = {games[0]: [_prop(games[0], "p1")], games[1]: [_prop(games[1], "p2")]}
    logger = ShadowLogger(tmp_path)
    sent = []

    staked = run_shadow_cycle(
        games_provider=lambda: games,
        props_provider=lambda g: props_by_game[g],
        logs_provider=lambda player_id, market: _good_logs(player_id),
        injury_provider=lambda: {},
        minutes_provider=lambda prop: 32.0,
        shadow_logger=logger,
        shadow_sender=sent.append,
        bankroll=1000.0,
        staking_config=StakingConfig(kelly_fraction=0.15, max_stake_fraction_per_parlay=0.02),
    )

    assert len(staked) == 2
    assert {s.leg.prop.player_id for s in staked} == {"p1", "p2"}
    assert len(logger.read_legs()) == 2
    assert len(logger.read_singles()) == 2
    assert logger.read_parlays() == []  # parlayer körs inte i standardläget
    assert len(sent) == 2
    assert all(m.startswith("[SHADOW]") and "SINGEL" in m for m in sent)


def test_run_shadow_cycle_logs_rejected_legs_but_stakes_nothing(tmp_path) -> None:
    games = [_game("g1")]
    props_by_game = {games[0]: [_prop(games[0], "p1")]}
    logger = ShadowLogger(tmp_path)
    sent = []

    staked = run_shadow_cycle(
        games_provider=lambda: games,
        props_provider=lambda g: props_by_game[g],
        logs_provider=lambda player_id, market: [],  # ingen historik -> ej stabil
        injury_provider=lambda: {},
        minutes_provider=lambda prop: None,
        shadow_logger=logger,
        shadow_sender=sent.append,
        bankroll=1000.0,
    )

    assert staked == []
    assert len(logger.read_legs()) == 1
    assert logger.read_legs()[0]["qualifies"] == "False"
    assert sent == []


def test_run_shadow_cycle_respects_injury_out_status(tmp_path) -> None:
    games = [_game("g1"), _game("g2")]
    props_by_game = {games[0]: [_prop(games[0], "p1")], games[1]: [_prop(games[1], "p2")]}
    logger = ShadowLogger(tmp_path)

    def injuries():
        return {"p1": (InjuryStatus.OUT, "skadad")}

    staked = run_shadow_cycle(
        games_provider=lambda: games,
        props_provider=lambda g: props_by_game[g],
        logs_provider=lambda player_id, market: _good_logs(player_id),
        injury_provider=injuries,
        minutes_provider=lambda prop: 32.0,
        shadow_logger=logger,
        shadow_sender=lambda msg: None,
        bankroll=1000.0,
    )

    assert {s.leg.prop.player_id for s in staked} == {"p2"}  # p1 är OUT


def test_run_shadow_cycle_caps_number_of_staked_singles(tmp_path) -> None:
    games = [_game(f"g{i}") for i in range(5)]
    props_by_game = {g: [_prop(g, f"p{i}")] for i, g in enumerate(games)}
    logger = ShadowLogger(tmp_path)

    staked = run_shadow_cycle(
        games_provider=lambda: games,
        props_provider=lambda g: props_by_game[g],
        logs_provider=lambda player_id, market: _good_logs(player_id),
        injury_provider=lambda: {},
        minutes_provider=lambda prop: 32.0,
        shadow_logger=logger,
        shadow_sender=lambda msg: None,
        bankroll=1000.0,
        max_singles=2,
    )

    assert len(staked) == 2


def test_run_shadow_cycle_include_parlays_opt_in_still_available(tmp_path) -> None:
    games = [_game("g1"), _game("g2")]
    props_by_game = {games[0]: [_prop(games[0], "p1")], games[1]: [_prop(games[1], "p2")]}
    logger = ShadowLogger(tmp_path)
    sent = []

    run_shadow_cycle(
        games_provider=lambda: games,
        props_provider=lambda g: props_by_game[g],
        logs_provider=lambda player_id, market: _good_logs(player_id),
        injury_provider=lambda: {},
        minutes_provider=lambda prop: 32.0,
        shadow_logger=logger,
        shadow_sender=sent.append,
        bankroll=1000.0,
        include_parlays=True,
    )

    assert len(logger.read_parlays()) == 1
    assert any("PARLAY" in m for m in sent)


def test_run_shadow_cycle_excludes_stable_legs_with_poor_hit_rate(tmp_path) -> None:
    """Bugg hittad i riktig körning (28/11): både över- och undersidan av
    samma lina dök upp som "rekommenderade singlar" samtidigt, en av dem
    med hit_rate 0,0 - _top_qualifying_singles kollade bara leg.qualifies
    (stabilitet + inte OUT), inte quality_gate.py:s hit-rate-tröskel."""
    games = [_game("g1")]
    # Spelaren missar lite oftare 20.5 än hen klarar den -> låg hit rate men
    # ändå en "stabil", jämn serie (ingen extrem outlier).
    logs = [
        GameLog(game_id=f"g{i}", player_id="p1", stat="points",
                 value=19.0 if i % 3 else 22.0, minutes_played=30.0,
                 is_home=True, opponent_id="opp", game_ts=float(i))
        for i in range(15)
    ]
    props_by_game = {games[0]: [_prop(games[0], "p1")]}
    logger = ShadowLogger(tmp_path)

    staked = run_shadow_cycle(
        games_provider=lambda: games,
        props_provider=lambda g: props_by_game[g],
        logs_provider=lambda player_id, market: logs,
        injury_provider=lambda: {},
        minutes_provider=lambda prop: 30.0,
        shadow_logger=logger,
        shadow_sender=lambda msg: None,
        bankroll=1000.0,
    )

    assert staked == []
    logged = logger.read_legs()
    assert any(float(r["hit_rate"]) < 0.55 for r in logged)
