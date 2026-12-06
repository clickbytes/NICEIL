# NICEIL research state

Stan prac w `research/` jest audytowalnym rejestrem wykonanych iteracji. Dokumenty źródłowe w katalogu głównym pozostają specyfikacją. Statusy postępu liczą wyłącznie zamknięte bramki roadmapy.

## Aktywne priorytety

1. P0: pochodzenie i integralność wejść (R14), niezależny pełny przegląd AME/NUBASE i dalszy przegląd literatury (R16).
2. P1: oficjalne, wersjonowane dane AME/NUBASE, a następnie benchmark modelu zerowego.
3. R01: po I006 znaleźć model z audytowalną listą treningową i późniejszymi predykcjami; nie punktować v1 ani obecnych tabel na holdoucie.
4. R02: przygotować jawny amendment ze znakiem i poprawką mas atomowych/electron binding przed jakimkolwiek scoringiem; v1 pozostaje zamrożony.

Szczegóły: `manifest.yaml`, `hypotheses.yaml`, `threads.yaml`, `experiments.yaml`, `iterations/I001.md`.
# Current abstract-geometry pilot

- Definition and preregistered metrics: [`M_D_MODEL.md`](M_D_MODEL.md)
- Execution report and limits: [`MD_PILOT_REPORT.md`](MD_PILOT_REPORT.md)
- Experiment registry: [`experiments.yaml`](experiments.yaml) (E06)
- Reproduction command: `python3 scripts/md_geometry_pilot.py --draws 5000 --replicates 3 --seed 20261205`
- Outputs: `outputs/md_geometry_pilot/` (CSV metrics/summary and 2D/3D SVG projection sheets)
- Framework links: Q-0003, C-0003, T-0002 (literature review), T-0003 (Git metadata blocker)

This M_d pilot is a mathematical visualization control. It does not assign physical meaning to coordinates and does not provide evidence about nuclear shapes.

