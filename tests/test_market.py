"""Dixon-Coles tau-korrigering (docs/MODEL_AUDIT.md) - testar att rho=0,0 ger
exakt tidigare beteende (ingen regression) och att tecken-konventionen på rho
ger den empiriskt korrekta riktningen (negativt rho höjer P(0-0)/P(1-1))."""
from propsbot.market import _outcome_probs, dixon_coles_tau


def test_dixon_coles_tau_is_one_outside_low_scores():
    assert dixon_coles_tau(2, 2, lam=1.4, mu=1.1, rho=-0.1) == 1.0
    assert dixon_coles_tau(3, 0, lam=1.4, mu=1.1, rho=-0.1) == 1.0


def test_dixon_coles_tau_matches_reference_formula():
    lam, mu, rho = 1.4, 1.1, -0.1
    assert dixon_coles_tau(0, 0, lam, mu, rho) == 1.0 - lam * mu * rho
    assert dixon_coles_tau(0, 1, lam, mu, rho) == 1.0 + lam * rho
    assert dixon_coles_tau(1, 0, lam, mu, rho) == 1.0 + mu * rho
    assert dixon_coles_tau(1, 1, lam, mu, rho) == 1.0 - rho


def test_rho_zero_is_byte_identical_to_independent_poisson():
    lh, la = 1.4, 1.1
    home0, draw0, away0, grid0 = _outcome_probs(lh, la)  # default rho=0.0
    home1, draw1, away1, grid1 = _outcome_probs(lh, la, rho=0.0)
    assert (home0, draw0, away0) == (home1, draw1, away1)
    assert (grid0 == grid1).all()


def test_negative_rho_raises_draw_probability_at_low_scores():
    """Den empiriskt korrekta riktningen för fotboll - se market.py:s docstring
    om tecken-konventionen. Negativt rho (typiskt ca -0,1) ska höja P(0-0) och
    P(1-1), sänka P(1-0) och P(0-1), relativt oberoende Poisson (rho=0)."""
    lh, la = 1.4, 1.1
    _, _, _, grid0 = _outcome_probs(lh, la, rho=0.0)
    _, _, _, grid_neg = _outcome_probs(lh, la, rho=-0.1)

    assert grid_neg[0, 0] > grid0[0, 0]
    assert grid_neg[1, 1] > grid0[1, 1]
    assert grid_neg[1, 0] < grid0[1, 0]
    assert grid_neg[0, 1] < grid0[0, 1]


def test_grid_still_sums_to_one_after_correction_and_renormalization():
    _, _, _, grid = _outcome_probs(1.4, 1.1, rho=-0.15)
    assert abs(grid.sum() - 1.0) < 1e-9


def test_positive_rho_gives_opposite_direction():
    lh, la = 1.4, 1.1
    _, _, _, grid0 = _outcome_probs(lh, la, rho=0.0)
    _, _, _, grid_pos = _outcome_probs(lh, la, rho=0.1)
    assert grid_pos[0, 0] < grid0[0, 0]
    assert grid_pos[1, 1] < grid0[1, 1]
