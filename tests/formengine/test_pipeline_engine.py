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


def test_run_shadow_cycle_builds_and_logs_parlays_from_two_qualifying_legs(tmp_path) -> None:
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

    assert len(staked) == 1
    assert staked[0].parlay.size == 2
    assert len(logger.read_legs()) == 2
    assert len(logger.read_parlays()) == 1
    assert sent and sent[0].startswith("[SHADOW]")


def test_run_shadow_cycle_logs_rejected_legs_but_builds_no_parlay(tmp_path) -> None:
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

    assert staked == []  # bara ett kvalificerande ben kvar (p2) -> ingen parlay
