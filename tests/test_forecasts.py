import numpy as np
import pytest
from forecasts import *


from tail import empirical


@pytest.mark.parametrize("w", [20, 60, 125, 250])
@pytest.mark.parametrize("p", [.9, .95, .99])
def test_no_leakage(w, p):
    x = np.random.default_rng(42).normal(size=400)
    f = rolling(x, p, w)

    assert len(f) == 400-w
    assert f.Historical.iloc[0] == empirical(x[:w], p)[0]

    x[w:] += 10

    np.testing.assert_allclose(
        f.iloc[0, 2:],
        rolling(x, p, w).iloc[0, 2:]
    )


@pytest.mark.parametrize("w", [1, True, 2.5, 4])
def test_window(w):
    with pytest.raises(ValueError):
        rolling([1, 2, 3, 4], .95, w)
