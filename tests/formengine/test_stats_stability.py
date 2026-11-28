from formengine.stats.stability import assess_stability, coefficient_of_variation


def test_assess_stability_rejects_low_sample_size() -> None:
    stable, flags = assess_stability([10, 12, 11])
    assert not stable
    assert flags[0].code == "low_sample_size"


def test_assess_stability_rejects_high_variance() -> None:
    values = [0, 40, 1, 38, 2, 36, 0, 42]
    stable, flags = assess_stability(values)
    assert not stable
    assert flags[0].code == "high_variance"


def test_assess_stability_accepts_consistent_sample() -> None:
    values = [10, 11, 9, 10, 12, 9, 10, 11]
    stable, flags = assess_stability(values)
    assert stable
    assert flags[0].code == "stable_sample"


def test_coefficient_of_variation_none_for_short_or_zero_mean() -> None:
    assert coefficient_of_variation([5]) is None
    assert coefficient_of_variation([0, 0, 0]) is None
