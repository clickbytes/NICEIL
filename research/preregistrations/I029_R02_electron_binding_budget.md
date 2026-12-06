# I029 preregistration — electronic binding correction envelope for mirror pairs

Frozen 2026-12-06 UTC before calculation. Goal: quantify the size of converting the frozen atomic-mass mirror binding difference to a bare-nuclear binding difference, and bound uncertainty from the published approximate electronic binding formula. This is a convention/precision audit, not a mirror-energy score; do not inspect frozen pair memberships, labels, split, or outcomes.

Use the AME2026 Part II adopted expression `Be(Z)=14.4381 Z^2.39 + 1.55468e-6 Z^5.35 eV` for neutral-atom total electron binding. For a `Z<N` mirror pair, use `δ_e = ΔB_nuclear−ΔB_atom = −Be(Z)+Be(N)+(Z−N)Be(H)`, with `Be(H)=13.598434 eV` (NIST/CODATA neutral hydrogen ground-state ionization energy). Calculate all integer unordered mirror coordinate pairs `1≤Z<N≤118`; this broad envelope is not a claim that every pair is experimentally eligible. Report min/max/absolute max, selected Z bands, and correction in keV.

AME2026 cites the formula as an approximation and explicitly says its precision is not well established. A literature evaluation reports ~150 eV RMS formula error over its tabulated masses. Do not treat this as a rigorous confidence interval or assume errors for Z and N are independent. Report a conservative linear `300 eV` pairwise uncertainty scale (two per-atom 150 eV contributions), separately from the calculated correction; state the domain/source caveat. No fitted correction or post-hoc precision threshold.

Record raw source hashes for AME2026 only as provenance; no AME pair data or frozen R02 records may be read. If a data source is needed for Z>118, stop; domain is fixed at 118. A subsequent M0/M1 analysis needs a separate preregistration and independent source review.
