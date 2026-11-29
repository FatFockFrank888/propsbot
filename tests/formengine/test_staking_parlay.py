import pytest

from formengine.parlay.builder import Parlay
from formengine.staking.kelly import StakingConfig
from formengine.staking.parlay_stake import stake_parlays


def _parlay(probability: float, decimal_odds: float) -> Parlay:
    return Parlay(legs=(), combined_probability=probability, combined_decimal_odds=decimal_odds)


def test_stake_parlays_respects_per_parlay_cap_and_bankroll() -> None:
    config = StakingConfig(kelly_fraction=1.0, max_stake_fraction_per_parlay=0.02,
                            max_daily_exposure_fraction=0.5)
    staked = stake_parlays([_parlay(0.9, 10.0)], bankroll=1000.0, config=config)
    assert staked[0].stake_fraction == pytest.approx(0.02)
    assert staked[0].stake_amount == pytest.approx(20.0)


def test_stake_parlays_caps_total_daily_exposure_across_parlays() -> None:
    config = StakingConfig(kelly_fraction=1.0, max_stake_fraction_per_parlay=0.02,
                            max_daily_exposure_fraction=0.03)
    parlays = [_parlay(0.9, 10.0), _parlay(0.9, 10.0), _parlay(0.9, 10.0)]
    staked = stake_parlays(parlays, bankroll=1000.0, config=config)
    total_fraction = sum(s.stake_fraction for s in staked)
    assert total_fraction == pytest.approx(0.03)
