import streamlit as st
import plotly.graph_objects as go

from dashboard import (
    sidebar, hero, table, chart,
    metrics, line, COLORS
)

from experiments import ROOT, PAGES, KEYS, study
from research_figures import SPEC
from tail import empirical


DESCRIPTIONS = [
    "Positive values are daily losses. The three synthetic series have fixed weights of 50%, 30% and 20%.",

    "Compare the loss threshold (VaR) with the average loss in the worst tail (ES).",

    "Move the spread shock to shift the loss curve. These fixed exposures are independent of the random seed.",

    "Find the shortest pair of equally scaled shocks reaching each loss threshold. The seed has no effect.",

    "Each bar measures a signed contribution to historical expected shortfall. Negative values offset losses.",

    "Each forecast uses only the preceding window. A breach occurs when the loss exceeds the forecast.",

    "Compare breach frequency and sequence. N11 counts adjacent breaches. Binomial p assumes independent hits.",

    "Compare 200 circular block resamples. Longer blocks retain more local dependence."
]


st.set_page_config(
    page_title="Financial Risk Laboratory",
    layout="wide"
)

st.html(ROOT/"static/laboratory.css")

page, seed = sidebar()
i = PAGES.index(page)

hero(
    f"{i+1:02}",
    page,
    page if i else "Financial Risk Laboratory",
    DESCRIPTIONS[i]
)

p = (
    st.select_slider(
        "Confidence (%)",
        [90., 95., 97.5, 99.],
        value=97.5
    ) / 100
    if i in (1, 4, 5, 6, 7)
    else .975
)

window = (
    st.select_slider(
        "Training days",
        [125, 250, 500],
        value=250
    )
    if i in (5, 6)
    else 250
)

spread = (
    st.slider(
        "Spread shock (%)",
        -10, 10, 2
    ) / 100
    if i == 2
    else .02
)

target = (
    st.slider(
        "Loss threshold (%)",
        1, 10, 4
    ) / 100
    if i == 3
    else .04
)

block = (
    st.select_slider(
        "Block length",
        [1, 5, 10, 20, 40],
        value=20
    )
    if i == 7
    else 20
)

d = study(
    i, seed, p, window,
    spread, target, block
)

if i == 0:
    q, es = empirical(d.Loss, p)

    metrics({
        "Days": len(d),
        "Stress days": int(d.Stress.sum()),
        "97.5% VaR": f"{q:.2%}",
        "97.5% ES": f"{es:.2%}"
    })

if i == 4:
    st.metric(
        "Expected shortfall",
        f"{d.Contribution.sum():.2%}"
    )

if i == 7:
    lo, hi = d.ES.quantile([.025, .975])

    st.caption(
        f"Central 95% of resampled ES estimates "
        f"· {lo:.2%} to {hi:.2%}"
    )

x, ys = SPEC[i]
fig = go.Figure()

for j, y in enumerate(ys):
    if i in (1, 4, 6):
        fig.add_bar(
            x=d[x],
            y=d[y],
            name=y,
            marker_color=COLORS[j]
        )
    else:
        fig.add_trace(
            line(d[x], d[y], y, COLORS[j])
        )

chart(
    fig,
    x,
    "Breach frequency" if i == 6
    else "Factor shock" if i == 3
    else "Loss",
    "xy" if i in (2, 3) else "y"
)

st.caption(
    "Rates, losses and shocks in tables use decimal units."
)

table(d, KEYS[i])

st.divider()

st.caption(
    "Synthetic observations only · Educational research "
    "· No market connection"
)

with st.expander("Recorded research library"):
    st.caption(
        "Fixed baseline · Seed 42 · 97.5% confidence "
        "· 250 training days"
    )

    key = st.selectbox(
        "Recorded study",
        KEYS,
        index=i
    )

    image = ROOT/"results"/"figures"/(key+".png")
    csv = ROOT/"results"/"data"/(key+".csv")

    st.image(str(image), width="stretch")

    st.download_button(
        "Download baseline figure",
        image.read_bytes(),
        image.name,
        "image/png"
    )

    st.download_button(
        "Download baseline CSV",
        csv.read_bytes(),
        csv.name,
        "text/csv"
    )

if i == 0:
    st.subheader("Loss distributions by regime")

    fig = go.Figure()

    for j, (flag, g) in enumerate(d.groupby("Stress")):
        fig.add_histogram(
            x=g.Loss,
            histnorm="probability",
            opacity=.65,
            xbins=dict(size=.0025),
            bingroup="loss",
            name="Stress" if flag else "Calm",
            marker_color=COLORS[j]
        )

    fig.update_layout(barmode="overlay")

    chart(
        fig,
        "Daily loss",
        "Within-regime frequency",
        "xy"
    )

    st.caption(
        "Each regime is normalized separately. "
        "State labels are excluded from forecasts."
    )
