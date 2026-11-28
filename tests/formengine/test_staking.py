import pytest

from formengine.staking.config import load_staking_config
from formengine.staking.kelly import (
    StakingConfig,
    cap_daily_exposure,
    full_kelly_fraction,
    stake_fraction,
)


def test_full_kelly_fraction_zero_on_negative_ev() -> None:
    # 50% sannolikhet, odds 1.8 -> EV < 0 -> ingen insats
    assert full_kelly_fraction(0.5, 1.8) == 0.0


def test_full_kelly_fraction_positive_on_positive_ev() -> None:
    f = full_kelly_fraction(0.6, 2.0)
    assert f == pytest.approx(0.2)  # klassiskt exempel: p - q/b, b=1 -> 0.6-0.4=0.2


def test_full_kelly_fraction_rejects_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        full_kelly_fraction(1.0, 2.0)
    with pytest.raises(ValueError):
        full_kelly_fraction(0.5, 1.0)


def test_stake_fraction_applies_low_fraction_and_hard_cap() -> None:
    config = StakingConfig(kelly_fraction=0.25, max_stake_fraction_per_parlay=0.02)
    # Stort full-kelly-utfall ska klämmas av taket, inte av fraktionen
    f = stake_fraction(0.9, 10.0, config)
    assert f == config.max_stake_fraction_per_parlay


def test_stake_fraction_never_exceeds_cap_even_with_extreme_probability() -> None:
    config = StakingConfig(kelly_fraction=1.0, max_stake_fraction_per_parlay=0.015)
    f = stake_fraction(0.99, 50.0, config)
    assert f <= config.max_stake_fraction_per_parlay


def test_cap_daily_exposure_scales_down_proportionally() -> None:
    config = StakingConfig(max_daily_exposure_fraction=0.05)
    capped = cap_daily_exposure([0.02, 0.02, 0.02], config)
    assert sum(capped) == pytest.approx(0.05)
    assert capped[0] == capped[1] == capped[2]


def test_cap_daily_exposure_noop_when_under_cap() -> None:
    config = StakingConfig(max_daily_exposure_fraction=0.05)
    assert cap_daily_exposure([0.01, 0.01], config) == [0.01, 0.01]


def test_staking_config_rejects_invalid_values() -> None:
    with pytest.raises(ValueError):
        StakingConfig(kelly_fraction=0.0)
    with pytest.raises(ValueError):
        StakingConfig(max_daily_exposure_fraction=0.01, max_stake_fraction_per_parlay=0.02)


def test_load_staking_config_uses_defaults_when_missing() -> None:
    config = load_staking_config({})
    assert config == StakingConfig()


def test_load_staking_config_reads_settings_keys() -> None:
    config = load_staking_config({
        "formengine_kelly_fraction": 0.1,
        "formengine_max_stake_fraction_per_parlay": 0.015,
        "formengine_max_daily_exposure_fraction": 0.05,
    })
    assert config.kelly_fraction == 0.1
    assert config.max_stake_fraction_per_parlay == 0.015
    assert config.max_daily_exposure_fraction == 0.05
