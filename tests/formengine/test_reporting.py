import time

from formengine.parlay.builder import Parlay
from formengine.reporting.format import format_leg, format_staked_leg, format_staked_parlay
from formengine.reporting.shadow_log import ShadowLogger
from formengine.reporting.shadow_notify import SHADOW_PREFIX, notify_staked_leg, notify_staked_parlay
from formengine.schema import Book, Game, InjuryStatus, Leg, Odds, PropLine, SignalFlag, Sport, Team
from formengine.staking.leg_stake import StakedLeg
from formengine.staking.parlay_stake import StakedParlay

GAME = Game(id="g1", sport=Sport.NBA, start_ts=time.time() + 3600,
            home=Team(id="h", name="Home"), away=Team(id="a", name="Away"))


def _leg(qualifies: bool = True) -> Leg:
    prop = PropLine(id="p1", game=GAME, market="points", line=20.5, side="over", player_id="pl1",
                     odds=(Odds(book=Book.PAF, price=1.9, fetched_ts=time.time()),))
    return Leg(prop=prop, hit_rate=0.7, sample_size=10, model_probability=0.65,
               expected_minutes=32.0,
               injury_status=InjuryStatus.AVAILABLE if qualifies else InjuryStatus.OUT,
               stable=True, signal_flags=(SignalFlag(code="hit_rate_l5", detail="l5: 80% (5 avgjorda)"),))


def _staked() -> StakedParlay:
    parlay = Parlay(legs=(_leg(), _leg()), combined_probability=0.4, combined_decimal_odds=3.5)
    return StakedParlay(parlay=parlay, stake_fraction=0.015, stake_amount=15.0)


def _staked_single() -> StakedLeg:
    return StakedLeg(leg=_leg(), book=Book.PAF, odds=1.9, stake_fraction=0.012, stake_amount=12.0)


def test_format_leg_has_no_clv_language_and_shows_status() -> None:
    text = format_leg(_leg(qualifies=True))
    assert "KVALIFICERAD" in text
    assert "clv" not in text.lower() and "edge" not in text.lower()
    assert "hit rate 70%" in text

    rejected = format_leg(_leg(qualifies=False))
    assert "AVSLAGEN" in rejected


def test_format_staked_parlay_shows_stake_and_odds() -> None:
    text = format_staked_parlay(_staked())
    assert "PARLAY (2 ben)" in text
    assert "15" in text
    assert "3.50" in text


def test_shadow_logger_logs_both_qualifying_and_rejected_legs(tmp_path) -> None:
    logger = ShadowLogger(tmp_path)
    logger.log_leg(_leg(qualifies=True))
    logger.log_leg(_leg(qualifies=False))
    rows = logger.read_legs()
    assert len(rows) == 2
    assert {r["qualifies"] for r in rows} == {"True", "False"}


def test_shadow_logger_logs_parlays(tmp_path) -> None:
    logger = ShadowLogger(tmp_path)
    logger.log_parlay(_staked())
    rows = logger.read_parlays()
    assert len(rows) == 1
    assert rows[0]["size"] == "2"
    assert rows[0]["player_ids"] == "pl1+pl1"


def test_shadow_logger_persists_header_across_instances(tmp_path) -> None:
    ShadowLogger(tmp_path)
    logger2 = ShadowLogger(tmp_path)  # samma mapp - header ska inte dupliceras
    logger2.log_leg(_leg())
    assert len(logger2.read_legs()) == 1


def test_notify_staked_parlay_prefixes_shadow_and_calls_injected_sender() -> None:
    sent = []
    notify_staked_parlay(_staked(), sender=sent.append)
    assert len(sent) == 1
    assert sent[0].startswith(SHADOW_PREFIX)
    assert "PARLAY" in sent[0]


def test_format_staked_leg_shows_stake_odds_and_book() -> None:
    text = format_staked_leg(_staked_single())
    assert "SINGEL" in text
    assert "12" in text
    assert "1.90" in text
    assert "paf" in text.lower()


def test_shadow_logger_logs_singles(tmp_path) -> None:
    logger = ShadowLogger(tmp_path)
    logger.log_single(_staked_single())
    rows = logger.read_singles()
    assert len(rows) == 1
    assert rows[0]["player_id"] == "pl1"
    assert rows[0]["book"] == "paf"


def test_notify_staked_leg_prefixes_shadow_and_calls_injected_sender() -> None:
    sent = []
    notify_staked_leg(_staked_single(), sender=sent.append)
    assert len(sent) == 1
    assert sent[0].startswith(SHADOW_PREFIX)
    assert "SINGEL" in sent[0]
