# Financial Risk Laboratory

**[Coding Journey — Portfolio Hub](https://lakshsuri.github.io/coding-journey/#projects) · [Live Application](https://financial-risk-research-lab.streamlit.app/) · [Technical Report](research/technical_report.md) · [Research Datasets](results/data) · [Research Figures](results/figures)**

A computational finance research project investigating
loss distributions, statistical tail estimation,
stress testing and risk-model validation.

Two models recorded 36 breaches each, yet their
breach sequences differed.

The laboratory investigates how distributional
assumptions and temporal dependence affect
measurements of risk.

![Rolling forecasts](results/figures/rolling.png)

## Project overview

| Component | Scope |
|---|---:|
| Interactive workspaces | 8 |
| Synthetic observations | 1,500 |
| Synthetic series | 3 |
| Tail estimation models | 3 |
| Rolling evaluation periods | 1,250 |
| Bootstrap replicates | 200 |
| Research datasets | 8 |
| Research figures | 8 |
| Automated tests | 138 |

## Research objectives

- Compare empirical and parametric tail estimators.
- Examine persistent volatility regimes.
- Evaluate forecast exception frequency.
- Investigate consecutive risk-model breaches.
- Measure signed contributions to Expected Shortfall.
- Construct forward and reverse stress scenarios.
- Quantify sampling uncertainty under dependence.

## Interactive application

The Streamlit application includes eight research
workspaces with configurable synthetic observations,
interactive charts, numerical diagnostics and downloadable
experimental results.

| Workspace | Research focus |
|---|---|
| Overview | Loss distributions and volatility regimes |
| Tail Models | Historical, Gaussian and Student estimates |
| Stress Scenarios | Joint factor shocks |
| Reverse Stress | Minimum-norm threshold solutions |
| Tail Attribution | Signed Expected Shortfall contributions |
| Rolling Forecasts | Out-of-sample risk estimation |
| Coverage | Exception frequency and clustering |
| Uncertainty | Circular block bootstrap |

## Selected numerical findings

At the baseline confidence level of 97.5%,
historical Expected Shortfall was approximately
2.91% compared with 2.30% under the fitted
Gaussian model.

The historical and Gaussian forecasting models
both recorded 36 breaches over 1,250 forecasts.

Their consecutive exception counts differed.


### Overview

![Overview](results/figures/losses.png)

[Download dataset](results/data/losses.csv)

### Tail Models

![Tail Models](results/figures/tails.png)

[Download dataset](results/data/tails.csv)

### Stress Scenarios

![Stress Scenarios](results/figures/stress.png)

[Download dataset](results/data/stress.csv)

### Reverse Stress

![Reverse Stress](results/figures/reverse.png)

[Download dataset](results/data/reverse.csv)

### Tail Attribution

![Tail Attribution](results/figures/attribution.png)

[Download dataset](results/data/attribution.csv)

### Rolling Forecasts

[Download dataset](results/data/rolling.csv)

### Coverage

![Coverage](results/figures/coverage.png)

[Download dataset](results/data/coverage.csv)

### Uncertainty

![Uncertainty](results/figures/bootstrap.png)

[Download dataset](results/data/bootstrap.csv)

## Installation

Use Python 3.12 or 3.14.

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

Alternatively, run the installation script.

    ./setup.sh

## Launch the application

    python -m streamlit run app.py

## Run automated tests

    python -m pytest -q

## Reproduce the research

    python experiments.py

This regenerates the baseline CSV datasets and
high-resolution figures.

## Repository architecture

| Module | Responsibility |
|---|---|
| [panel.py](panel.py) | Synthetic factor observations |
| [tail.py](tail.py) | Empirical tail estimation |
| [parametric.py](parametric.py) | Analytical distribution models |
| [attribution.py](attribution.py) | Expected Shortfall decomposition |
| [scenarios.py](scenarios.py) | Forward and reverse stress analysis |
| [forecasts.py](forecasts.py) | Rolling estimation |
| [coverage_test.py](coverage_test.py) | Exception frequency tests |
| [clustering.py](clustering.py) | Exception transitions |
| [uncertainty.py](uncertainty.py) | Circular block resampling |
| [experiments.py](experiments.py) | Reproducible experiments |
| [research_figures.py](research_figures.py) | Research visualization |
| [dashboard.py](dashboard.py) | Shared application components |
| [app.py](app.py) | Interactive research workspaces |

## Validation

Automated tests cover analytical identities,
independent numerical integration, deterministic
simulation, empirical quantile conventions,
rolling evaluation, input validation, research
reproduction and interactive application behavior.

## Limitations

The laboratory uses synthetic observations,
hypothetical exposures and simplified statistical
assumptions.

The results are intended for educational and
computational research.

No external price feeds or personal data are required.

## License

Distributed under the [MIT License](LICENSE).

The bundled typeface retains its separate
[font license](static/barlow-condensed-LICENSE.txt).
