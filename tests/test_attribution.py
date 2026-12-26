import numpy as np
import pytest
from attribution import *


from panel import panel, W
from tail import empirical


@pytest.mark.parametrize("p", [.9, .95, .975, .99])
@pytest.mark.parametrize("seed", [1, 42, 70])
def test_sum(seed, p):
    x, _ = panel(seed)

    assert contributions(x, W, p).sum() == pytest.approx(
        empirical(x @ W, p)[1]
    )


def test_tied_exposures():
    x = [[4, -2], [6, -4], [0, 0]]

    np.testing.assert_allclose(
        contributions(x, [.5, .5], .8),
        [2.5, -1.5]
    )
