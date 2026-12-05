# NICEIL — Research Logs & Templates

Skopiuj odpowiedni szablon do pliku `research/...`. Nie wypełniaj braków wymyślonymi wynikami. `null`, `unknown`, `not_run`, `blocked` to prawidłowe wartości.

## A. Iteration report

```yaml
iteration_id: I000
utc_date: null
agent_role: null
commit_or_artifact_hash: null
research_threads: []
hypotheses: []
experiments: []
objective: null
status: not_run
implementation_progress_pct: null
validation_progress_pct: null
completed_implementation_gates: []
completed_validation_gates: []
previous_iteration: null
```

### Cel i prerejestracja

- Pytanie badawcze:
- Co może obalić hipotezę:
- Dane i wersje:
- Model i ograniczenia:
- Metryka i próg:
- Kryterium wstrzymania:

### Wykonane działania

Polecenia, wyniki odczytu, pliki, wersje środowiska, logi błędów. Wskazać działania wykonane, nie planowane.

### Wynik

| Obserwabla | Wynik | Jednostka | Niepewność | Referencja / model | Status |
|---|---|---|---|---|---|
| | | | | | |

### Interpretacja i alternatywy

- Co wynika bezpośrednio z danych?
- Co wynika z założeń modelu?
- Czy poprawa symetrii jest niezależna od dopasowania osi?
- Czy wynik zmienia znany stan wiedzy, czy odtwarza istniejącą pracę?
- Jakie są wyjaśnienia konkurencyjne?
- Jakie były wyniki negatywne?
- Co jest nadal nieznane?

### Następny krok

Jedno konkretne zadanie z ID, wejściem, bramką i ograniczeniami. Nie obiecuj nieistniejącej autonomicznej pracy.

## B. Hypothesis register

```yaml
hypothesis_id: Hxx
version: 1
statement: null
scope: null
null_hypothesis: null
alternative: null
physical_mechanism: null
novelty_claim: none
known_connections: []
conflicting_evidence: []
observables: []
predictions: []
competing_explanations: []
falsification_test: null
related_experiments: []
assumptions: []
status: HYPOTHESIS
status_history: []
owner: null
```

## C. Literature / evidence record

```yaml
source_id: Lxxx
citation: null
doi_or_persistent_url: null
publication_date: null
accessed_utc: null
source_type: null
query: null
search_database: null
version: null
read_scope: abstract_only_or_full_text
relevant_claim: null
model_and_assumptions: null
measurements_or_predictions: null
uncertainty: null
limitations: null
connection_to_project: null
counterevidence: null
novelty_effect: null
status: null
```

Zaznacz, czy czytano pełny artykuł, tylko abstrakt, tabelę, streszczenie lub komunikat. Nie twierdź, że przeanalizowano pełną pracę, jeżeli była niedostępna.

## D. Experiment preregistration

```yaml
experiment_id: Exx
hypotheses: []
preregistered_at_utc: null
primary_endpoint: null
secondary_endpoints: []
model_ids: []
model_versions: []
parameters_and_units: {}
parameter_ranges: {}
control_groups: []
negative_controls: []
data_sources: []
train_split_hash: null
validation_split_hash: null
test_split_hash: null
leakage_checks: []
metrics: []
acceptance_criteria: []
falsification_criteria: []
uncertainty_propagation: null
stopping_rule: null
compute_budget: null
software_environment: null
seed: null
```

## E. Run manifest

```yaml
run_id: null
experiment_id: null
run_utc: null
status: not_run
command: null
working_directory: null
input_hashes: {}
output_hashes: {}
code_commit: null
software_versions: {}
platform: null
seed: null
units: null
reference_energy: null
parameters: {}
grid_bounds: {}
thresholds: {}
warning_counts: {}
missing_values: {}
convergence_status: null
outputs: []
stdout_log: null
stderr_log: null
```

## F. Graph edge — connection between concepts

```yaml
edge_id: Cxxx
from_node: null
to_node: null
relation: hypothesized_link
scope: null
mechanism: null
mathematical_expression: null
units_and_scale: null
source_ids: []
experiment_ids: []
confounders: []
status: CANDIDATE_CONNECTION
counterargument: null
next_test: null
```

Dopuszczalne `relation`: derives, measures, predicts, constrains, contradicts, shares_formalism, analogy, hypothesized_link. `shares_formalism` nie oznacza automatycznie wspólnej przyczyny. Krawędź bez źródła/testu nie może otrzymać statusu `KNOWN_CONNECTION`.

## G. Candidate state card

```yaml
candidate_id: null
level: nucleus
Z: null
N: null
A: null
isomer_or_state: null
structure_id: null
environment: null
model_ids: []
measured_or_predicted: predicted
binding_and_units: null
separation_energies: null
available_channels: []
lifetime_and_uncertainty: null
model_agreement: null
out_of_domain_flags: []
known_observation_status: unknown
novelty_search_date: null
status: HYPOTHESIS
```

## H. Independent review checklist

- [ ] Dane i wersje są dostępne, hash jest poprawny.
- [ ] Jednostki i konwencja mas są jawne.
- [ ] Zdefiniowano model zerowy i alternatywy.
- [ ] Test był prerejestrowany lub oznaczony jako eksploracyjny.
- [ ] Podział train/validation/test nie przecieka.
- [ ] Kod działa w niezależnym środowisku.
- [ ] Wynik negatywny nie został pominięty.
- [ ] Ucięcia siatki i brak danych nie są traktowane jako granice fizyczne.
- [ ] Wynik nie wymusza pożądanego kształtu przez transformację.
- [ ] Wniosek nie przekracza zakresu danych.
- [ ] Twierdzenie o nowości posiada przegląd prior art.
- [ ] Rejestr postępu odpowiada zaliczonym bramkom.

## I. Decision record

```yaml
adr_id: ADR-000
utc_date: null
status: proposed
context: null
decision: null
alternatives: []
why: null
consequences: []
affected_hypotheses: []
affected_tests: []
reversible: null
roadmap_version: 1
```

## J. Initial status

- [x] Przygotowano master brief, katalog danych i procedury.
- [x] Wyodrębniono legacy DATA z NCE-SIM.
- [x] Wykonano jawny, ograniczony E00 (patrz baseline).
- [ ] Pozyskano i zweryfikowano pełne oficjalne AME/NUBASE.
- [ ] Przeprowadzono niezależny audyt wejścia i metody.
- [ ] Przeprowadzono właściwy model benchmarkowany poza próbą.
- [ ] Zweryfikowano hipotezę liścia lub MPF.
- [ ] Wykazano nowy mechanizm fizyczny.

Procent implementacji w przyjętym ścisłym systemie bramek: brak formalnego zaliczenia pełnego etapu. Procent niezależnej walidacji: 0%. To nie oznacza braku dokumentacji ani wykonanej demonstracji; oznacza brak pełnych dowodów zaliczenia etapów.
