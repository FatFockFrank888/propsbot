from formengine.schema import InjuryStatus
from formengine.stats.injury import (
    blocks_leg,
    play_likelihood,
    signal_flag_for_status,
    teammates_newly_out,
    teammates_newly_returned,
)


def test_blocks_leg_only_for_out() -> None:
    assert blocks_leg(InjuryStatus.OUT)
    assert not blocks_leg(InjuryStatus.DOUBTFUL)
    assert not blocks_leg(InjuryStatus.AVAILABLE)


def test_play_likelihood_monotonic() -> None:
    order = [InjuryStatus.OUT, InjuryStatus.DOUBTFUL, InjuryStatus.QUESTIONABLE,
             InjuryStatus.PROBABLE, InjuryStatus.AVAILABLE]
    values = [play_likelihood(s) for s in order]
    assert values == sorted(values)


def test_signal_flag_for_status_none_when_available() -> None:
    assert signal_flag_for_status(InjuryStatus.AVAILABLE, "A") is None
    flag = signal_flag_for_status(InjuryStatus.QUESTIONABLE, "A")
    assert flag is not None and "questionable" in flag.detail


def test_teammates_newly_out_and_returned() -> None:
    previous = {"a": InjuryStatus.AVAILABLE, "b": InjuryStatus.OUT}
    current = {"a": InjuryStatus.OUT, "b": InjuryStatus.AVAILABLE}
    assert teammates_newly_out(previous, current) == {"a"}
    assert teammates_newly_returned(previous, current) == {"b"}
