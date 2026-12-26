import numpy as np
import pytest
from clustering import *


@pytest.mark.parametrize("h", [
    [0, 1, 0, 1],
    [1, 1, 0, 0],
    [0, 0],
    [1, 1]
])
def test_counts(h):
    c = transitions(h)

    for i in range(2):
        for j in range(2):
            assert c[i, j] == list(
                zip(h, h[1:])
            ).count((i, j))
