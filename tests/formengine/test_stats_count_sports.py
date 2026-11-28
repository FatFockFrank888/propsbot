import pytest

from formengine.stats import football, hockey
from formengine.stats.count_stats import nb_over, poisson_over


def test_poisson_over_decreases_with_higher_line() -> None:
    assert poisson_over(1.5, 0.5) > poisson_over(1.5, 2.5) > poisson_over(1.5, 4.5)


def test_poisson_over_bounds() -> None:
    assert 0.0 <= poisson_over(0.01, 0.5) <= 1.0
    assert poisson_over(0.0001, 10.5) == pytest.approx(0.0, abs=1e-6)


def test_nb_over_matches_poisson_in_high_shape_limit() -> None:
    # stor shape (r) -> NB konvergerar mot Poisson
    p_nb = nb_over(2.0, 1.5, shape=10000.0)
    p_poisson = poisson_over(2.0, 1.5)
    assert abs(p_nb - p_poisson) < 0.01


def test_football_expected_playing_minutes_scales_with_start_probability() -> None:
    full = football.expected_playing_minutes([90, 85, 90], start_probability=1.0)
    half = football.expected_playing_minutes([90, 85, 90], start_probability=0.5)
    assert half == pytest.approx(full / 2)


def test_football_adjusted_rate_scales_with_minutes_and_factors() -> None:
    base = football.adjusted_rate(2.0, expected_minutes=90.0)
    reduced_minutes = football.adjusted_rate(2.0, expected_minutes=45.0)
    assert reduced_minutes == pytest.approx(base / 2)
    boosted = football.adjusted_rate(2.0, expected_minutes=90.0, opponent_factor=1.5)
    assert boosted == pytest.approx(base * 1.5)


def test_hockey_adjusted_rate_uses_60_minute_base() -> None:
    rate = hockey.adjusted_rate(3.0, expected_ice_time_minutes=20.0)
    assert rate == pytest.approx(3.0 * (20.0 / 60.0))


def test_hockey_over_probability_uses_nb_when_shape_given() -> None:
    assert hockey.over_probability(2.0, 1.5) == poisson_over(2.0, 1.5)
    assert hockey.over_probability(2.0, 1.5, nb_shape=5.0) == nb_over(2.0, 1.5, 5.0)
