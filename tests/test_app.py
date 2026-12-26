import pytest
import pandas as pd

from streamlit.testing.v1 import AppTest
from experiments import ROOT, PAGES, study


def workspace(i):
    app = AppTest.from_file(
        str(ROOT/"app.py"),
        default_timeout=40
    ).run()

    app.sidebar.radio[0].set_value(
        PAGES[i]
    ).run()

    assert not app.exception
    assert not app.error

    return app


@pytest.mark.parametrize("i", range(8))
def test_default(i):
    app = workspace(i)

    assert len(app.title) == 1

    pd.testing.assert_frame_equal(
        app.dataframe[0].value,
        study(i),
        check_dtype=False
    )


@pytest.mark.parametrize("i", [1, 4, 5, 6, 7])
def test_level(i):
    app = workspace(i)

    app.select_slider[0].set_value(99.).run()

    assert not app.exception

    pd.testing.assert_frame_equal(
        app.dataframe[0].value,
        study(i, p=.99),
        check_dtype=False
    )


@pytest.mark.parametrize("key", [
    "losses", "tails", "stress", "reverse",
    "attribution", "rolling", "coverage", "bootstrap"
])
def test_library(key):
    app = workspace(0)

    app.selectbox[0].set_value(key).run()

    assert not app.exception
    assert len(app.get("download_button")) == 3


def test_distribution():
    assert len(
        workspace(0).get("plotly_chart")
    ) == 2


@pytest.mark.parametrize("i,k,v", [
    (2, "spread", -.05),
    (3, "target", .09),
    (5, "window", 500),
    (6, "window", 125),
    (7, "block", 1)
])
def test_controls(i, k, v):
    app = workspace(i)

    if i in (2, 3):
        app.slider[0].set_value(
            round(v*100)
        ).run()
    else:
        app.select_slider[1].set_value(v).run()

    assert not app.exception

    pd.testing.assert_frame_equal(
        app.dataframe[0].value,
        study(i, **{k:v}),
        check_dtype=False
    )
