import numpy as np
import pandas as pd
from scipy.stats import norm
from tail import sample


def rolling(x, p, window=250):
    x = sample(x, p)

    if type(window) is not int or not 2 <= window < len(x):
        raise ValueError("Invalid training length")

    z = np.lib.stride_tricks.sliding_window_view(
        x, window
    )[:-1]

    k = int(np.ceil(window*p)) - 1

    return pd.DataFrame({
        "Day": np.arange(window+1, len(x)+1),
        "Loss": x[window:],
        "Historical": np.partition(z, k, axis=1)[:, k],
        "Gaussian": (
            z.mean(axis=1)
            + norm.ppf(p)*z.std(axis=1, ddof=1)
        )
    })
