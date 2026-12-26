import numpy as np
from panel import W

LOAD = np.array([
    [1., .2],
    [.6, 1.],
    [-.2, .4]
])


def stress(level, spread):
    shocks = np.array([level, spread], float)

    if (
        shocks.shape != (2,)
        or not np.isfinite(shocks).all()
    ):
        raise ValueError("Two finite shocks required")

    return W * (LOAD @ shocks)


def reverse(target):
    if not np.isfinite(target) or target <= 0:
        raise ValueError("Positive loss threshold required")

    b = W @ LOAD

    return target * b / (b @ b)
