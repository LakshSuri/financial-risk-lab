import numpy as np


def sample(x, level):
    x = np.asarray(x, float)

    if (
        x.ndim != 1
        or len(x) < 2
        or not np.isfinite(x).all()
        or not 0 < level < 1
    ):
        raise ValueError("Invalid losses or confidence")

    return x


def tail_weights(x, level):
    x = sample(x, level)

    q = np.sort(x)[int(np.ceil(level * len(x))) - 1]
    mass = len(x) * (1 - level)

    above = x > q
    ties = x == q

    fraction = np.clip(
        (mass - above.sum()) / ties.sum(),
        0,
        1
    )

    w = above + fraction * ties

    return q, w / w.sum()


def empirical(x, level):
    q, w = tail_weights(x, level)
    return q, float(w @ np.asarray(x, float))
