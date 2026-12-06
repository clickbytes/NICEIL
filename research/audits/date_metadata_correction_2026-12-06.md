# Administrative date metadata correction — 2026-12-06 UTC

During final review, several I017–I020 reports and preregistration headers, plus follow-up entries in I011/I013/I014/I016, were found to say `2026-12-07 UTC` even though their Git commits and tool timestamps show the work occurred on 2026-12-06 UTC. Commit `88bf517` corrects those date strings only.

No research question, preregistered method, source, result, input hash, or decision was changed in that correction. The pre-correction versions remain available in Git history. The filename `research/audits/I009_full_import_2026-12-07.json` is retained as a historical artifact identifier because multiple reports/scripts refer to it; its commit timestamp is 2026-12-06 UTC.
