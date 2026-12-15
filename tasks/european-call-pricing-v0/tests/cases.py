"""Synthetic continuous contracts and the corresponding discrete circuit inputs."""

from math import exp, log, sqrt
from statistics import NormalDist

from numpy import linspace

NORMAL = NormalDist()


def make_case(name, strike, maturity, vol, rate, dividend, bins):
    spot = 100.0
    drift = log(spot) + (rate - dividend - vol**2 / 2) * maturity
    deviation = vol * sqrt(maturity)
    grid = linspace(exp(drift - 2.5 * deviation), exp(drift + 2.5 * deviation), bins)
    edges = (grid[:-1] + grid[1:]) / 2
    cdf = [0.0, *(NORMAL.cdf((log(edge) - drift) / deviation) for edge in edges), 1.0]
    discount = exp(-rate * maturity)
    payoff_scale = max(1.0, float(grid[-1]) - strike)
    public_input = {
        "case_id": name,
        "spot_grid": grid.tolist(),
        "probabilities": [upper - lower for lower, upper in zip(cdf[:-1], cdf[1:], strict=True)],
        "strike": strike,
        "maturity": maturity,
        "volatility": vol,
        "rate": rate,
        "dividend_yield": dividend,
        "spot": spot,
        "payoff_scale": payoff_scale,
        "discount": discount,
    }
    return public_input


def analytic_price_and_vega(case):
    spot, strike = case["spot"], case["strike"]
    vol, tenor = case["volatility"], case["maturity"]
    rate, dividend = case["rate"], case["dividend_yield"]
    d1 = (log(spot / strike) + (rate - dividend + vol**2 / 2) * tenor) / (vol * sqrt(tenor))
    d2 = d1 - vol * sqrt(tenor)
    forward_pv = spot * exp(-dividend * tenor)
    price = forward_pv * NORMAL.cdf(d1) - strike * exp(-rate * tenor) * NORMAL.cdf(d2)
    vega = forward_pv * NORMAL.pdf(d1) * sqrt(tenor)
    return price, vega


PUBLIC = [
    make_case("near-100", 100.0, 0.5, 0.22, 0.03, 0.01, 4),
    make_case("near-96", 96.0, 0.75, 0.25, 0.04, 0.01, 8),
]
