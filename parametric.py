from scipy.stats import norm, t
import numpy as np
from tail import sample


def fitted(x, level, df=None):
    x = sample(x, level)
    mu, sd = x.mean(), x.std(ddof=1)

    if df is None:
        z = norm.ppf(level)
        density = norm.pdf(z)

    else:
        if not np.isfinite(df) or df <= 2:
            raise ValueError("Finite variance required")

        sd *= np.sqrt((df - 2) / df)
        z = t.ppf(level, df)
        density = t.pdf(z, df) * (df + z*z) / (df - 1)

    return mu + sd*z, mu + sd*density/(1-level)
