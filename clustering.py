import numpy as np


def transitions(hits):
    h = np.asarray(hits)

    if (
        h.ndim != 1
        or len(h) < 2
        or not np.isin(h, [0, 1]).all()
    ):
        raise ValueError("Expected a binary sequence")

    h = h.astype(int)

    return np.bincount(
        2*h[:-1] + h[1:],
        minlength=4
    ).reshape(2, 2)
