# I089 preregistration — scope of the NIST ASD Total Binding Energy help statement

Frozen 2026-12-06 UTC before opening the NIST documentation page. Thread R02/R16; H00/H02. Follow-up to I088's metadata-only NIST ASD Help lead and earlier I071 terms screen.

## Question and acceptance criteria

What exactly does the NIST ASD Help page's probable-error statement cover for the “Total Binding Energy” field: value type, precision/units, and whether it is an uncertainty of the field values, a rounding rule, or a model-fit error? Does the help page connect that statement to the electron-binding calculations relevant to R02?

The result can qualify only as documentation about NIST ASD field precision. It cannot be treated as an uncertainty for the arXiv analytic fit unless the source explicitly states that connection.

## Fixed route and limits

- Open only `https://pml.nist.gov/PhysRefData/ASD/Html/iehelp.html`.
- Inspect only the page header and the section headed “Total Binding Energy,” including the immediately adjacent description needed to interpret the probable-error rule.
- Do not open the ASD database, search/select elements, inspect records, call APIs, download tables, or follow links to external data. Do not copy pointwise values or calculate an error budget.
- If the page version/date is absent, record that fact; do not infer currency from the search snippet.

## Procedure

1. Record access date/time UTC, page title/version/date if present, exact section heading, and the wording's meaning paraphrased with units/precision conventions.
2. Record whether the statement is element-specific, a database field uncertainty rule, a rounding/probable-error guide, or a model-fit error. If unclear, mark scope unresolved.
3. Do not infer data reuse permission from documentation access. Preserve I071's unresolved data-specific terms.

## Stop rules

Stop if the page routes into ASD result records, exposes pointwise atomic values, or cannot isolate the named help section. No NIST records, formula evaluation, comparison to arXiv coefficients, score, holdout access, external contact, progress-weight change, or claim that this is the fit uncertainty. R02 remains unscored absent its separate precision, convention, and M0/M1 gates.
