import numpy as np
import pytest
from panel import *


@pytest.mark.parametrize("seed", [0, 42, 999999])
def test_panel(seed):
    x, s = panel(seed)

    assert x.shape == (1500, 3)
    np.testing.assert_array_equal(x, panel(seed)[0])
    assert (x @ W)[s].std() > (x @ W)[~s].std()
    assert np.isclose(W.sum(), 1)


@pytest.mark.parametrize("seed,n", [
    (-1, 20), (True, 20), (1, 1),
    (2, 2.5), (1, 100001)
])
def test_bad_panel(seed, n):
    with pytest.raises(ValueError):
        panel(seed, n)
