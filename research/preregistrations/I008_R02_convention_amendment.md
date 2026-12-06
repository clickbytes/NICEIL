# I008 dated amendment proposal — 2026-12-06 UTC

Applies prospectively to a future R02 protocol only. Frozen `R01_R02_symmetry_v1.md`, `v1.0.1.md`, I004 keys and split assignments remain unchanged. No frozen pair outcome or holdout score was opened.

## Convention

For an isobaric multiplet use `Tz=(N-Z)/2` and neutral-atom `ME(Tz)=a+b*Tz+c*Tz²` in keV. For a doublet, `b=ME(+1/2)-ME(-1/2)`; for a triplet, `b=[ME(+1)-ME(-1)]/2`. The first project mirror member has Z<N and positive Tz. Define `ΔB_atom=B_atom(Z,N)-B_atom(N,Z)` with `B_atom=Z*m_H+N*m_n-M_atom`. Equal-A subtraction gives

`ΔB_atom = -2*Tz*(ME_H-ME_n) - [ME(+Tz)-ME(-Tz)] = -2*Tz*[(ME_H-ME_n)+b]`.

The AME2026 table uses neutral atomic masses and gives `ME_H=7288.97108 keV`, `ME_n=8071.31807 keV`, difference `-782.34699 keV` at the table's printed precision. Thus `ΔB_atom` is not `-b`. The formula is exact within the chosen atomic-mass convention and constants, while table rounding limits numerical agreement with a printed B/A column.

If a later comparison needs *nuclear* rather than atomic-mass-derived binding, apply the total electronic binding correction explicitly. With `M_atom=M_nucleus+Z*m_e-B_e(Z)` and `m_H=m_p+m_e-B_e(H)`, `B_atom=B_nuclear+B_e(Z)-Z*B_e(H)`. Hence `ΔB_nuclear=ΔB_atom-[B_e(Z)-B_e(N)]+(Z-N)*B_e(H)`. No numerical electron correction is claimed here; its chosen source, uncertainty and ionization convention must be fixed before a high-precision score.

## Predeclared checks and observed checks

`python3 -m unittest tests.test_imme_conversion -v` passed three tests. Synthetic doublet `ME(+1/2)=105`, `ME(-1/2)=95`, `ME_H=7`, `ME_n=8` keV gives b=10 and ΔB=-9 keV. Synthetic triplet extremes 110/90 keV at Tz=±1 give b=10 and ΔB=-18 keV. AME2026 A=3 neutral-atom pair, He-3/T-3 (not selected from the frozen pair list): ΔME=18.59207 keV and ΔB=763.75492 keV; printed B/A difference times 3 is 763.755 keV. This is formula validation, not an independent physics result.

Sources inspected: [AME2026 Part I](https://cpc.ihep.ac.cn/fileZGWLC/journal/article/zgwlc/newcreate/CPC-2026-12a.pdf), [AME2026 Part II](https://hepnp.ihep.ac.cn/fileZGWLC/journal/article/zgwlc/newcreate/CPC-2026-12b.pdf), [Sarma et al. IMME preprint](https://arxiv.org/abs/2410.00765), and [isospin-breaking review](https://www.mdpi.com/2624-8174/5/2/26). This amendment corrects a convention, not a novelty claim.
