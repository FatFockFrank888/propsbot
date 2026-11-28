from formengine.adapters.names import name_key, normalize_name, person_name


def test_normalize_name_strips_accents_and_case() -> None:
    assert normalize_name("Martin Ødegaard") == "martin odegaard"


def test_person_name_flips_last_first() -> None:
    assert person_name("Saka, Bukayo") == "Bukayo Saka"


def test_person_name_strips_parenthetical() -> None:
    assert person_name("LeBron James (LAL)") == "LeBron James"


def test_name_key_matches_kambi_and_espn_formats_for_same_player() -> None:
    kambi_style = "LeBron James"
    espn_style = "LeBron James"
    assert name_key(kambi_style) == name_key(espn_style)
    assert name_key("James, LeBron") == name_key("LeBron James")
