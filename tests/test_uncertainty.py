import numpy as np
import pytest
from uncertainty import *


@pytest.mark.parametrize("b", [1, 5, 20])
def test_blocks(b):
    y = bootstrap(np.arange(53), .95, b)

    assert y.shape == (200, 2)
    assert (y[:, 1] >= y[:, 0]-1e-10).all()

    np.testing.assert_array_equal(
        y,
        bootstrap(np.arange(53), .95, b)
    )

    np.testing.assert_allclose(
        bootstrap(np.ones(51), .95, b),
        1
    )
