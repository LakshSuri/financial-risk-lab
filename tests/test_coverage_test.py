import numpy as np
import pytest
from coverage_test import *


@pytest.mark.parametrize("k", [0, 1, 5, 10, 100])
def test_boundaries(k):
    count, rate, lr, prob = coverage(
        [1]*k + [0]*(100-k), .95
    )

    assert count == k and rate == k/100
    assert np.isfinite(lr)
    assert lr >= 0
    assert 0 <= prob <= 1

    if k == 5:
        assert lr < 1e-10
        assert prob == pytest.approx(1)


@pytest.mark.parametrize("x", [
    [], [2], [-1], [np.nan], [[0, 1]]
])
def test_invalid(x):
    with pytest.raises(ValueError):
        coverage(x, .95)
