import pytest
import pandas as pd
import numpy as np

from matplotlib.image import imread
from experiments import ROOT, KEYS
from research_figures import export


@pytest.fixture(scope="module")
def fresh(tmp_path_factory):
    out = tmp_path_factory.mktemp("research")
    export(out)
    return out


@pytest.mark.parametrize(
    "key,n",
    list(zip(
        KEYS,
        [1500, 3, 31, 20, 3, 1250, 2, 200]
    ))
)
def test_csv(fresh, key, n):
    path = "data/"+key+".csv"
    d = pd.read_csv(fresh/path)

    assert len(d) == n

    pd.testing.assert_frame_equal(
        d,
        pd.read_csv(ROOT/"results"/path),
        atol=1e-9,
        rtol=1e-8
    )


@pytest.mark.parametrize("key", KEYS)
def test_render(fresh, key):
    for root in (fresh, ROOT/"results"):
        img = imread(
            root/"figures"/(key+".png")
        )

        assert min(img.shape[:2]) > 1000
        assert np.std(img[:, :, :3]) > .03
