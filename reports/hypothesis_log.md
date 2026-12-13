# Hypothesis log — Olist real historical data

Exploratory, selected after inspecting quarter rates. All tests use late rate; Q3 = 2017Q3, Q1 = 2018Q1. 95% Wald intervals, two-sided chi-square p-values; shipment independence assumed. H1 and H4 use the same comparison by design; H5 is a descriptive standardization, not a p-value test.

| Hypothesis | Base n | Comparison n | Base late % | Comparison late % | Difference pp [95% CI] | p |
|---|---:|---:|---:|---:|---:|---:|
| H1 Q3 to Q1 | 12,215 | 20,627 | 3.37 | 12.88 | +9.51 [+8.95, +10.07] | <0.000001 |
| H2 carrier handover after limit | 18,512 | 2,115 | 11.56 | 24.44 | +12.88 [+11.00, +14.77] | <0.000001 |
| H3 non-SP versus SP | 8,578 | 12,049 | 6.70 | 17.28 | +10.58 [+9.72, +11.43] | <0.000001 |
| H4 Q1 versus Q3; November excluded | 12,215 | 20,627 | 3.37 | 12.88 | +9.51 [+8.95, +10.07] | <0.000001 |
| H6 repeat versus first observed | 19,953 | 674 | 12.96 | 10.68 | -2.27 [-4.65, +0.11] | 0.0832 |

- H1 supported: the late rate increased 9.51 pp across the selected episode.
- H2 supported as an association only: orders handed over after the latest recorded shipping limit had 12.88 pp higher late rate. Handover occurs after purchase and is not a randomized exposure; shipping limit may not be a causal deadline.
- H3 supported as an association only: non-SP destination late rate was 10.58 pp higher than SP in Q1; geography can proxy seller, promise length and other factors.
- H4 rejected as a complete explanation: Q1 is outside November yet differs from Q3 by 9.51 pp. This does not exclude other seasonal or one-off events.
- H5 category mix alone is not a complete explanation: Q3-mix-standardized Q1 OTD 87.11% vs Q3 96.63%. Only 0.065% of Q3 weight lacks Q1 category support and uses the Q3 rate; no uncertainty interval is calculated. Category = first item only.
- H6 not supported at 5%: repeat vs first-observed late-rate difference -2.27 pp, 95% CI [-4.65, +0.11], p=0.0832. First-observed is not necessarily first-ever.

The Q2 2018 recovery challenges a permanent structural-decline interpretation. None of these findings establishes operational cause. Tests are exploratory, unadjusted for multiple comparisons and ignore seller/time clustering.
