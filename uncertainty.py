import numpy as np
from tail import sample, empirical


def bootstrap(x, p, block=20, seed=73):
    x = sample(x, p)
    n = len(x)

    if type(block) is not int or not 1 <= block < n:
        raise ValueError("Invalid block length")

    rng = np.random.default_rng(seed)

    def draw():
        starts = rng.integers(
            n,
            size=((n+block-1)//block, 1)
        )

        idx = (
            starts + np.arange(block)
        ).ravel()[:n] % n

        return empirical(x[idx], p)

    return np.array([draw() for _ in range(200)])
