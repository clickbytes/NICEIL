# NICEIL — Data Catalog & Literature Seed

**Version 1.1 / 2026-12-05** · katalog rozszerzony o odtworzony import AME2026/NUBASE2026 i ukierunkowany przegląd R16; nadal nie jest to systematyczny przegląd literatury. Odnośniki oznaczone V zostały sprawdzone; L oznacza link startowy wymagający dalszej kontroli. Weryfikacja opisu nie zastępuje walidacji danych ani publikacji. Nie przechowujemy tutaj kluczy API ani chronionych danych.

## 1. Źródłowe dane projektu

`NICEIL_LEGACY_NUCLIDES.md` zawiera całą tablicę `DATA` z pliku użytkownika `index (47).html` (NCE-SIM, deklarowane RDKit 2025.09.4). 3109 rekordów, 113 różnych Z, max N=177, brak Z 105–109. Pochodzenie individualnych rekordów: `legacy_reference_unknown`. Mas atomowych nie zastąpiono ani nie poprawiono. Niepewność, stan pomiarowy i historia oceny nie są dostarczone. Zbiór jest przydatny do regresji UI i importu; nie jest autorytatywnym ground truth.

## 2. Bazy i źródła danych

| ID | Źródło i link | Zakres | Status i uwagi |
|---|---|---|---|
| D01 | [Atomic Mass Data Resources, Argonne](https://www.anl.gov/phy/atomic-mass-data-resources) | AME / NUBASE, wersjonowane tabele | AME2026/NUBASE2026 pobrane 2026-12-05 z oficjalnego AMDC mirror; lokalne migawki, parsery i manifesty w `external/reference_data/` (ignorowane przez Git), sumy w `data/inputs.tsv`; dostępni wydawcy proszą o cytowanie artykułów. Brak jawnej licencji plików na stronie; bez redystrybucji. Dziesięć seeded losowych rekordów i cztery rekordy graniczne porównano z bezpośrednimi tabelami Argonne; pełny audyt wszystkich wierszy pozostaje otwarty. |
| D02 | [IAEA Atomic Mass Data Center](https://nds.iaea.org/amdc/) / [AMDC mirror](https://nds3.westeurope.cloudapp.azure.com/amdc/) | masy, excess, energie separacji, NUBASE | V dla mirror; rozdzielić ocenę, pomiar i ekstrapolację |
| D03 | [IAEA LiveChart](https://www-nds.iaea.org/relnsd/vcharthtml/VChartHTML.html) | dane nuklidów, poziomy, rozpady | L; sprawdzić metadane aktualności i źródło danego pola |
| D04 | [NNDC NuDat](https://www.nndc.bnl.gov/nudat3/) | ENSDF, poziomy, Jπ, rozpady | L; przechowywać źródło oceny |
| D05 | [UNEDF Tools and Resources](https://unedf.mps.ohio-state.edu/content/tools.php) | tabele mas Skyrme-HFB, HFB-14, wyniki struktur | V; model predictions, nie dane eksperymentalne |
| D06 | [FRDM(2012) paper and tables](https://www.sciencedirect.com/science/article/pii/S0092640X1600005X) | masy i deformacje, makro-mikro | V; sprawdzić dostęp do tabel, dziedzinę i dane dopasowania |
| D07 | [IUPAC periodic table](https://iupac.org/what-we-do/periodic-table-of-elements/) | oficjalne nazwy, uznanie pierwiastków | V; sprawdzić aktualną wersję przed twierdzeniem o odkryciu |
| D08 | [NIST Atomic Spectra Database](https://www.nist.gov/pml/atomic-spectra-database) | energie stanów, jonizacje, widma | V; zarejestrować charge, term, J, niepewność, wersję |
| D09 | [IAEA Nuclear Electromagnetic Moments](https://nds.iaea.org/nuclearmoments) | dipol magnetyczny, kwadrupol | L; sprawdzić spin, stan, konwencję |
| D10 | [NIST CODATA](https://physics.nist.gov/cuu/Constants/) | stałe fizyczne | L; wersja, niepewność, SI, jednostki |
| D11 | [Materials Project](https://materialsproject.org/) / [methodology](https://docs.materialsproject.org/methodology/materials-methodology/electronic-structure) | struktury, gap, DOS, magnetyzm, formation energy | V dla metodologii; obliczenia nie są pomiarami; sprawdzić API/licencje |
| D12 | [NIST JARVIS](https://jarvis.nist.gov/) / [JARVIS tools](https://pages.nist.gov/jarvis/) | właściwości obliczeniowe i narzędzia | V dla tools; typ metody i baza |
| D13 | [OQMD](https://oqmd.org/) | struktury i energie obliczeniowe | L; pochodzenie DFT, duplikaty z innymi bazami |
| D14 | [Crystallography Open Database](https://www.crystallography.net/cod/) | struktury krystaliczne | L; warunki pomiaru, CIF, pochodzenie |
| D15 | [Materials Cloud](https://www.materialscloud.org/) | archiwa reprodukowalnych badań materiałów | L; rejestrować DOI konkretnego datasetu |
| D16 | [CompOSE](https://compose.obspm.fr/) | równania stanu materii gęstej | L; sprawdzić skład, reżim, neutralność, jednostki |
| D17 | [Quantum ESPRESSO documentation](https://www.quantum-espresso.org/documentation/) | narzędzie DFT, nie baza obserwacji | V; zarejestrować wersję, pseudopotencjały, XC, parametry zbieżności |
| D18 | [RDKit](https://www.rdkit.org/) | pomocnicze dane chemiczne | L; nie jest zamiennikiem AME/NUBASE dla granic związania |

**Pozyskane:** AME2026 `mass.mas26`, NUBASE2026 `nubase.mas26` i archiwum kowariancji AME2026; historyczna AME2020 migawka została pobrana, ale nie została sparsowana ani użyta. Nie pobrano NUBASE2020 ani porównywalnych tabel teorii mas. Nie skopiowano treści publikacji.

## 2.1 Zapis migawki i importu (2026-12-05)

Argonne publikuje listę plików i prosi o cytowanie oryginalnych artykułów zamiast plików elektronicznych. Ponieważ strona nie podaje jawnej licencji plików, surowe kopie pozostają lokalne w ignorowanym przez Git `external/reference_data/`; nie są redystrybuowane. Pełne adresy, czas pobrania, rozmiary i SHA-256 znajdują się w manifestach obok plików oraz w `data/inputs.tsv`.

| Zbiór | Wydanie / artefakt | Rekordy | Parser / wynik | Integralność i ograniczenie |
|---|---|---:|---|---|
| AME | AME2026 `mass.mas26` | 3,723 | `AME-whitespace-tail-v2`, `normalized/ame2026.jsonl` | 0 odrzuconych linii danych; zachowuje surową linię, wiersz źródła, `#` jako estimated i `*` jako not calculable; wybrane losowe i graniczne rekordy zgodne z bezpośrednią tabelą wydawcy. Nie każda wartość bez `#` jest bezpośrednim pomiarem. |
| NUBASE | NUBASE2026 `nubase.mas26` | 6,151 | `NUBASE-fixed-columns-v3`, `normalized/nubase2026.jsonl` | 0 odrzuconych i zduplikowanych wierszy; zachowuje stany izomerów/IAS, statusy pól `#` i poprawnie wyprowadza flagę `estimated`; niezależny audyt I012 wskazał i naprawił błąd flagi. Plik łączy właściwości doświadczalne i ekstrapolowane. |
| AME kowariancje | AME2026 `covariance.zip` / `covariance.mas26` | 1,112,286 | `AME-covariance-sparse-sqlite-v1`, `normalized/ame2026_covariance.sqlite3` | I084: utrwalony, niezależny parser Go odczytał schemat i jednostkę `nano-amu**2` z pięciu linii nagłówka; przypięte hashe archiwum/SQLite i CRC pasują; wszystkie 1,112,286 wierszy zgadza się w kanonicznym digestie źródłowy wiersz/klucze/bity float64/surowy wiersz; 1,491 przekątnych, zero duplikatów, zero trójkątów górnych. To potwierdza integralność importu, nie poprawność naukową kowariancji ani propagacji niepewności.
| R02 klucze | `R01-R02-frozen-keys-v1` | 3,723 przydziały A; 250 par z oboma wierszami AME | `scripts/freeze_symmetry_dataset.py` | Zapisuje tylko tożsamości, statusy, split i wykluczenia; zero wyników fizycznych. Po filtrach wstępnych i embargo 17 par pozostaje (10 kalibracyjnych, 1 walidacyjna, 6 testowych), w zaledwie 2 blokach A dla testu. To za mało, by traktować bootstrap blokowy jako mocny test; analiza fizyczna pozostaje zamknięta. |

`scripts/audit_reference_import.py` sprawdza sumy surowych plików, dokładne mapowanie wierszy znormalizowanych do źródeł, unikatowe klucze i arytmetykę A=Z+N. Kowariancje przeszły także kontrolę CRC, pięć wybranych linii round-trip, zgodność przekątnej dla neutronu i H-1 z zaokrągleniem tabeli AME oraz zgodność trzech kowariancji A=3 z tabelą AME2026 Part II. Osobny ręczny audyt [AME_NUBASE_publisher_sample_check_2026-12-05.md](research/audits/AME_NUBASE_publisher_sample_check_2026-12-05.md) porównał 10 deterministycznie losowych i cztery graniczne wiersze z bezpośrednimi plikami Argonne; przechodzi on bramkę P1 dla wybranych rekordów. I084 trwale odtworzyło kanoniczny digest wszystkich wierszy AME covariance względem SQLite; jednostka z nagłówka surowego pliku pasuje do nano-amu**2. Jest to audyt integralności importu, nie poprawności naukowej wartości ani propagacji niepewności. Pełny audyt wszystkich konwersji liczbowych i niezależny audyt protokołu P0 poza uzgodnionym zakresem pozostają otwarte; nie deklarujemy walidacji naukowej.

Raport prior art i prerejestracja R01/R02: `research/literature/R16_R01_R02_2026-12-05.md`, bazowy zamrożony protokół `research/preregistrations/R01_R02_symmetry_v1.md` oraz przedwynikowe sprostowanie konwencji niepewności `research/preregistrations/R01_R02_symmetry_v1.0.1.md`. Sprostowanie nie zmieniło kwalifikacji par, splitu ani metryk; hash bazowego protokołu nadal zgadza się z manifestem zamrożenia. Przegląd jest celowany, nie systematyczny; nie stanowi podstawy do twierdzenia o nowości.

## 3. Bibliografia startowa — potwierdzone odnośniki

| ID | Publikacja / zasób | Dlaczego istotne |
|---|---|---|
| L01 | J. Erler i in. (2012), *The limits of the nuclear landscape*, Nature 486, 509–512, [10.1038/nature11188](https://doi.org/10.1038/nature11188) | Krajobraz, granice i około 7000 związanych nuklidów dla Z=2–120 w określonym modelu. Nie liczba uniwersalna; nie dowód liścia. |
| L02 | *The AME 2020 atomic mass evaluation (I)* (2021), [10.1088/1674-1137/abddb0](https://doi.org/10.1088/1674-1137/abddb0) | Procedury oceny i dopasowania danych masowych. |
| L03 | *The AME 2020 atomic mass evaluation (II)* (2021), [10.1088/1674-1137/abddaf](https://doi.org/10.1088/1674-1137/abddaf) | Tabele, dane reakcji i masy; analiza błędów i konwencji. |
| L04 | T. Otsuka i in. (2010), *Three-Body Forces and the Limit of Oxygen Isotopes*, [10.1103/PhysRevLett.105.032501](https://doi.org/10.1103/PhysRevLett.105.032501) | Kontrola roli 3N w granicy neutronowej tlenu. |
| L05 | *Nolen-Schiffer anomaly of mirror nuclei and charge symmetry breaking in nuclear interactions* (1994), [10.1103/PhysRevC.50.2346](https://doi.org/10.1103/PhysRevC.50.2346) | Historyczny punkt wyjścia analizy reszt energii jąder lustrzanych. |
| L06 | *QCD-based charge symmetry breaking interaction and the Okamoto-Nolen-Schiffer anomaly* (2024), [10.1103/PhysRevC.109.L011302](https://doi.org/10.1103/PhysRevC.109.L011302) | Współczesny przykład badań istniejących mechanizmów CSB; nie przypisywać tej luki projektowi bez przeglądu nowszych wyników. |
| L07 | P. Möller i in., *Nuclear ground-state masses and deformations: FRDM(2012)* (2016), [strona wydawcy](https://www.sciencedirect.com/science/article/pii/S0092640X1600005X) | Konkurencyjny model makro-mikroskopowy; tabelaryczne predykcje, deformacje. |
| L08 | *From classical to quantum information geometry: a guide for physicists* (2023), [10.1088/1367-2630/aceb14](https://doi.org/10.1088/1367-2630/aceb14) | Formalizm geometrii stanów, fidelity i metryk. |
| L09 | *Fidelity Susceptibility Made Simple: A Unified Quantum Monte Carlo Approach* (2015), [10.1103/PhysRevX.5.031007](https://doi.org/10.1103/PhysRevX.5.031007) | Możliwy benchmark geometrycznych sygnałów przejść fazowych. |
| L10 | *Quantum geometry in quantum materials* (2025), [npj Quantum Materials](https://www.nature.com/articles/s41535-025-00801-3) | Przegląd geometrii kwantowej w materii skondensowanej; punkt startowy badań R13. |
| L11 | [Materials Project: Electronic Structure](https://docs.materialsproject.org/methodology/materials-methodology/electronic-structure) | Ograniczenia pasm DFT, w tym problemy z gapem, i wymagania walidacyjne. |
| L12 | [NIST Atomic Spectra Database, SRD 78](https://doi.org/10.18434/T4W30F) | Referencyjne poziomy i widma atomowe, most jądro–elektron. |
| L13 | [IUPAC: Periodic Table of Elements](https://iupac.org/what-we-do/periodic-table-of-elements/) | Weryfikacja statusu odkrycia pierwiastków, a nie fizyczna granica istnienia. |

Do osobnego przeglądu: energy density functional theory (Skyrme/Gogny/covariant), chiral EFT, nuclear masses Bayesian extrapolation, nuclear symmetry energy and its density dependence, continuum HFB, nuclear deformation and isomers, transport Kubo/Boltzmann, electronic exchange-correlation, Born–Oppenheimer, atomic isotope shifts, Mott transition, BCS/HFB, renormalization group, topological phases. Nie wstawiaj do bibliografii domyślonych DOI; sprawdź każdy.

## 4. Konkretne pytania do wyszukiwania i sprawdzania nowości

| R | Wyszukiwanie startowe (angielski) | Dodatkowy kierunek |
|---|---|---|
| R01 | `nuclear landscape drip line uncertainty shape geometry` | `nuclear mass models extrapolation fission limit` |
| R02 | `mirror nuclei Coulomb displacement isospin symmetry breaking` | `Okamoto Nolen Schiffer anomaly microscopic 2024 2025 2026` |
| R03 | `neutron proton chemical potential nuclear drip lines isoscalar isovector` | `nuclear energy density functional response susceptibilities` |
| R04 | `nuclear separation energies resonance lifetime fission barrier` | `quantum metastability energy landscape curvature` |
| R05 | `nuclear magnetic moment spin orbit nuclear EDF magnetic fields` | `magnetars nuclear deformation magnetic field nuclear matter` |
| R06 | `three nucleon forces oxygen calcium drip lines ab initio` | `chiral EFT uncertainties nuclear masses` |
| R07 | `isotope shift nuclear structure electronic correlations King plot` | `electron capture ionization dependence nuclear decay` |
| R08 | `graphite diamond band structure transport anisotropy` | `iron ferromagnetism exchange DFT Curie temperature Mott insulator` |
| R09 | `nuclear symmetry energy slope L neutron star equation of state` | `neutron skin polarizability symmetry energy constraints` |
| R10 | `superheavy nuclei shell closure N184 island stability model uncertainty` | `nuclear mass prediction temporal benchmark` |
| R11 | `nuclear pairing BCS HFB condensed matter universality` | `renormalization group nuclear condensed matter analogy limits` |
| R12 | `energy landscape response tensor unifying physical systems` | `missing operators model discrepancy physical constraints` |
| R13 | `quantum geometric tensor nuclear many body states fidelity susceptibility` | `quantum geometry materials transport superconductivity` |
| R14 | `AME NUBASE uncertainty estimated flags mass tables format` | `nuclear mass model cross validation temporal data leakage` |
| R15 | `reaction network thermodynamic detailed balance metastable phases` | `thermodynamic hull kinetic accessibility materials` |
| R16 | `isospin chemical potential geometry nuclear landscape quantum information` | Szukać nazw równań i obserwabli zamiast nazwy projektu. |

W każdej kwerendzie dodaj nazwę konkurencyjnego mechanizmu; znajdź zarówno prace wspierające, jak i niezgodne. Dla twierdzeń o obecnym stanie wiedzy przeszukaj także ostatnie 12–24 miesiące, weryfikując datę publikacji i wersję preprintu. Dla historycznych przewidywań zapisz datę udostępnienia danych. Raportuj bazy wyszukane (np. Crossref, arXiv, INSPIRE, OSTI, PubMed, Google Scholar gdzie dostępne), dokładne zapytania i liczbę rzeczywiście przejrzanych prac. Nie traktuj braku wyników wyszukiwarki jako dowodu nowości.

## 5. Schemat danych nuklidów

| Pole | Typ / jednostka | Uwagi |
|---|---|---|
| `nuclide_id` | string | np. `Z26:N30:ground`; izomer osobno |
| `Z`, `N`, `A` | integer | A=Z+N; Z=0 tylko dla jasno zdefiniowanego systemu (np. neutron), nie pierwiastek |
| `state_id` | string/null | ground / isomer / excitation / resonance; nie przypisywać automatycznie |
| `atomic_mass_u` | float/null | neutralna masa atomowa w u |
| `mass_excess_keV` | float/null | jawna konwencja masy |
| `mass_uncertainty_keV` | float/null | brak ≠ 0 |
| `mass_status` | enum | measured/evaluated_experimental/extrapolated/theoretical/legacy_reference_unknown/missing |
| `binding_MeV`, `binding_per_A_MeV` | float/null | konwencja i korekta elektronów |
| `S1n_MeV`, `S2n_MeV`, `S1p_MeV`, `S2p_MeV` | float/null | znane i przewidywane oddzielnie; wartości z propagacją niepewności |
| `excitation_keV`, `spin_parity` | float/string/null | stan, nie dowolne założenie 0+ |
| `half_life_s`, `half_life_limit` | float/enum/null | separate stable reference, upper/lower limit, unknown, censored |
| `decay_modes`, `branching` | array | źródło, uncertainty, completeness |
| `charge_radius_fm`, `moment_muN`, `quadrupole` | float/null | konwencja momentu i jednostki |
| `deformation_beta2` | float/null | konkretna metoda/stan |
| `abundance_pct` | float/null | typ próbki, naturalna/standardowa kompozycja, wersja |
| `source_id`, `source_version`, `source_row` | string | obowiązkowe |
| `model_id`, `run_id` | string/null | obowiązkowe dla predykcji |
| `uncertainty_method` | string/null | covariance/ensemble/statistical/systematic/unknown |
| `domain_flag` | enum | in_domain/outside_domain/boundary_truncated/not_applicable |

Przechowywać `raw_value` i `raw_unit`, w tym znaczniki źródłowe; nie tracić znaków `#` czy `*` podczas parsowania. Znaczenie znaków sprawdzić w dokumentacji konkretnego wydania. Nie zakładać niezależności mas przy propagacji niepewności energii separacji: Var(M1−M2)=Var(M1)+Var(M2)−2Cov(M1,M2), gdy kowariancja jest dostępna; przy jej braku oznaczyć założenie.

## 6. Schemat danych materiałów

`material_id`, `formula`, `structure_id`, `structure_source`, `space_group`, `lattice_vectors`, `atomic_positions`, `phase`, `composition`, `isotope_composition`, `T_K`, `pressure_Pa`, `field_T`, `doping`, `defect_description`, `measurement_direction`, `frequency_Hz`, `electronic_method`, `xc_functional`, `pseudopotential_id`, `k_mesh`, `cutoff`, `magnetic_order`, `band_gap_eV`, `gap_type`, `dos_reference`, `conductivity_S_m` (tensor jeśli konieczne), `magnetization_A_m`, `susceptibility`, `formation_energy_eV_atom`, `uncertainties`, `source_id`, `observation_status`, `model_id`, `run_id`.

Nie można zastąpić pomiaru σ wynikiem DOS lub gap bez jawnego modelu transportu i etykiety proxy. Rozdzielać obliczenia struktury, przewidywania pasm, dynamikę fononów, odpowiedź elektronową i pomiary. Do testów w warunkach normalnych wybierać konkretne fazy i temperatury, nie zbiorcze nazwy pierwiastków.

## 7. Benchmarki jakościowe (etykiety oczekiwane, nie dataset pomiarowy)

| ID | Obiekt | Co model powinien odtworzyć | Kontrola |
|---|---|---|---|
| B01 | H-1, H-2, He-4 | Lekka materia, granica ważności SEMF | Wzór kroplowy nie musi dawać dobrych mas lekkich jąder |
| B02 | C-14 i N-14 | Rozpad β− oraz populacja wg t_1/2 | Nominalny test analityczny z prototypu; nie symulacja pojedynczego zdarzenia |
| B03 | Fe-56 i sąsiednie izotopy | Wysokie B/A, porównanie separacji | Fe nie jest automatycznie maksimum B/A wszystkich nuklidów |
| B04 | O-24, O-28 | Granica neutronowa i rola oddziaływań 3N | Użyj danych stanów związanych/rezonansów, nie samej obecności rekordu |
| B05 | Li-7 / Be-7; inne pary mirror | Asymetria wiązania, Coulomb, CSB | Zgodne stany kwantowe |
| B06 | Ca-40, Ca-48, Ni-56, Pb-208 | Znane efekty powłokowe | Nie zakładać, że jedna liczba magiczna jest uniwersalna w całym krajobrazie |
| B07 | Z=114/118/119/120/126, N=184 | Wrażliwość predykcji w obszarze superciężkim | Nie są zestawem potwierdzonych stabilnych jąder |
| B08 | Izolowane Fe I | Energia jonizacji i widmo | Oddziel od metalicznego żelaza |
| B09 | Grafit vs diament | Odmienne przewodnictwo, ten sam pierwiastek | Faza, kierunek, temperatura, defekty |
| B10 | α-Fe vs Cu | Ferromagnetyczny metal vs metal bez spontanicznego ferromagnetyzmu | Zdefiniować fazę i T; α-Fe traci porządek w okolicy 1043 K |
| B11 | Si i Ge | Półprzewodniki | Temperatura, domieszkowanie, metoda gap |
| B12 | Ferryt, np. NiFe₂O₄ | Magnetyczny materiał o ograniczonym przewodnictwie | Konkretny skład, faza, stan defektów |
| B13 | NiO | Test silnych korelacji / błędów prostego DFT | Porównanie DFT, lepszej metody i eksperymentu |
| B14 | Konwencjonalny nadprzewodnik | Stan kolektywny i przejście fazowe | Nie utożsamiać z pairingiem jądrowym poza formalną analogią |
| B15 | Dwupoziomowy układ | Analityczna geometria kwantowa | Znana metryka, test zmiany fazy |
| B16 | Zimna materia neutronowa / beta equilibrium | EOS, μ_i, symetria gęstościowa | Nie traktować jak zwykłego izolowanego nuklidu |

Każdy z tych przypadków wymaga własnego rekordu źródłowego i ilościowego pomiaru. Nie przypisano arbitralnych liczb dla gapów, przewodności, rozpadów ani czasów życia nieznanych jąder.

## 8. Manifest importu i polityka pochodzenia

```yaml
source_id: D01
source_name: null
source_url: null
edition: null
publication_date: null
retrieved_utc: null
sha256: null
license_or_access_terms: null
raw_filename: null
parser_version: null
unit_conventions: null
flag_mapping: null
record_count_raw: null
record_count_normalized: null
rejected_rows: []
known_limitations: []
training_data_lineage: null
```

Każdy import: pobierz → zachowaj raw → oblicz hash → potwierdź wersję i licencję → parsuj bez nadpisywania → sprawdź przypadki graniczne → policz braki i konflikty → wersjonuj normalized → udostępnij test split. Nowe wersje nie nadpisują starych. Cytuj źródło bezpośrednio przy wyniku. Nie udostępniaj danych objętych ograniczeniami licencji; zamiast tego podaj procedurę ich uzyskania i minimalny manifest.
