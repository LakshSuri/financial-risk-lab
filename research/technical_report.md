# Financial Risk Laboratory

## Research question

How much information about loss severity and
temporal dependence is lost when risk models
are evaluated using breach counts alone?

Positive values represent losses.
All inputs are synthetic.

## Experimental design

| Parameter | Baseline |
|---|---:|
| Observations | 1,500 |
| Synthetic series | 3 |
| Confidence level | 97.5% |
| Training window | 250 days |
| Evaluation periods | 1,250 |
| Bootstrap replicates | 200 |
| Simulation seed | 42 |
| Resampling seed | 73 |


## 1. Overview

Generate 1,500 synthetic days with seed 42 and weights
50%, 30% and 20%.

The common normal shock has loadings of 1%, 0.6% and
−0.2%. Stress triples its scale.

Independent residual standard deviations are 0.6%,
0.5% and 0.4%.

The process starts calm. Daily stress entry and exit
probabilities are 1.5% and 8%.

The 233 stress days have sample loss volatility of
1.84%, versus 0.74% on the 1,267 calm days.

![Overview](../results/figures/losses.png)

[Recorded data](../results/data/losses.csv)

## 2. Tail Models

Value at Risk is the first loss whose empirical
cumulative probability reaches 97.5%.

Expected Shortfall averages exactly the worst 2.5%
of probability mass, dividing threshold mass equally
across tied observations.

Gaussian and Student models match the sample mean
and variance. Student scale equals sample deviation
times the square root of 3/5 for five degrees of freedom.

| Model | Value at Risk | Expected Shortfall |
|---|---:|---:|
| Historical | 1.99% | 2.91% |
| Gaussian | 1.92% | 2.30% |
| Student t | 1.95% | 2.68% |

The Gaussian model produced a smaller estimate of
tail severity than the empirical estimator under
these experimental assumptions.

![Tail Models](../results/figures/tails.png)

[Recorded data](../results/data/tails.csv)

## 3. Stress Scenarios

Level exposures are 1, 0.6 and −0.2.

Spread exposures are 0.2, 1 and 0.4.

Weighted loss equals 0.64 times the level shock
plus 0.48 times the spread shock.

At a 2% spread shock and zero level shock,
the combined loss is 0.96%.

The scenario grid describes severity without
assigning probabilities to individual shocks.

![Stress Scenarios](../results/figures/stress.png)

[Recorded data](../results/data/stress.csv)

## 4. Reverse Stress

The minimum Euclidean norm solution is the
exposure vector multiplied by target loss and
divided by squared exposure length.

Any orthogonal perturbation increases the length
of the shock vector without changing loss.

A 4% target requires a 4% level shock and a
3% spread shock under equal scaling.

Rescaling the axes changes the solution.

![Reverse Stress](../results/figures/reverse.png)

[Recorded data](../results/data/reverse.csv)

## 5. Tail Attribution

Average each weighted series using the same tail
mass as the combined loss.

Contributions sum to Expected Shortfall.

| Series | Contribution |
|---|---:|
| Aster | 2.264% |
| Birch | 0.799% |
| Cedar | −0.155% |

Cedar offsets approximately 0.155 percentage
points in this sample.

The sign depends on joint behavior in the
selected tail.

![Tail Attribution](../results/figures/attribution.png)

[Recorded data](../results/data/attribution.csv)

## 6. Rolling Forecasts

Fit on 250 strictly preceding days.

Compare each next loss to a historical quantile
and a fitted Gaussian quantile.

This produces 1,250 forecasts.

Stress labels are never inputs to either forecast.

Overlapping estimation windows can induce dependence
between neighboring forecasts.

![Rolling Forecasts](../results/figures/rolling.png)

[Recorded data](../results/data/rolling.csv)

## 7. Coverage

Both models recorded 36 strict exceedances,
corresponding to 2.88% against a nominal 2.5%.

| Model | Breaches | Rate | Adjacent breach pairs |
|---|---:|---:|---:|
| Historical | 36 | 2.88% | 5 |
| Gaussian | 36 | 2.88% | 6 |

Historical and Gaussian forecasts had five and
six adjacent breach pairs respectively.

N01 counts a non-breach followed by a breach.

LR is twice the log likelihood gain from fitting
the breach rate.

The exact two-sided binomial test assumes
independent trials with the nominal probability.

Clustering and discrete historical quantiles
limit that interpretation.

![Coverage](../results/figures/coverage.png)

[Recorded data](../results/data/coverage.csv)

## 8. Uncertainty

Seed 73 selects circular blocks of 20 days
with replacement for 200 replicates.

Each draw is truncated to the original length.

The central 95% range describes bootstrap
variability conditional on this history.

Block boundaries interrupt dependence and
wraparound joins the final day to the first.

![Uncertainty](../results/figures/bootstrap.png)

[Recorded data](../results/data/bootstrap.csv)

## 9. Numerical validation

The implementation checks empirical quantiles against
known samples and verifies analytical tail calculations
through numerical integration.

Additional tests cover exposure attribution,
minimum-norm scenario solutions, rolling-window
alignment, likelihood boundaries, transition counts
and deterministic bootstrap behavior.

Reproducibility checks regenerate the complete baseline
and compare numerical exports with recorded datasets.

## 10. Limitations

- Synthetic observations
- Fixed factor exposures
- Linear stress scenarios
- Two-state volatility process
- Finite sample estimation
- Overlapping training windows
- Distributional assumptions
- Limited bootstrap replication count

The scenarios are separate from the stochastic generator.

One simulated history cannot establish performance
on observed markets.

## 11. Reproducibility

Run the following commands from the repository root.

    python experiments.py
    python -m pytest -q

The dependency versions are recorded in requirements.txt.

## 12. References

- Kupiec (1995), Techniques for Verifying the Accuracy of Risk Measurement Models.
- Christoffersen (1998), Evaluating Interval Forecasts.
- Acerbi and Tasche (2002), On the Coherence of Expected Shortfall.

---

[Repository](../README.md) · [Coding Journey](https://lakshsuri.github.io/coding-journey/#projects)
