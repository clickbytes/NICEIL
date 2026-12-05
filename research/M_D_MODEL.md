# Pilot definition: the abstract family \(M_d\)

**Purpose.** Check whether a plainly defined probability family and its visualization pipeline distinguish built-in rotational invariance from deliberately symmetry-breaking controls. This is a mathematical/software pilot. Coordinates are abstract real variables and carry no nuclear or physical interpretation.

## Model and sampling

For integer \(d\ge2\), each sample is \(X\in\mathbb R^d\). The family contains three multivariate normal laws:

| Variant | Law | Intended control |
| --- | --- | --- |
| `isotropic` | \(X\sim\mathcal N(0,I_d)\) | O(d)-invariance is explicitly present in the definition. |
| `anisotropic` | \(X\sim\mathcal N(0,\mathrm{diag}(1,2,\ldots,d))\) | Centered but not O(d)-invariant; fixed coordinate variances expose orientation dependence. |
| `translated` | \(X\sim\mathcal N(0.75e_1,I_d)\) | Isotropic about its displaced center; not invariant under O(d) about the origin. |

Samples are independent draws using Python's `random.Random(seed).gauss`. For dimension `d`, variant index `j` (`isotropic=0`, `anisotropic=1`, `translated=2`) and replicate index `r=0,1,2`, the PRNG seed is `20261205 + 10000*d + 100*j + r`. Pilot settings are 5,000 draws and three replicates. The pilot range d=2…12 is a compute bound, not a physical or mathematical maximum.

## Views and information loss

All views use the same full-dimensional sample set within a replicate. The 2D coordinate projection keeps \((x_1,x_2)\) and drops \(x_3,\ldots,x_d\). For d≥3, the 3-coordinate diagnostic projection keeps \((x_1,x_2,x_3)\) and drops the remaining coordinates. A separate random orthonormal 2- or 3-frame is generated deterministically by seeded Gaussian draws plus Gram–Schmidt; it provides an orientation control. These are linear projections, not density-preserving transforms or physical observables. The SVG 3D view is an axonometric display of the first three retained coordinates, mapped to the page as \((x_1-0.45x_2, x_3-0.25x_1-0.45x_2)\). SVG panels show only the first 300 points of replicate 1; metric tables use all draws in every replicate.

## Frozen diagnostics

For a projected sample \(Y\in\mathbb R^k\), calculate its sample mean \(\bar Y\) and unbiased covariance \(S\). Report:

1. **Centroid ratio:** \(c=\|\bar Y\|_2/\sqrt{\mathrm{tr}(S)}\). This is sensitive to displacement from the nominated origin; it is not a general symmetry test.
2. **Covariance anisotropy:** \(a=\|S-(\mathrm{tr}(S)/k)I_k\|_F/\mathrm{tr}(S)\). This diagnoses second-moment departure from isotropic covariance; it cannot establish full distributional invariance for non-Gaussian families.

For each metric, dimension, variant and projection, the output reports the mean across three independent seeded replicates and the Monte Carlo standard error (replicate standard deviation divided by \(\sqrt3\)). With only three replicates, this error estimate is coarse. No fitting to named functions is performed. Such a catalog requires a literature review and a separate calibration/holdout design first.

## Analytic control expectations

At population level the isotropic control has \(c=a=0\). The anisotropic control has \(c=0\) and

\[a_d=\frac{\sqrt{\sum_{i=1}^{d}(i-(d+1)/2)^2}}{\sum_{i=1}^{d}i}.\]

The translated control has \(a=0\) and \(c_d=0.75/\sqrt d\). Finite-sample metrics are expected to fluctuate around these values. These analytic expectations are validation references for this specific Gaussian family, not results from an independent implementation.

## Falsification and limits

The pilot diagnostic fails its control check if repeated runs at the stated seeds/settings do not reproduce the saved CSV, or if the anisotropic variant is not distinguishable from the isotropic variant in full-space covariance anisotropy. A result that appears only in selected coordinate projections but vanishes or reverses in random frames is recorded as projection-dependent. A stable empirical pattern only motivates a new hypothesis; it does not demonstrate emergent symmetry, a natural law, nuclear shape, or novelty.

The implemented pilot does **not** yet test grid resolution, sample-count scaling, parameter perturbations, alternate distributions, function fits, or a symmetry-unconstrained dynamical model. It also does not evaluate neighborhood/distance preservation quality of projections. The plot is a diagnostic display, not proof.
