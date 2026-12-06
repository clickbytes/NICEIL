# I079 preregistration — R02 methods and accuracy review of arXiv:2408.04231v2

Frozen 2026-12-06 UTC before full-text access. Thread R02/R16; H00/H02. Follow-up to I072/I078. Review led by GPT-6 Luna medium. No author or NIST contact.

## Question and acceptance criteria

Does the primary source `arXiv:2408.04231v2`, “Calculation of the correlation, relativistic and QED corrections to the total electron binding energy in atoms and their nuclear charge dependence,” specify an analytic function that is applicable to the *total* electronic-binding correction needed for neutral-atom-to-nucleus mass conversion, and give a quantitative fit accuracy or uncertainty adequate for an R02 precision budget?

A pass requires all of: (1) explicit equation and definition of the fitted observable; (2) stated Z/range and provenance of reference calculations/data; (3) quantitative error/uncertainty of the analytic fit, distinguished from comparison to NIST tables; (4) clear mapping to the neutral-atom correction convention in I008/I013. A paper-wide statement that results are more accurate than a comparison database, without a fit error bound, does not pass.

## Fixed source/access procedure

1. Query only the arXiv Atom API for the exact identifier/version and inspect record title, authors, journal reference, license field, and abstract. Do not run broad searches.
2. If the author-manuscript license/access metadata allows inspection, retrieve only the PDF `https://arxiv.org/pdf/2408.04231v2` into temporary storage; record byte count and SHA-256, then discard after the audit. Do not open the arXiv HTML, source archive, supplements, or publisher full-text renderer.
3. Use page-level PDF extraction only, one page at a time, to locate the methods/equation and explicit accuracy statement. Read only the smallest pages required. Stop before any page containing a table of pointwise results, numerical outcome lists, or figures whose values are not needed to define the formula. If the equation and error statement cannot both be inspected without crossing such a page, stop and report the source as unverified. Do not extract or report any Z-specific correction value or pointwise atomic result.
4. Record only the analytic equation, reference-data provenance, validity range, explicit fit error/uncertainty statement, and whether the correction convention matches I008. Do not calculate formula values, re-fit coefficients, copy tables, or construct an element-level precision budget.

## Stop rules

No ASD queries/rows, AME values, frozen keys, holdout outcomes, model scores, solver, or author contact. Stop on any unexpected table or prohibited result rendering. Do not infer uncertainty from printed precision or from a claim of superiority to NIST. A failed access or ambiguous methods/result boundary is a negative feasibility finding, not evidence that no valid source exists. No R02 gate or progress change is automatic; a pass would only nominate this formula for a later separately preregistered validation.
