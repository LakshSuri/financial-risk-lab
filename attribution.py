import numpy as np
from tail import tail_weights


def contributions(x, w, level):
    x = np.asarray(x, float)
    w = np.asarray(w, float)

    if (
        x.ndim != 2
        or w.shape != (x.shape[1],)
        or not np.isfinite(w).all()
    ):
        raise ValueError("Incompatible exposures")

    _, mass = tail_weights(x @ w, level)

    return (mass @ x) * w
