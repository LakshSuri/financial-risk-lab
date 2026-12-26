from pathlib import Path

import numpy as np
import pandas as pd

from panel import panel, NAMES, W
from tail import empirical
from parametric import fitted
from attribution import contributions
from scenarios import stress, reverse
from forecasts import rolling
from coverage_test import coverage
from clustering import transitions
from uncertainty import bootstrap


ROOT = Path(__file__).resolve().parent

PAGES = [
    "Overview",
    "Tail Models",
    "Stress Scenarios",
    "Reverse Stress",
    "Tail Attribution",
    "Rolling Forecasts",
    "Coverage",
    "Uncertainty"
]

KEYS = [
    "losses",
    "tails",
    "stress",
    "reverse",
    "attribution",
    "rolling",
    "coverage",
    "bootstrap"
]


def study(
    i,
    seed=42,
    p=.975,
    window=250,
    spread=.02,
    target=.04,
    block=20
):
    x, state = panel(seed)
    y = x @ W

    if i == 0:
        return pd.DataFrame({
            "Day": np.arange(1, len(y)+1),
            "Loss": y,
            "Stress": state
        })

    if i == 1:
        return pd.DataFrame([
            ("Historical", *empirical(y, p)),
            ("Gaussian", *fitted(y, p)),
            ("Student t (5)", *fitted(y, p, 5))
        ], columns=["Model", "VaR", "ES"])

    if i == 2:
        grid = np.linspace(-.05, .1, 31)

        return pd.DataFrame({
            "Level": grid,
            "Loss": [
                stress(v, spread).sum()
                for v in grid
            ],
            "Spread": spread
        })

    if i == 3:
        grid = np.linspace(0, target, 21)[1:]

        return pd.DataFrame(
            [[v, *reverse(v)] for v in grid],
            columns=["Target", "Level", "Spread"]
        )

    if i == 4:
        return pd.DataFrame({
            "Series": NAMES,
            "Contribution": contributions(x, W, p)
        })

    if i in (5, 6):
        f = rolling(y, p, window)

        if i == 5:
            return f

        rows = []

        for name in ["Historical", "Gaussian"]:
            hits = (f.Loss > f[name]).to_numpy()

            rows.append([
                name,
                *coverage(hits, p),
                1-p,
                *transitions(hits).ravel()
            ])

        return pd.DataFrame(rows, columns=[
            "Model", "Hits", "Rate", "LR",
            "Binomial p", "Expected",
            "N00", "N01", "N10", "N11"
        ])

    if i == 7:
        return pd.DataFrame(
            bootstrap(y, p, block),
            columns=["VaR", "ES"]
        ).assign(Draw=np.arange(1, 201))

    raise ValueError("Unknown study")


if __name__ == "__main__":
    from research_figures import export
    export(ROOT / "results")
