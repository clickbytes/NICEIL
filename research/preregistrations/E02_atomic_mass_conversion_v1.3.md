# E02 supplement v1.3 — dimensional correction to mass-excess equation

Frozen 2026-12-06 UTC before valid rescoring. v1/v1.1 formula incorrectly subtracted `A*u_energy` after using mass excesses, which are already defined relative to `A*u`. The first execution is invalidated and must not be interpreted. Its output remains preserved as an audit artifact.

Using `ME_H = (m_H-u)c²` and `ME_n=(m_n-u)c²`, and `M_atom c² = Z m_H c² + N m_n c² - B_SEMF`, the correct prediction is:

`ME_pred = Z*ME_H + N*ME_n - B_SEMF`.

No additional `A*u_energy` term appears. Retain the v1.1 constants (AME2026 hydrogen 7.28897108 MeV, neutron 8.07131807 MeV), source hashes, coefficient set, selection, split and metrics. The SEMF binding is used under the frozen neutral-atom approximation; electron binding difference remains an unmodeled limitation. The conversion factor is not needed in this mass-excess equation.

Before rerunning the benchmark, verify algebraic identity in float and Decimal and assert that for synthetic `B=0` the predicted mass excess is exactly the sum of constituent excesses. The invalid prior artifact must be clearly labeled INVALID; new final score gets a separate filename/hash. This amendment was recorded after discovering the v1 equation defect and before valid rescoring. No tuning or changes to cohort/split/endpoint are made.
