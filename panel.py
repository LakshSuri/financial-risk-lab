import numpy as np

NAMES = ["Aster", "Birch", "Cedar"]
W = np.array([.5, .3, .2])


def panel(seed=42, n=1500):
    if (
        type(seed) is not int
        or seed < 0
        or type(n) is not int
        or not 2 <= n <= 100000
    ):
        raise ValueError("Invalid simulation settings")

    rng = np.random.default_rng(seed)
    state = np.zeros(n, bool)

    for i, u in enumerate(rng.random(n - 1), 1):
        state[i] = u < (.92 if state[i-1] else .015)

    common = (
        rng.normal(size=(n, 1))
        * (1 + 2 * state[:, None])
    )

    residual = (
        rng.normal(size=(n, 3))
        * [.006, .005, .004]
    )

    return common * [.01, .006, -.002] + residual, state
