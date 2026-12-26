from matplotlib.figure import Figure
from matplotlib.ticker import PercentFormatter

from experiments import study, KEYS, PAGES


SPEC = [
    ("Day", ["Loss"]),
    ("Model", ["VaR", "ES"]),
    ("Level", ["Loss"]),
    ("Target", ["Level", "Spread"]),
    ("Series", ["Contribution"]),
    ("Day", ["Loss", "Historical", "Gaussian"]),
    ("Model", ["Rate", "Expected"]),
    ("Draw", ["VaR", "ES"])
]

COLORS = [
    "#A5D5BD",
    "#FF925F",
    "#99BCE8"
]


def export(root):
    for folder in ("data", "figures"):
        (root/folder).mkdir(
            parents=True,
            exist_ok=True
        )

    for i, key in enumerate(KEYS):
        d = study(i)

        d.to_csv(
            root/"data"/(key+".csv"),
            index=False,
            float_format="%.12g"
        )

        x, ys = SPEC[i]

        fig = Figure(
            figsize=(10, 5.6),
            layout="constrained",
            facecolor="#191A17"
        )

        ax = fig.subplots()
        ax.set_facecolor("#191A17")

        for j, y in enumerate(ys):
            if i in (1, 4, 6):
                ax.bar(
                    [
                        k+(j-(len(ys)-1)/2)*.35
                        for k in range(len(d))
                    ],
                    d[y],
                    .34,
                    color=COLORS[j],
                    label=y
                )

                ax.set_xticks(range(len(d)), d[x])

            else:
                ax.plot(
                    d[x],
                    d[y],
                    color=COLORS[j],
                    lw=1,
                    label=y
                )

        ax.set_title(
            PAGES[i],
            loc="left",
            color="white",
            pad=16,
            fontsize=17
        )

        ax.tick_params(colors="white")
        ax.set_xlabel(x, color="white")
        ax.yaxis.set_major_formatter(
            PercentFormatter(1)
        )

        if i in (2, 3):
            ax.xaxis.set_major_formatter(
                PercentFormatter(1)
            )

        ax.grid(axis="y", alpha=.15)

        ax.legend(
            frameon=False,
            labelcolor="white",
            ncol=3
        )

        fig.savefig(
            root/"figures"/(key+".png"),
            dpi=210
        )
