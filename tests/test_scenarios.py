import numpy as np
import pytest
from scenarios import *


@pytest.mark.parametrize("target", [.01, .025, .05, .1])
def test_minimum_norm(target):
    s = reverse(target)

    assert stress(*s).sum() == pytest.approx(target)

    alt = s + np.array([-s[1], s[0]])

    assert stress(*alt).sum() == pytest.approx(target)
    assert np.linalg.norm(alt) > np.linalg.norm(s)


@pytest.mark.parametrize("v", [0, -1, np.nan, np.inf])
def test_bad_target(v):
    with pytest.raises(ValueError):
        reverse(v)


def test_unit_shock():
    np.testing.assert_allclose(
        stress(.01, 0),
        [.005, .0018, -.0004]
    )
