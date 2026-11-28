from formengine.schema import (
    Book,
    Game,
    InjuryStatus,
    Leg,
    Odds,
    PropLine,
    SignalFlag,
    Sport,
    Team,
)


def _game() -> Game:
    return Game(
        id="g1",
        sport=Sport.NBA,
        start_ts=1_700_000_000.0,
        home=Team(id="h", name="Home"),
        away=Team(id="a", name="Away"),
        league="NBA",
    )


def test_prop_line_best_odds_picks_highest_price() -> None:
    prop = PropLine(
        id="p1",
        game=_game(),
        market="player_points_over",
        line=24.5,
        side="over",
        player_id="pl1",
        odds=(
            Odds(book=Book.PAF, price=1.85, fetched_ts=1.0),
            Odds(book=Book.SVENSKA_SPEL, price=1.92, fetched_ts=1.0),
            Odds(book=Book.ATG, price=1.80, fetched_ts=1.0),
        ),
    )

    best = prop.best_odds()
    assert best is not None
    assert best.book is Book.SVENSKA_SPEL
    assert best.price == 1.92


def test_prop_line_best_odds_filters_by_book() -> None:
    prop = PropLine(
        id="p1",
        game=_game(),
        market="player_points_over",
        line=24.5,
        side="over",
        odds=(Odds(book=Book.PAF, price=1.85, fetched_ts=1.0),),
    )

    assert prop.best_odds(Book.ATG) is None
    assert prop.best_odds(Book.PAF) is not None


def test_prop_line_best_odds_empty() -> None:
    prop = PropLine(id="p1", game=_game(), market="m", line=1.5, side="over")
    assert prop.best_odds() is None


def test_leg_qualifies_requires_stable_and_not_out() -> None:
    prop = PropLine(id="p1", game=_game(), market="m", line=1.5, side="over")

    stable_available = Leg(
        prop=prop,
        hit_rate=0.7,
        sample_size=12,
        model_probability=0.65,
        expected_minutes=30.0,
        injury_status=InjuryStatus.AVAILABLE,
        stable=True,
    )
    assert stable_available.qualifies

    unstable = Leg(
        prop=prop,
        hit_rate=0.7,
        sample_size=3,
        model_probability=0.65,
        expected_minutes=30.0,
        injury_status=InjuryStatus.AVAILABLE,
        stable=False,
        signal_flags=(SignalFlag(code="low_n", detail="bara 3 matcher"),),
    )
    assert not unstable.qualifies

    ruled_out = Leg(
        prop=prop,
        hit_rate=0.7,
        sample_size=12,
        model_probability=0.65,
        expected_minutes=0.0,
        injury_status=InjuryStatus.OUT,
        stable=True,
    )
    assert not ruled_out.qualifies
