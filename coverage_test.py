import numpy as np
from scipy.special import xlogy
from scipy.stats import binomtest


def coverage(hits, p):
    x = np.asarray(hits)

    if (
        x.ndim != 1
        or not len(x)
        or not np.isin(x, [0, 1]).all()
        or not 0 < p < 1
    ):
        raise ValueError("Invalid exception series")

    n, k = len(x), int(x.sum())
    a = 1-p

    lr = 2*(
        xlogy(k, k/n/a)
        + xlogy(n-k, (n-k)/n/p)
    )

    return k, k/n, max(0., lr), binomtest(k, n, a).pvalue
