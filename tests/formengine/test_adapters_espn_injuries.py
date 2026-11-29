from formengine.adapters.espn import EspnAdapter
from formengine.schema import InjuryStatus, Sport


def _team(entries: list[dict]) -> dict:
    return {"injuries": entries}


def test_injuries_maps_status_text_and_keys_by_name() -> None:
    fixture = {"injuries": [_team([
        {"athlete": {"displayName": "LeBron James"}, "status": "Out",
         "shortComment": "Ankle", "longComment": "Will not play"},
        {"athlete": {"displayName": "Joel Embiid"}, "status": "Day-To-Day"},
    ])]}

    out = EspnAdapter(lambda u, p: fixture).injuries(Sport.NBA)

    assert out["lebronjames"][0] is InjuryStatus.OUT
    assert "will not play" in out["lebronjames"][1].lower()
    assert out["joelembiid"][0] is InjuryStatus.QUESTIONABLE


def test_injuries_defaults_unknown_text_to_available_and_skips_unnamed() -> None:
    fixture = {"injuries": [_team([
        {"athlete": {"displayName": "X"}, "status": "Some New Label"},
        {"athlete": {}, "status": "Out"},
    ])]}
    out = EspnAdapter(lambda u, p: fixture).injuries(Sport.NBA)
    assert out["x"][0] is InjuryStatus.AVAILABLE
    assert len(out) == 1


def test_injuries_empty_on_no_data() -> None:
    assert EspnAdapter(lambda u, p: None).injuries(Sport.HOCKEY) == {}
