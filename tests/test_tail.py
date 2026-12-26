import numpy as np
import pytest
from tail import *


@pytest.mark.parametrize("p,q,e", [
    (.5, 2, 3.5),
    (.625, 3, 11/3),
    (.75, 3, 4),
    (.99, 4, 4)
])
def test_known(p, q, e):
    np.testing.assert_allclose(
        empirical([1, 2, 3, 4], p),
        [q, e]
    )


@pytest.mark.parametrize("x", [
    [], [1], [[1, 2]], [1, np.nan], [1, np.inf]
])
def test_invalid(x):
    with pytest.raises(ValueError):
        empirical(x, .95)


@pytest.mark.parametrize("p", [0, 1, -.1, np.nan])
def test_level(p):
    with pytest.raises(ValueError):
        empirical([1, 2], p)


def test_ties():
    np.testing.assert_allclose(
        tail_weights([1, 2, 2, 3], .5)[1],
        [0, .25, .25, .5]
    )
