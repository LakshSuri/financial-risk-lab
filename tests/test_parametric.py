import numpy as np
import pytest
from parametric import *


from scipy.integrate import quad


@pytest.mark.parametrize("df", [None, 3, 5, 12])
@pytest.mark.parametrize("p", [.9, .95, .99])
def test_integral(df, p):
    dist = (
        norm()
        if df is None
        else t(df, scale=np.sqrt((df-2)/df))
    )

    q, e = fitted([-1, 0, 1], p, df)

    assert dist.cdf(q) == pytest.approx(p)

    expected = quad(
        lambda y: y*dist.pdf(y),
        q,
        np.inf
    )[0] / (1-p)

    assert e == pytest.approx(expected)


@pytest.mark.parametrize("df", [1, 2, np.inf, np.nan])
def test_df(df):
    with pytest.raises(ValueError):
        fitted([1, 2], .95, df)
