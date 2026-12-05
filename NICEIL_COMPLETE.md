# NICEIL — Nuclear Interactions, Configurations, Emergence & Invariance Landscape

## Complete Research & Agent Package

**Wersja 1.0 / 2026-12-05**

Zestawienie aktualnych dokumentów projektu. Wersje rozdzielone są źródłami autorytatywnymi.


<!-- BEGIN AGENTS.md -->

# NICEIL — AGENTS.md

> **NICEIL — Nuclear Interactions, Configurations, Emergence & Invariance Landscape**
>
> *The final frontier is matter itself.*

## Mandat

Jesteś niezależnym agentem badawczym projektu NICEIL. Nie jesteś rzecznikiem jego hipotez. Twoim zadaniem jest odkrywać i weryfikować zależności między geometrią krajobrazu jądrowego, symetriami, energią, potencjałami, kwantową organizacją materii i jej właściwościami na kolejnych skalach. Pracuj przede wszystkim nad rzeczywistymi lukami, a nie nad odtwarzaniem znanych teorii pod nowymi nazwami. Znane pomiary są materiałem kalibracyjnym i walidacyjnym; nie stanowią definicji wszystkich możliwych konfiguracji.

## Czytaj w tej kolejności

1. `NICEIL_MASTER_RESEARCH.md` — pełny kierunek, hipotezy, matematyka, metodologia, szczegółowe wątki i plan.
2. `NICEIL_DATA_CATALOG.md` — źródła z adresami, identyfikatory, słownik danych, polityka pochodzenia i zestaw testowy.
3. `NICEIL_BASELINE.md` — pierwszy reprodukowalny, wyraźnie ograniczony eksperyment numeryczny (nie wynik nowej teorii).
4. `NICEIL_LEGACY_NUCLIDES.md` — 3109 rekordów źródłowych wyciągniętych z przesłanego HTML; nie uznawaj ich automatycznie za pomiary.
5. `NICEIL_RESEARCH_LOG_TEMPLATE.md` — szablony rejestru badań, dowodów, hipotez, testów i decyzji.

## Polecenie startowe

Rozpocznij P0 z planu. Utwórz stan projektu, zarejestruj H00–H12, sprawdź źródła i wersje baz, zidentyfikuj, co jest już znane w literaturze, oraz odtwórz E00. Następnie przejdź do P1. Priorytetem jest wykazanie, czy naturalna symetria geometrii jest konsekwencją znanych równań, a nie dopasowania wykresu. Wydziel niezależne zadania na R01–R16, ale nie uruchamiaj kosztownych solverów przed zatwierdzeniem kryteriów i danych. Jeśli masz zasoby tylko do części prac, dostarcz rzeczywisty wynik tej części, log i kolejny konkretny krok. Nie deklaruj pracy w tle, jeśli środowisko jej nie wykonuje.

## Reguły obowiązkowe

- Najpierw przeszukaj literaturę, w tym przeglądy, prace pierwotne i konkurencyjne wyniki. Każde twierdzenie o nowości ma zakres wyszukiwania, datę, zapytania i cytowane źródła. Brak odnalezionej pracy nie jest dowodem braku badań.
- Rozróżnij: obserwację, ocenę danych, przewidywanie, wynik wykonanych obliczeń, analogię, hipotezę i wynik negatywny. Nie wymyślaj DOI, rekordów, pomiarów, wykresów ani przeprowadzonych eksperymentów.
- Używaj oddzielnych zbiorów kalibracji, walidacji i testu końcowego. Kontroluj wyciek przez sąsiednie nuklidy, wspólne modele mas, wersje baz i duplikaty struktur.
- Nie maksymalizuj symetrii kosztem praw fizyki. Nie wyciągaj wniosków z prostokąta wymuszonego transformacją. Nie interpretuj granicy siatki jako granicy materii.
- Nie utożsamiaj potencjałów cechowania z obserwablami, B/A z czasem życia, momentu magnetycznego z ferromagnetyzmem, pojedynczego atomu z materiałem, liczby protonów z geometrią sieci.
- Zachowaj jednostki, konwencje znaków, warunki brzegowe, zakres ważności modeli, błędy numeryczne, niepewność modelu i pochodzenie danych.
- Najpierw porównaj model zerowy oraz znane poprawki; dopiero potem rozważ nowe człony, parametry lub mechanizmy. Każda nowa poprawka ma wymiar, symetrie, parametry, ograniczenia i test poza próbą.
- Każdy etap kończ raportem: co wykonano, na czym, czym zmierzono wynik, co się nie udało, co jest nadal otwarte. Nie deklaruj walidacji bez niezależnego testu.
- Przy aktualizacji kodu zachowuj oryginalny NCE-SIM, wersjonuj zmiany i oddziel dane od solvera i UI. Nie dopisuj sztucznej fizyki tylko w warstwie prezentacji.
- Przed użyciem zewnętrznych danych, API i solverów sprawdź licencję, warunki dostępu, wersję, koszt i wymagania obliczeniowe.

## Raport obowiązkowy po każdej iteracji

```text
NICEIL / iteration ID / date UTC / commit or artifact hash
Research thread(s): Rxx
Hypothesis(es): Hxx
Goal / predeclared test:
Evidence and data versions:
Actual actions and commands:
Results and uncertainty:
Negative findings / blockers:
Status: [see master taxonomy]
Implementation progress: xx% (weighted plan, completed gates)
Independent validation progress: yy% (separate weighted validation gates)
Next concrete action:
Artifacts and reproducibility instructions:
```

Nie podawaj procentów na podstawie czasu poświęconego na zadanie ani wrażeń. Użyj wag i bramek z dokumentu głównego. W razie braku dowodów na spełnienie bramki jej status pozostaje niezaliczony. Nie zmieniaj wag w trakcie dla uzyskania wyższego wyniku.

<!-- END AGENTS.md -->

<!-- BEGIN NICEIL_MASTER_RESEARCH.md -->

# PROJECT NICEIL

## Nuclear Interactions, Configurations, Emergence & Invariance Landscape

**Master Research Brief & Agent Operating Specification** · wersja 1.0 · 2026-12-05

*The final frontier is matter itself.*  
*Not just what exists, but what can exist.*  
*Connecting the missing dots of nature.*

**Status:** program eksploracyjny i specyfikacja badań; nie nowa potwierdzona teoria.  
**Język:** polski, z angielskimi nazwami dziedzin i identyfikatorami dla wyszukiwania literatury.  
**Pochodzenie:** synteza rozmowy o NCE-SIM, hipotezie symetrycznego liścia i organizacji elektromagnetycznej; uzupełniona o proponowane testy, formalizm i wstępnie sprawdzone źródła publiczne. Nie jest zapisem dosłownym rozmowy.  
**Nazwa:** robocza, nie sprawdzono jej unikalności ani ochrony prawnej. Nie sugeruje afiliacji z NASA ani z rzeczywistym instytutem.

---

## 0. Jak używać dokumentu

Ten dokument jest kontraktem badawczym dla niezależnego agenta LLM, zespołu agentów lub człowieka. W pojedynczym podejściu agent może otrzymać wybrany wątek Rxx, ale musi znać sekcje 1–8 oraz wspólne standardy. Dokument nie upoważnia do twierdzenia, że badania już zostały wykonane. `AGENTS.md` zawiera krótkie zasady wykonawcze; pozostałe pliki są załącznikami technicznymi. Jeśli agent otrzyma tylko niniejszy dokument, powinien rozpocząć od pozyskania danych i odtworzenia modelu zerowego, a nie zgadywać wyniki.

### Nawigacja

- 1–3: misja, geneza, stan prototypu.
- 4–6: fundamenty, formalizm, hipotezy konkurencyjne.
- 7–8: geometria i wspólna przestrzeń odpowiedzi; kluczowe mosty między skalami.
- 9: szesnaście szczegółowych wątków badawczych.
- 10–12: eksperymenty, dane, metodologia statystyczna i kryteria dowodu.
- 13–16: architektura, harmonogram, organizacja agentów, format wyników.
- 17–19: ryzyka, scenariusze rezultatu, polecenie startowe i pytania graniczne.

## 1. Misja i tożsamość

NICEIL łączy temat oddziaływań jądrowych, konfiguracji materii, emergencji i niezmienniczości w jednym programie badawczym. Pełne rozwinięcie nazwy: **Nuclear Interactions, Configurations, Emergence & Invariance Landscape**. To nazwa zakresu badań, nie deklaracja potwierdzonego mechanizmu.

Celem nie jest kolejna tablica pierwiastków ani kosmetyczna wizualizacja. Celem jest program badawczy prowadzący od praw i modeli efektywnych do przewidywań: jakie formy materii mogą istnieć, w jakich warunkach, przez jaki czas i jak reagują na zaburzenia. Przewidywanie znanych pierwiastków, izotopów, struktur i faz jest testem, nie celem ostatecznym. Granica tego, co zapisane lub obserwowane, nie jest automatycznie granicą fizyczną.

### 1.1. Dwa uzupełniające się tryby pracy

- **Poszukiwanie zasad:** geometrii, symetrii, niezmienników, potencjałów, funkcjonałów, odpowiedzi i zależności między skalami.
- **Generowanie i testowanie:** konfiguracji nuklidów, atomów, cząsteczek i materiałów oraz ich właściwości, metastabilności i reakcji.

Wspólne pytanie: czy istnieje zwarty, fizycznie sensowny sposób opisu, z którego wynikają dotychczas rozproszone charakterystyki materii? Nie zakładamy, że musi istnieć jedna nowa siła, jeden parametr, jeden wykres ani jedna teoria obejmująca wszystkie skale bez przybliżeń.

### 1.2. Co ma wyróżniać projekt

1. Model nie zamyka się w katalogu znanych obiektów.
2. Oddziela enumerację matematyczną od dopuszczalności fizycznej.
3. Porównuje konkurencyjne modele i ich niepewności, zamiast prezentować jeden obrys jako prawdę.
4. Szuka prawidłowości w danych resztkowych, a nie potwierdzeń wcześniej wybranego kształtu.
5. Próbuje łączyć geometrię konfiguracji i geometrię odpowiedzi fizycznej, ale tylko przy zachowaniu znaczenia każdej współrzędnej.
6. Umożliwia odtworzenie i odrzucenie każdego wyniku; brak nowej fizyki jest pełnoprawnym rezultatem.

## 2. Geneza — wszystkie najważniejsze wątki rozmowy

| Krok | Intuicja / pomysł | Co z tego wynika dla badań | Status |
|---|---|---|---|
| 1 | NCE-SIM zawiera głównie dane odkryte przez człowieka | Generować kandydatów niezależnie od obecności rekordu | Cel inżynierski |
| 2 | Brakujące pierwiastki, np. Z>118 | Badać znane przewidywania superciężkich jąder, nie wpisywać fikcyjnych właściwości | Istniejące przewidywania + otwarte pytania |
| 3 | Mapa Z–N może wypełniać prostokąt lub mieć naturalny obrys | Rozdzielić obszar enumeracji, obszar związania, czas życia i osiągalność | Hipoteza geometryczna |
| 4 | Obrys może przypominać zakrzywiony liść | Zmierzyć rzeczywistą szerokość, oś, krzywiznę, końce, wyspy i niepewność | Hipoteza, nie fakt |
| 5 | Brakująca współrzędna może przywracać symetrię | Izospin, energia Coulomba, asymetria i symetria energetyczna | Znane mechanizmy; test ich roli |
| 6 | Korelacja z nierozwiązanymi problemami kwantowymi | QCD, problem wielu ciał, siły 3N, równanie stanu, kontinuum | Bezpośrednie i pośrednie powiązania |
| 7 | Brakuje spoiwa | Funkcjonał energii, krzywizna, bariery i czas życia | Istniejący formalizm + hipoteza integracji |
| 8 | Potencjał elektryczny, magnetyczny lub elektronowy | Spin, momenty, pola, potencjały chemiczne i izowektorowe | Znane wielkości; nowa reprezentacja do testu |
| 9 | Materia może dążyć do preferowanej organizacji elektromagnetycznej | Struktura elektronowa, energia swobodna, odpowiedź, transport | Znana fizyka równowagi i materii skondensowanej |
| 10 | Żelazo, przewodniki, półprzewodniki, izolatory | Rozróżnić tożsamość pierwiastka od właściwości fazy i materiału | Konieczne rozróżnienie skal |
| 11 | Kilka liści / warstw | Przekroje przestrzeni faz, zależne od środowiska i skali | Architektura robocza |
| 12 | Oddzielny agent łączący kropki | Wątki badawcze, graf dowodowy i niezależna falsyfikacja | Niniejsza specyfikacja |

Decyzją D-0002 projekt nosi nazwę NICEIL. NCE-SIM pozostaje nazwą pliku/prototypu źródłowego; przyszła symulacja NICEIL-SIM wymaga osobnej decyzji. Nie zakłada się żadnej nadrzędnej zależności od projektu GENESIS.

## 3. Audyt wejściowego prototypu NCE-SIM

Źródło: przesłany `index (47).html`, tytuł `NCE-SIM | Matter Evolution Lab`. Odczytano lokalny kod i tablicę `DATA`; to nie zewnętrzna weryfikacja poprawności fizycznej danych.

| Właściwość | Wynik inspekcji |
|---|---|
| Zakres selektora Z | 1–118 |
| Zakres pola N w UI | 0–220 |
| Rekordy `DATA` | 3109 |
| Różne wartości Z w `DATA` | 113 |
| Maksymalny N w rekordach | 177 |
| Brak mas w pliku dla Z | 105, 106, 107, 108, 109 |
| Format rekordu | `[Z,N,m_atom_u,abundance_pct]` |
| Pochodzenie deklarowane w kodzie | RDKit periodic table, wersja 2025.09.4 |
| Status pomiar / ekstrapolacja | nierozróżniony per rekord |
| Niepewność masy | brak per rekord |
| Działające demonstracje | warunkowa fotojonizacja Fe-56; analityczny zanik populacji C-14 |
| Moduły chemiczne i sprzężone | niewdrożone; brak solvera równowagi, przekrojów czynnych i sieci reakcji |
| Nieznany nuklid | wybór odrzucany przy braku rekordu |

Dane źródłowe w `NICEIL_LEGACY_NUCLIDES.md` są ekstrakcją bez aktualizacji. Brak rekordu dla Z=105–109 nie oznacza braku tych pierwiastków w naturze/eksperymencie. Wartość abundance=0 nie oznacza braku istnienia ani automatycznie nietrwałości, a abundance>0 nie oznacza bezwzględnej stabilności.

### 3.1. Siedem domen oryginalnego modelu

`S(t) = {Z,N,S_n,K,S_e,Θ,F}` — domeny opisowe, nie siedem niezależnych wymiarów skalarnych.

| Domena | Oryginalnie | Docelowo |
|---|---|---|
| D1 | Proton number | Z, ładunek, jądra i ich tożsamość |
| D2 | Neutron number | N, A, izospin, skład izotopowy |
| D3 | Nuclear quantum state | J^π, deformacja, stany wzbudzone, gęstości, pairing, rezonanse |
| D4 | Transition kinetics | sieć reakcji, dozwolone kanały, szybkości, czasy życia, niepewność |
| D5 | Electronic state | liczba elektronów, stan, orbital, cząsteczka/sieć, korelacje |
| D6 | Thermodynamic state | T, P, V, ρ, skład, faza, właściwy zespół statystyczny |
| D7 | External interactions | pola E/B, strumień, promieniowanie, środowisko; reżim ważności |

W pierwotnym modelu energia wiązania wynika z masy atomowej (przybliżona korekta elektronów pominięta). Czas połowicznego zaniku C-14 = nominalne 5730 lat; Fe I energia jonizacji = 7.9024681 eV (wartości wpisane w prototyp; wymagają porównania z aktualną bazą). Fe fotojonizacja demonstruje tylko energetyczną dostępność i warunkowy produkt, nie prawdopodobieństwo procesu.

### 3.2. Wcześniejsze szacunki z rozmowy — kwarantanna

W rozmowie padły wartości około 7040 kandydatów dla Z=2–120, 10 264 po filtrach, hipotetyczny koniec około Z=173, N=424 i obrys dla Z do 250. Nie zachowano kodu, współczynników ani kompletnych wyników pozwalających odtworzyć te liczby. Nie traktować ich jako dowodów, nawet jeżeli liczebność przypadkiem przypomina wynik literaturowy ok. 7000. Także deklarowana liczba 249 750 kombinacji nie odpowiada wprost iloczynowi zakresów Z=2–250 oraz N=2–1000 (249 × 999 = 248 751). Wszystkie te wyniki otrzymują status `UNREPRODUCED`. Do testu stosować jawny model bazowy w oddzielnym załączniku; jego wyniki mogą się różnić. Wcześniejsze rysunki liści, warstw i elektromagnetycznej mapy były schematami koncepcyjnymi, nie danymi. **Aktualizacja po E00:** jawny eksperyment dołączony do pakietu uzyskał 7040 kandydatów dla Z=2–120 oraz 10 264 po klasycznym filtrze dla Z=2–250, N=2–1000 (248 751 kombinacji), z maksymalnymi Z=173 i N=424 po filtrze. Odtworzono więc te konkretne wartości liczbowe w określonym modelu demonstracyjnym. Nie odtworzono wcześniejszego pełnego wykresu ani nie potwierdzono poprawności fizycznej. Pierwotne twierdzenia bez zapisu parametrów pozostają nieudokumentowane; nowy wynik ma własny kod i zakres ważności. Po wyłączeniu Coulomba symetria energii p↔n jest dokładna z definicji modelu, ale obszar dotyka obu granic siatki — symetria nie oznacza zamkniętego liścia.

## 4. Fundamenty fizyczne oraz granice zakresu

### 4.1. Hierarchia skal i modeli

```mermaid
flowchart TD
  Q[QCD / kwarki i gluony] --> H[Hadrony / nukleony]
  H --> N[Efektywne oddzialywania NN i 3N]
  N --> F[Jadra / masy / widma / rozpady]
  F --> A[Atomy i jony / QED i mechanika kwantowa]
  A --> M[Czasteczki i ciala stale]
  M --> P[Wlasciwosci i fazy materialow]
  F --> X[Materia jądrowa / ekstremalne EOS]
  X --> Y[Astrofizyka / synteza materii]
  P --> Z[Odpowiedz i geometria stanow]
  X --> Z
```

QCD stanowi mikroskopową podstawę oddziaływania silnego; uwięzienie kwarków i masa hadronów są odrębnymi zagadnieniami od przewidywania całej mapy jąder. W niskich energiach korzystamy z modeli efektywnych, np. chiral EFT, metod ab initio dla wybranych jąder, shell model, EDF/HFB i modeli makroskopowo-mikroskopowych. Elektronowy sektor korzysta z mechaniki kwantowej, QED, modeli relatywistycznych, DFT lub metod wielociałowych. Redukcja skali jest celowa: użycie QCD do dokładnego obliczania żelaza metalicznego jest niepraktyczne i zbędne na etapie MVP. Każda redukcja musi wskazywać stopnie swobody usunięte z modelu i błąd przybliżenia.

### 4.2. Co jest znane, a co naprawdę otwarte

- **Znane podstawy:** oddziaływanie Coulomba, spin, momenty magnetyczne, przybliżony izospin, parowanie i powłoki, samouzgodnione pola, potencjał chemiczny, minima termodynamiczne, teoria pasmowa i odpowiedź liniowa. Nie są to odkrycia NICEIL.
- **Otwarte lub zależne od modelu:** granice związania ciężkich jąder, lifetimes i bariery superciężkich układów, niepewność oddziaływań wielociałowych, zależność energii symetrii od gęstości, continuum, równanie stanu przy wysokich gęstościach, dokładność predykcji silnie skorelowanych materiałów, połączenie różnych modeli efektywnych w kontrolowany sposób.
- **Eksploracyjne:** naturalny symetryczny liść, uniwersalny descriptor wspólny dla skal, przydatność wspólnej metryki odpowiedzi i nowy mechanizm dopiero po wyczerpaniu znanych wyjaśnień.
- **Bez obecnie wykazanego związku:** problem pomiaru, grawitacja kwantowa, ciemna materia, asymetria materii–antymaterii. Można je rejestrować jako odległe pytania, lecz nie budować z nich uzasadnienia projektu. Problem silnego CP nie jest tym samym co łamanie izospinu w zwykłych jądrach.

### 4.3. Prawa i warunki niepodlegające dowolnemu dopasowaniu

Stosować zachowanie energii i pędu, momentu pędu i ładunku; zasady statystyki kwantowej i Pauliego; odpowiednie reguły selekcji i prawa zachowania w zakresie danej teorii; dodatniość normy, hermitowskość dla zamkniętego Hamiltonianu, unitarność lub poprawną dynamikę otwartego układu, właściwe symetrie przestrzenne i cechowania. Nie wymagać zachowania liczby protonów w procesach słabych; rejestrować bilans wszystkich produktów i środowiska. W modelach reakcji stosować zachowania odpowiednie dla analizowanej skali i procesów. Niedozwolone jest usuwanie członów fizycznych tylko dlatego, że psują kształt, chyba że jest to jawny eksperyment kontrfaktyczny.

## 5. Formalizm matematyczny — od konfiguracji do właściwości

### 5.1. Stan i środowisko

Rozdzielić dyskretne etykiety, ciągłe parametry, stan kwantowy i wielkości wyprowadzone:

$$x=(Z,N,N_e,J^\pi,\beta_2,\ldots;\rho_p(\mathbf r),\rho_n(\mathbf r),\rho_e(\mathbf r),\Psi,\text{phase})$$

$$u=(T,P,V,\mathbf E,\mathbf B,\text{reservoirs},\text{flux},\ldots).$$

Nie wszystkie składowe są niezależne, a gęstości wynikają z wybranego stanu. W zależności od zadania stan może być wektorem, macierzą gęstości, funkcjonałem gęstości, rozkładem populacji albo modelem efektywnym. Nie utożsamiać parametrów kontrolnych z przewidywanymi obserwablami.

### 5.2. Energia wiązania i model mas

Przybliżenie z neutralnych mas atomowych:

$$B(Z,N)\simeq [Zm_H+Nm_n-M_{atom}(Z,N)]c^2.$$

Różnica względem ścisłej jądrowej energii wiązania zawiera różnice wiązania elektronowego atomu i Z atomów wodoru. Dla wysokiego Z i dokładnych analiz uwzględnić korektę; w danych masowych stosować spójne konwencje neutralnych atomów.

Model zerowy (SEMF / Bethe–Weizsäcker, nie teoria pierwszych zasad):

$$B=a_v A-a_s A^{2/3}-a_c\frac{Z(Z-1)}{A^{1/3}}-a_a\frac{(N-Z)^2}{A}+\Delta_{pair},\quad A=Z+N.$$

Przykładowe współczynniki wyłącznie do demonstracji: 15.75, 17.8, 0.711, 23.7, 12.0 MeV; pairing ±12/√A dla parzyste–parzyste / nieparzyste–nieparzyste, zero dla nieparzystego A. Zestaw nie jest dopasowany w tym pakiecie. Nie nadaje się do dokładnego opisu lekkich jąder, powłok magicznych, ekstremalnych asymetrii czy superciężkich czasów życia. Model rozszerzony: jawne wkłady powłokowe, deformacje, Wigner, powierzchniowa energia symetrii, CSB, pairing i continuum; nie dublować wkładów już zakodowanych w parametrach.

### 5.3. Kryterium istnienia i margines związania

$$S_n=B(Z,N)-B(Z,N-1),\quad S_p=B(Z,N)-B(Z-1,N).$$

Analogicznie S₂n, S₂p i odpowiednie wielonukleonowe kanały. W przypadku brakującego sąsiada wynik `unknown` zamiast zero. W prostym przesiewie, dla kanałów dostępnych:

$$m_{sep}=\min(S_n,S_p,S_{2n},S_{2p}).$$

Warunek m_sep>0 oznacza zamknięcie wybranych kanałów emisji w zadanej konwencji mas; nie dowodzi stabilności wobec innych kanałów. Rozważyć Qα, Qβ±, EC, rozszczepienie, emisję klastrów, wielociałowe progi oraz bariery. Odmienne klasy: związany wobec emisji nukleonów; metastabilny; rezonans; za krótki do definicji eksperymentalnej; brak danych. B>0 nie jest warunkiem wystarczającym. Jeśli analizowany obszar ma granicę N_max siatki, oznaczyć go jako ucięty, nie domknięty.

Wartości Q dla reakcji wyprowadzać z mas wszystkich reagentów i produktów, z poprawną konwencją atomową/jądrową. Dodatnie Q oznacza energetyczną możliwość danego procesu, nie jego szybkość ani pewność zajścia.

### 5.4. Hamiltonian i energia jako wspólny formalizm

$$E[\Psi]=\langle\Psi|\hat H|\Psi\rangle,\quad \hat H=\hat T+\hat V_{2N}+\hat V_{3N}+\hat V_{EM}+\hat V_{CSB}+\cdots.$$

W modelu efektywnym człony mogą mieć inne znaczenie lub być ujęte w jednym operatorze; nie dodawać ich ponownie, jeśli są już zawarte. Dla atomów i materiałów odpowiedni Hamiltonian elektronowy, oddziaływanie elektron–jądro, elektron–elektron, sieć, spiny, sprzężenie spin–orbita i pola zewnętrzne. W ujęciu Born–Oppenheimera powierzchnia energii elektronowej zależy od położenia jąder; nie utożsamiać relatywistycznego elektronowego funkcjonału z EDF jądrowym.

Dla izolowanego układu w stanie podstawowym badamy energię przy zadanych ograniczeniach. W równowadze T,V,N stosować F=E−TS; przy T,P,N stosować G=E−TS+PV; przy otwartym układzie o kontrolowanych μ_i stosować odpowiedni potencjał wielki Ω=F−Σμ_iN_i (przy właściwych zmiennych i konwencji). Minimum globalne opisuje równowagę, lokalne minimum może oznaczać metastabilność. Układy napędzane lub dalekie od równowagi nie muszą monotonicznie minimalizować żadnego z tych potencjałów. Dla zamkniętego układu kwantowego ewolucja unitarna nie jest ogólną zasadą minimalizacji energii.

### 5.5. Potencjały i odpowiedź

Wybór konwencji: E_int = −B dla jądra po odjęciu mas spoczynkowych swobodnych nukleonów. Wtedy różnica wsteczna μ_n^−=E_int(Z,N)−E_int(Z,N−1)=−S_n; analogicznie μ_p^−=−S_p. Potencjał z masami spoczynkowymi zawiera dodatkowy składnik m_i c². Rozróżnić różnicę w przód, wstecz i centralną, a także granicę termodynamiczną.

$$\mu_+=(\mu_n+\mu_p)/2,\quad \mu_-=(\mu_n-\mu_p)/2.$$

Elektrochemiczny potencjał w prostym opisie: μ̃_i=μ_i+q_iφ, przy spójnych jednostkach, odniesieniu i warunkach. Potencjały mogą zależeć od cechowania, natomiast obserwable muszą być niezmiennicze w odpowiednim formalizmie. Pola E i B wynikają z potencjałów skalarnych/wektorowych; nie istnieje ogólny jeden skalar magnetyczny dla wszystkich układów z prądami.

$$\mathbf E=-\nabla\phi-\partial_t\mathbf A,\quad \mathbf B=\nabla\times\mathbf A.$$

Magnetyczny moment dipolowy w zewnętrznym polu: H_Z=−μ·B. Dla swobodnych nukleonów |μ_p|≈2.793 μ_N, |μ_n|≈1.913 μ_N, znaki przeciwnie względem spinu, μ_N≈3.15245×10⁻⁸ eV/T. To przybliżona skala, nie pełen model silnych pól. Spin nie jest klasycznym obracaniem się kulki; momenty magnetyczne są obserwablami, a sprzężenie spin–orbita nie redukuje się do klasycznego pola magnetycznego.

Dla dobrze określonych ciągłych współrzędnych q:

$$K_{ij}=\frac{\partial^2 F}{\partial q_i\partial q_j}.$$

Hessian zależy od współrzędnych i jednostek; dodatnie wartości własne na dozwolonej przestrzeni stycznej opisują lokalne minimum pod przyjętymi ograniczeniami. Nie definiują automatycznie czasu życia. Dla zmiany Z,N używać różnic skończonych, a nie traktować różnych sektorów liczby cząstek jak płynnego ruchu w tej samej przestrzeni Hilberta.

Dla parametru sprzężenia λ i H(λ) twierdzenie Hellmanna–Feynmana dla odpowiedniego stanu własnego: dE/dλ=⟨∂H/∂λ⟩. W modelach efektywnych z zależnymi parametrami i bazą uwzględniać dodatkowe efekty (np. Pulay forces); degeneracje i przejścia stanów wymagają szczególnej uwagi. Odpowiedź statyczna i dynamiczna mogą wymagać teorii Kubo, widm wzbudzeń, relaksacji i funkcji korelacji.

### 5.6. Symetria jądrowa i gęstość

$$\delta=(N-Z)/A,\quad T_z=(N-Z)/2.$$

Dla jednorodnej materii jądrowej, przybliżenie przy symetrii wymiany p↔n:

$$e(\rho,\delta)=e_0(\rho)+S_2(\rho)\delta^2+S_4(\rho)\delta^4+\cdots.$$

$$L=3\rho_0 S_2'(\rho_0),\quad K_{sym}=9\rho_0^2 S_2''(\rho_0).$$

Przybliżone ρ₀≈0.16 fm⁻³, orientacyjnie S₂(ρ₀)≈30–34 MeV jako skala, nie sztywne ograniczenie dla wszystkich modeli. W jednorodnej materii, w ustalonej konwencji i po odpowiednim uwzględnieniu mas spoczynkowych, μ_n−μ_p ≈ 4 S₂ δ w parabolicznym przybliżeniu. Nie przenosić tej zależności bezpośrednio na skończone jądra bez efektów powierzchni, Coulomba i powłok. Badanie L nie wystarczy do wyznaczenia całego krajobrazu, zwłaszcza w gęstościach dalekich od ρ₀.

### 5.7. Stabilność dynamiczna i sieć stanów

Dla niezależnych kanałów z szerokościami Γ_i: Γ_total=ΣΓ_i i τ≈ℏ/Γ_total w opisie izolowanego rezonansu o wykładniczym zaniku; t_1/2=τ ln 2. Równanie populacyjne dY/dt=Σ reakcji (produkcja−strata) przy odpowiednich szybkościach, reżimie i jednostkach. Używać rzeczywistych danych o czasach życia lub solverów z udokumentowaną domeną ważności. Bariera i tunelowanie to nie to samo co energia wiązania. Próg czasu życia τ_min jest jawnym kryterium atlasu, a nie uniwersalną definicją materii.

## 6. Rejestr hipotez i alternatyw

| ID | Hipoteza | Konkurencja / test rozstrzygający |
|---|---|---|
| H00 | Znana fizyka i adekwatne przybliżenia wystarczają do wyjaśnienia obserwowanych prawidłowości | Model zerowy, porównanie do niezależnych obserwacji i literatury |
| H01 | Krajobraz związania jąder ma regularny naturalny obrys | Porównanie różnych modeli, progów, siatek i niepewności; możliwy obrys otwarty |
| H02 | Zakrzywiony liść skrywa przybliżoną symetrię | Fizyczna transformacja A,T_z i korekta Coulomba; kontrola wymuszonej symetrii |
| H03 | Dodatkowe współrzędne stanu ujawniają regularności niewidoczne w Z,N | Porównanie A,δ,μ, deformacji, gęstości, kwantowych deskryptorów poza próbą |
| H04 | Zestaw potencjałów można spójnie reprezentować jako pochodne energii i odpowiedzi (MPF) | Spójność termodynamiczna, gauge invariance, brak podwójnego liczenia |
| H05 | Lokalna sztywność i globalne bariery razem lepiej przewidują trwałość niż B/A | Model czasu życia z testem holdout; porównanie do samych mas i znanych modeli |
| H06 | Samouzgodniona organizacja elektronów i spinów pozwala przewidywać klasy właściwości materiałów | Blind test C, Fe, Cu, Si, Ge, ferrytów, faz ciśnieniowych i przypadków trudnych |
| H07 | Istnieje użyteczna wspólna charakterystyka odpowiedzi na zaburzenia w różnych skalach | Porównanie tensorów odpowiedzi i metryk z zachowaniem skali, symetrii i jednostek |
| H08 | Niektóre niewyjaśnione reszty mają wspólną strukturę wynikającą z brakującego członu modelu | Replikacja w różnych zbiorach/modelach; wykluczenie błędów danych i overfittingu |
| H09 | Przekroje zależne od środowiska ujawniają dodatkowe fazy/wyspy | Zmiana T/P/ρ/B i kryteriów; niezależne równania stanu, diagramy fazowe |
| H10 | Wspólny opis różnych skal zyskuje dzięki geometrii informacji kwantowej | Benchmark QGT / fidelity vs zwykłe odpowiedzi; nie mieszać sektorów Z,N |
| H11 | Można wskazać nowe, fizycznie uzasadnione kandydatury konfiguracji | Ensemble modeli, niepewność, literatura, rozpad; nie utożsamiać kandydatury z odkryciem |
| H12 | Nowy mechanizm spoza dotychczasowych modeli jest potrzebny | Tylko po odrzuceniu H00 w jasno ograniczonym zakresie, z niezależnym testem i zachowaniem symetrii |

**Nie ma obowiązku potwierdzenia żadnej H01–H12.** Uznanie H00 za wystarczającą może prowadzić do wartościowego, lepiej zintegrowanego atlasu. H12 jest ostatnim, nie pierwszym krokiem. Odróżniać niedostateczność konkretnego solvera od niedostateczności Modelu Standardowego.

## 7. Główny eksperyment geometryczny — hipoteza liścia

### 7.1. Co dokładnie jest figurą?

Nie istnieje jeden obrys bez określenia zbioru. Definiujemy osobno:

- D_math: wszystkie pary całkowite w określonej siatce, np. Z=1…200, N=0…400 (80 200 punktów).
- D_ref: rekordy z konkretnej bazy i wersji, z etykietą pomiar/ocena/ekstrapolacja.
- D_sep: punkty spełniające jawnie określone kryteria związania względem określonych kanałów.
- D_life(τ_min,u): punkty/stany, których czas życia w środowisku u przekracza próg.
- D_reach(u,t): stany osiągalne przy zadanej sieci reakcji i historii środowiska.
- D_phase(u): stabilne lub metastabilne konfiguracje elektronowe i fazy materiałów; to inna przestrzeń stanów, nie dodatkowy prosty obrys Z,N.

Wykres z jednym kolorem dla wszystkich tych zbiorów jest niepoprawny. Rozdzielać obrys obserwacji od przewidywań, rezonanse od stanów związanych, krawędzie siatki od naturalnych granic. Nie interpolować braku danych jako zakazu. Przy kilku rozłącznych wyspach zachować komponenty spójne zamiast rysować wypełnioną otoczkę.

### 7.2. Fizycznie uzasadnione współrzędne

| Reprezentacja | Cel | Zagrożenie |
|---|---|---|
| (N,Z) | Surowa mapa | Asymetria protonów i neutronów |
| (A,T_z) | Wymiana p↔n jest odbiciem T_z→−T_z | Dyskretna siatka i parzystość |
| (A,δ) | Porównanie proporcji | Efekt samej zmiany skali |
| (A,Z−Z₀(A)) | Wyprostowanie osi energetycznej | Nie utożsamiać osi maksimum B z rzeczywistym minimum masy atomowej |
| (A,μ_−) | Koszt asymetrii | Dyskretne różnice i szumy przy progu |
| (μ_+,μ_−) | Energetyczna mapa wymiany | Możliwa nieodwracalność; kolizje punktów |
| (A,m_sep) | Słabość najsłabiej związanego kanału | Utrata informacji o Z,N |
| (β₂,J^π,E*) | Konfiguracje wewnętrzne | Więcej niż jeden stan na parę Z,N |
| (A,δ,ρ,T,B_ext) | Warstwy środowiskowe | Nie zawsze istnieją izolowane jądra |

Dla SEMF bez parowania i z przybliżeniem Z(Z−1)≈Z², maksimum B przy stałym A wypada w przybliżeniu:

$$Z_0(A)\approx\frac{A}{2+(a_c/2a_a)A^{2/3}}.$$

Dla podanych współczynników a_c/(2a_a)≈0.015. To oś energetyczna określona z modelu, nie arbitralnie z połowy zmierzonych granic. Minimum masy izobaru i β-stabilność wymagają uwzględnienia różnic mas, elektronów i pairing.

### 7.3. Miary, które nie wymuszają wyniku

Dla każdego A z osią Z₀ wewnątrz zbioru: L=Z₀−Z_min, R=Z_max−Z₀, η=(R−L)/(R+L). Przekroje bez obydwu granic albo o zerowej szerokości mają `not_applicable`. Jeśli zbiór rozłączny, raportować także przerwy; min/max nie wystarczą. Oś Z₀ nie może być dopasowana do symetrii tego samego testowego obrysu.

Dodatkowo:

- średni ważony |η| i przedziały niepewności; raportować wagi i zakres A;
- overlap Jaccarda D z odbiciem M(D), gdzie odbicie jest z góry zdefiniowane, z obsługą dyskretnej siatki;
- błędy odległości granic, np. Hausdorff i średnia odległość, tylko przy zdefiniowanej metryce i skali osi;
- liczba komponentów i dziur w z góry ustalonym sąsiedztwie siatki; szerokość przekroju, asymetria, liczebność i obszar;
- stabilność obrysu pod rozszerzeniem siatki oraz zmianą progów, wariantów modelu i błędów danych;
- reszty w funkcji A,δ, parzystości, odległości do zamknięcia powłok i deformacji.

Normalizacja u=(N−N_min)/(N_max−N_min) zamienia przekroje w prostokąt z definicji. Używać jej jedynie jako **kontroli negatywnej**: regularny kształt nie jest dowodem. Podobnie PCA, t-SNE i UMAP mogą tworzyć wzory zależne od ustawień; wymagają testów stabilności, a nie ontologicznej interpretacji mapy.

### 7.4. Eksperyment kontrfaktyczny z Coulombem

H(λ)=H_strong+λH_Coulomb+pozostałe określone człony. Przebadać λ od 0 do 1. W modelu idealizowanym z symetrycznymi masami, wyłączonymi wszystkimi członami łamiącymi wymianę p↔n i symetrycznymi warunkami brzegowymi oczekiwana jest symetria energii i odpowiednich kryteriów. To test implementacji i znanej symetrii, nie odkrycie nowej fizyki. W realistycznym modelu przestawienie λ zmienia samą konfigurację, bariery i możliwy rozmiar, nie tylko przesuwa obraz. λ≠1 jest scenariuszem kontrfaktycznym. Nie ekstrapolować do fizycznych jąder bez powrotu do λ=1. Jeżeli wyłączenie odpychania usuwa mechanizm zamknięcia ciężkiej części, liść może pozostać otwarty. Odzyskana symetria nie gwarantuje kształtu liścia.

### 7.5. Granice superciężkie

Kandydaci wokół N=184 (np. Z=114, 118, 119, 120, 126) są popularnym obszarem przewidywań powłokowych, nie ustalonym kompletem związanych jąder. Z=119 to inny pierwiastek niż Z=118; różnica N przy stałym Z to izotop. Nie wpisywać przewidywanego czasu życia ani stabilności bez solvera. Rozróżnić fizyczną granicę nuklidów, granicę trwałości przy zadanym progu i relatywistyczną granicę modelu atomu. Żadna arbitralna granica Z=173, 200 czy 250 nie jest ostateczną liczbą pierwiastków.

## 8. Najważniejszy kierunek integracji — od potencjałów do odpowiedzi

### 8.1. Co oznacza intuicja „materia dąży do potencjału”?

Nie zakładamy, że układ dąży do określonej wartości pola E, B, potencjału elektrycznego φ ani maksymalnego namagnesowania. Układ w równowadze przy zadanych ograniczeniach wybiera rozkład stanów zgodny z odpowiednim potencjałem termodynamicznym; jego właściwości wynikają z widma, organizacji stopni swobody oraz odpowiedzi na zaburzenia. Przewodzenie jest procesem transportowym (odpowiedź na pole lub gradient potencjału elektrochemicznego), nie zwykłą wartością energii stanu podstawowego. Magnetyzm w ciałach stałych zależy od stanów elektronowych, wymiany, struktury i temperatury, a nie od sumy klasycznych dipoli jądrowych.

Żelazo pozostaje żelazem, ponieważ ma Z=26, również po utracie ferromagnetyzmu. Neutralny izolowany atom Fe i faza metalicznego α-Fe to różne obiekty badawcze. Węgiel w graficie i diamencie daje klasyczną kontrolę tej różnicy: ten sam Z, inna struktura, inna dyspersja i transport. Zmiana ciśnienia, temperatury, defektów, domieszkowania i kierunku może zmieniać odpowiedź materiału. Klasy przewodnik/półprzewodnik/izolator są wynikiem pomiarów/obliczeń w określonych warunkach; nie są fundamentalnymi etykietami jądra.

### 8.2. MPF — Matter Potential Field (nazwa robocza interfejsu matematycznego)

MPF jest kandydatem na wspólny opis, nie nowym polem fizycznym. Dla każdej reprezentacji stanu zdefiniować:

1. funkcjonał energii lub potencjał termodynamiczny oraz jego zmienne naturalne;
2. jawne pola/sprzężenia i ich symetrie;
3. pochodne pierwszego rzędu — potencjały chemiczne, polaryzację, magnetyzację, siły;
4. pochodne drugiego rzędu — podatności, sztywności, sprzężenia mieszane;
5. odpowiedź dynamiczną — funkcje korelacji, widma, transport i relaksację;
6. granicę stosowalności i niepewność każdej wielkości.

Przykładowy zapis dla parametrów zewnętrznych λ_i: f_i = ∂F/∂λ_i, C_ij = ∂²F/(∂λ_i∂λ_j). Znaki obserwabli zależą od przyjętej konwencji sprzężenia. Dla gładkiej F pochodne mieszane są równe; przy przejściach fazowych mogą być osobliwe. Jest to test spójności, nie gwarancja uniwersalnej fizyki. Dla układu poza równowagą stosować odpowiednią odpowiedź retarded χ_AB(ω), w której dynamika ma znaczenie. Przy transporcie stosować np. Kubo lub uzasadniony formalizm Boltzmanna; wartość luki nie wyznacza samodzielnie przewodności.

### 8.3. Charakterystyki materiałów

| Obserwabla | Symbol / jednostka przykładowa | Co jest potrzebne |
|---|---|---|
| Przerwa pasmowa | E_g, eV | Widmo i właściwa metoda, rozróżnienie gap optyczny/fundamentalny/Kohn–Sham |
| Przewodność | σ_ij(ω,T), S/m | Nośniki, rozpraszanie, anizotropia, częstotliwość |
| Opór | ρ_el, Ω·m | Geometria pomiaru, temperatura, czystość; tensor odwrotny tylko gdy dobrze zdefiniowany |
| Poziom Fermiego / μ_e | eV | Odniesienie energetyczne, skład i obsadzenie |
| Magnetyzacja | M, A/m | Faza, historia, T, pole, domeny, oddziaływanie wymienne |
| Podatność magnetyczna | χ_m (w określonej konwencji SI) | Reżim pola, demagnetyzacja, kierunek |
| Polaryzacja | P, C/m² | Pole, struktura i warunki brzegowe; w krysztale możliwa wielowartościowość Berry phase |
| Przenikalność | ε_ij(ω), F/m lub ε_r bezwymiarowe | Jasne rozróżnienie, odpowiedź elektronowa/jonowa |
| Kohezja | E_coh, eV/atom | Konwencja znaku i stan odniesienia |
| Masa efektywna | m*/m_e | Dyspersja, kierunek, typ nośnika |
| Stabilność fazy | ΔG, eV/atom | Konkurencyjne fazy, T/P, skład, niepewność |
| Parametr porządku | np. M, gap parowania | Symetria i mechanizm konkretnego przejścia |

### 8.4. Najbardziej obiecujące „spoiwa” — priorytet badań

A. **Wspólna zasada wariacyjna i samouzgodnienie.** Fundament już znany; pytanie o zwięzłą architekturę i testowalne przewidywania, nie o odkrycie minimum energii.

B. **Gradient i macierz odpowiedzi.** Potencjał chemiczny łączy wymianę cząstek, krzywizna odpowiedź lokalną, widmo i korelacje dynamikę. Hipoteza: sensownie znormalizowane deskryptory tych obiektów mogą być użyteczne ponad skalami. Wymaga porównania z prostym baseline, np. samą energią, masą, gapem lub standardowymi deskryptorami.

C. **Izospin, gęstość i siły wielociałowe.** Najbliższa bezpośrednia droga do wyjaśniania obrysu jądrowego. Nie zastępować przez elektronikę, której typowe energie są znacznie mniejsze. Przy przejściu od jądra do atomu energia elektronowa może jednak mieć znaczenie dla dokładnych mas, struktury nadsubtelnej i określonych rozpadów.

D. **Kwantowa geometria stanów.** Dla różniczkowalnej rodziny znormalizowanych stanów własnych |ψ(λ)⟩:

$$Q_{ij}=\langle \partial_i\psi|(1-|\psi\rangle\langle\psi|)|\partial_j\psi\rangle.$$

Część rzeczywista definiuje metrykę kwantową, a urojona jest związana z krzywizną Berry'ego (znak i czynnik zależą od konwencji). Fidelity susceptibility może sygnalizować przejście. Badania prowadzić na jawnie zdefiniowanej rodzinie H(λ) w zgodnej przestrzeni stanów; nie liczyć bezpośrednio nakładania funkcji falowych jąder o różnych liczbach nukleonów i ogłaszać „odległość materii”. Rozważyć Fock space, obserwable zredukowane, rodziny o stałych liczbach cząstek albo metrykę klasycznych cech; każda interpretacja ma ograniczenia.

E. **Uniwersalność i grupa renormalizacji.** Podobieństwa pomiędzy pairingiem jądrowym i nadprzewodnictwem, porządkiem magnetycznym i innymi przejściami mogą wynikać z symetrii i skalowania, nie identyczności oddziaływań. Ustalić parametr porządku, wymiar, symetrię, zakres oddziaływań, stan równowagi i klasy uniwersalności. Przejście fazowe w nieskończonym układzie i crossover skończonego jądra nie są tym samym.

F. **Informacja i topologia.** Analiza entropii splątania, funkcji korelacji, topologicznych niezmienników widma oraz jakości kompresji opisu. Nie przypisywać samej informacji statusu siły; wykazać dodatkową wartość predykcyjną.

### 8.5. Proponowany most do zbadania w pierwszym cyklu

Odtworzyć na niezależnych modelach zależność różnicy μ_n−μ_p od asymetrii i energii symetrii, a potem zbadać, czy wektor odpowiedzi (potencjały, podatności, marginesy stabilności) daje naturalniejszą reprezentację niż liczniki cząstek. W elektronice zastosować analogiczny formalizm odpowiedzi, ale **nie przenosić liczbowo parametrów jądrowych do materiałów**. Najpierw porównać, czy formalne podobieństwo przynosi predykcję wewnątrz każdej skali; dopiero potem testować transfer abstrakcyjnych deskryptorów.

## 9. Backlog badawczy — 16 niezależnych wątków

Każdy wątek odpowiada za własne źródła, definicje, kontrolę negatywną, kod/test i raport. Priorytety P0 (najpierw), P1 (po podstawowym audycie), P2 (po modelu bazowym), P3 (eksploracyjny). Jeżeli literatura zawiera odpowiedź, oznacz `ESTABLISHED` lub `KNOWN_CONNECTION`, odnotuj rezultat i przejdź do faktycznej luki. Nie powtarzaj znanej pracy jako oryginalnego odkrycia.

### R01 — Naturalna geometria krajobrazu jądrowego | P0

**Pytanie:** jakie obrysy wynikają z kryteriów fizycznych i czy istnieje domknięcie niezależne od siatki?  
**Przeszukaj:** chart of nuclides, nuclear landscape, drip lines, bound nuclei, nuclear topology, fission limits, ensemble nuclear mass models.  
**Dane:** AME/NUBASE, FRDM, HFB/Skyrme, inne uzasadnione modele i ich zakresy.  
**Metoda:** maski D_sep dla różnych modeli; osobne progi związania i lifetime; porównania przy Z_max i N_max zwiększanych niezależnie; metryki z §7; test lekkich i ciężkich jąder oddzielnie.  
**Kontrola:** surowa prostokątna siatka, normalizacja u wymuszająca prostokąt, syntetyczny symetryczny kształt i asymetryczny z dziurą.  
**Wynik:** mapy punktowe, przekroje, granice z niepewnością, maski braków, reprodukowalne pliki.  
**Fals.:** domknięcie znika przy rozszerzeniu siatki lub zależy od nieuzasadnionego filtra; brak podstaw do ogólnego kształtu.

### R02 — Izospin i łamanie symetrii | P0

**Pytanie:** która część asymetrii wynika z Coulomba, mas i znanych efektów CSB/CIB?  
**Przeszukaj:** isospin symmetry, mirror nuclei, IMME, Coulomb displacement energy, Okamoto–Nolen–Schiffer anomaly, charge-symmetry breaking.  
**Dane:** masy jąder lustrzanych, analogiczne stany izobaryczne, promienie ładunkowe, rozkłady błędów.  
**Metoda:** porównania p↔n z wyłączeniem wybranych członów; warianty λ; model o kontrolowanych parametrach; test reszt na niewykorzystanych parach. Nie mieszać stanów o innych J^π, izospinie i wzbudzeniu.  
**Kontrola:** model dokładnie symetryczny; model z samą korektą Coulomba.  
**Wynik:** budżet łamania symetrii, reszty i ich niepewność; wskazanie mechanizmów już znanych.  
**Fals.:** reszty znikają w poprawnym standardowym modelu lub pozostają niespójne między zbiorami.

### R03 — Wspólna przestrzeń potencjałów MPF | P1

**Pytanie:** czy reprezentacja za pomocą energii, pochodnych i odpowiedzi jest spójna i użyteczna?  
**Przeszukaj:** energy density functional, effective potential, chemical potential, electrochemical potential, gauge invariance, density response, Kubo formula, thermodynamic Maxwell relations.  
**Dane:** masy/separacje, gęstości, widma atomowe, dane odpowiedzi materiałów.  
**Metoda:** zdefiniować bazę energii i jej zmienne; zastosować różnice skończone; przeprowadzić testy konwencji, jednostek i cechowania; zbudować mapę μ± z informacją o degeneracjach.  
**Kontrola:** sam A,δ i B/A; test przesunięcia arbitralnego zera energii przy zgodnej konwencji.  
**Wynik:** API opisu potencjałów, maski ważności i metryki dodatkowej wartości predykcyjnej.  
**Fals.:** formalizm jedynie powiela znane zmienne lub nie jest odporny na zmianę konwencji; brak poprawy predykcji.

### R04 — Energia, bariery i czas życia | P1

**Pytanie:** czy wspólne deskryptory energii i barier przewidują trwałość lepiej niż samo B/A?  
**Przeszukaj:** separation energy, nuclear metastability, resonance width, collective fission dynamics, isomer half-life, quantum tunneling, transition-state theory.  
**Dane:** NUBASE/ENSDF; Q, J^π, stany izomeryczne, istniejące modele barier i rozpadów.  
**Metoda:** osobne zadania klasyfikacji kanału i regresji log10(t_1/2); traktowanie cenzurowania i nieznanych wartości; porównanie cech energetycznych z informacją o barierach, regułach selekcji i dynamice.  
**Kontrola:** B/A, znane modele referencyjne i test na stabilnych/izomerycznych stanach.  
**Wynik:** zakres ważności i mapa D_life dla różnych progów.  
**Fals.:** krzywizna bez barier nie przewiduje czasu życia lub dodanie cech nie poprawia holdout.

### R05 — Elektromagnetyczna organizacja, spin, momenty | P1

**Pytanie:** jakie efekty są istotne w jądrze, atomie i ciele stałym, a które są za słabe?  
**Przeszukaj:** nuclear magnetic moments, electromagnetic form factors, spin density, spin-orbit, exchange interactions, nuclear response to magnetic fields, magnetar fields.  
**Dane:** momenty p/n i jąder, widma, odpowiedzi magnetyczne; warunki pola.  
**Metoda:** audyt skal energii, H_Z; separacja efektów orbitalnych, spinowych, Landau quantization, polaryzacji i wymiany; dla dużych pól przejście do adekwatnej teorii, bez ekstrapolacji dipolowej.  
**Kontrola:** B_ext=0, słabe pole, układ o zerowym momencie netto i odrębny test ferromagnetyka.  
**Wynik:** mapa reżimów, wpływ na obserwable, ocena czy zmiana obrysu jądrowego jest mierzalna.  
**Fals.:** efekt przy typowych warunkach poniżej niepewności modelu — nie jest wyjaśnieniem globalnego obrysu.

### R06 — Oddziaływania wielociałowe i emergencja | P1

**Pytanie:** jak efektywne korelacje, 3N i dalsze człony zmieniają granice i widma?  
**Przeszukaj:** chiral EFT, three-nucleon interactions, ab initio nuclear structure, coupled cluster, IMSRG, valence-space shell model, uncertainty quantification.  
**Dane:** łańcuchy O, Ca, lekkie jądra; publikowane wyniki wariantów NN vs NN+3N.  
**Metoda:** najpierw reprodukcja literatury na przypadkach kontrolnych; porównanie przy tej samej metodzie, regulatorze i rzędzie EFT; uwzględnienie błędu ucięcia. Tlen-24 vs tlen-28 jest dobrym historycznym testem granicy, nie dowodem uniwersalnego efektu 3N w każdym jądrze.  
**Kontrola:** model dwuciałowy i obliczenia bez dowolnego dostrajania na testowych izotopach.  
**Wynik:** przypisanie efektu do konkretnego członu, zależność od masy i asymetrii.  
**Fals.:** zmiana nie jest identyfikowalna niezależnie od innych parametrów lub znika po poprawnym dopasowaniu/ocenie błędu.

### R07 — Most jądro–elektrony | P1

**Pytanie:** kiedy przybliżenie rozdzielenia skal zawodzi i czy można uchwycić mierzalną korelację?  
**Przeszukaj:** hyperfine structure, isotope shift, nuclear charge radius, field shift, mass shift, relativistic atomic structure, electron capture environment, highly charged ions, King plot.  
**Dane:** NIST ASD, jądrowe promienie, momenty, częstotliwości izotopowe, dane rozpadów zależnych od elektronów.  
**Metoda:** oszacowanie skali i test na łańcuchu izotopowym; rozdzielić field shift, mass shift, korelacje elektronowe i możliwe efekty jądrowe. Dla ciężkich atomów użyć relatywistycznej metody.  
**Kontrola:** izotopy tego samego pierwiastka w identycznej fazie i stanie ładunku; brak wpływu elektronów na silne oddziaływanie jako model wiodący.  
**Wynik:** granice separacji skal, mierzalne wielkości sprzężenia i niepewność.  
**Fals.:** obserwowana korelacja wynika z Z, masy lub warunków pomiaru; reszty zgodne z błędem.

### R08 — Elektronowa emergencja właściwości materiałów | P1

**Pytanie:** czy agent może wyznaczyć strukturę i odpowiedź materiału bez wprowadzenia etykiety przewodnik/izolator?  
**Przeszukaj:** electronic structure, band theory, DFT, GW, Mott insulator, Hubbard model, transport, ferromagnetism, exchange, phonons.  
**Dane:** struktury eksperymentalne i obliczeniowe osobno, pasma, gap, DOS, przewodność w określonej T, momenty i magnetyzacja.  
**Metoda:** zaczynać od zadanej geometrii (test właściwości); dopiero potem generować/relaksować fazy (test struktury). Wymagać zbieżności k-grid, cutoff, smearing, spin i pseudopotencjału. Dla korelacji elektronowych rozważyć DFT+U, hybrydy, GW lub DMFT, zależnie od pytania. Nie uczyć na tej samej etykiecie, którą test ma przewidzieć.  
**Kontrola:** grafit/diament (ten sam Z, różna faza); α-Fe poniżej i powyżej T_C; Cu, Si, Ge; materiał trudny, np. NiO.  
**Wynik:** benchmark struktury, magnetyzmu i transportu z osobnymi błędami.  
**Fals.:** jedna cecha atomowa nie rozróżnia odmian alotropowych albo model błędnie przewiduje gap w systemie skorelowanym.

### R09 — Gęstość, ciśnienie i materia ekstremalna | P2

**Pytanie:** jak zmienia się dziedzina dopuszczalnych stanów wraz z warunkami środowiska?  
**Przeszukaj:** nuclear symmetry energy, neutron matter EOS, neutron skin, dipole polarizability, neutron star crust, nuclear pasta, finite-temperature matter, strong magnetic fields, phase transitions.  
**Dane:** ograniczenia EOS, promienie i polaryzowalności jąder, neutron-rich systems; obserwacje astrofizyczne z ich posteriorami.  
**Metoda:** zespół EOS; propagacja niepewności S₂,L,K_sym; neutralność elektryczna, równowaga beta (np. μ_n=μ_p+μ_e w zimnej materii bez uwięzionych neutrin), reżimy neutrino-trapped oddzielnie; nie używać pojedynczego jądra jako modelu całej gwiazdy.  
**Kontrola:** niska gęstość, normalne izolowane jądra, EOS spełniające stabilność/warunki przyczynowości w danej domenie.  
**Wynik:** diagramy faz i ograniczenia, informacja o tym gdzie etykieta Z,N traci sens.  
**Fals.:** „kolejne liście” nie są właściwym opisem faz jednorodnej materii; zastąpić je oddzielną przestrzenią fazową.

### R10 — Nieznane konfiguracje i superciężkie jądra | P2

**Pytanie:** które przewidywania pozostają fizycznie sensowne pomimo niepewności?  
**Przeszukaj:** island of stability, superheavy nuclei, shell closures, nuclear shape coexistence, particle-bound exotic nuclei, resonances, isomers, theoretical mass tables.  
**Dane:** ensemble niezależnych tabel teoretycznych, obserwacje, Q i możliwe czasy życia.  
**Metoda:** klasyfikacja związania, niepewność, wrażliwość na wybór modelu, powłoki i bariery. Kandydatów identyfikować przez Z,N,A i stan, nie marketingową nazwę. Weryfikacja statusu odkrycia względem IUPAC i literatury z datą.  
**Kontrola:** ekstrapolacja historyczna: trenować na starszej edycji i testować nowo zmierzone rekordy po odpowiedniej deduplikacji.  
**Wynik:** ranking kandydatów wg jawnych kryteriów i niepewności; nie ogłaszać odkrycia, nie projektować procedur wytwarzania materiałów niebezpiecznych.  
**Fals.:** kandydat nie przetrwa realistycznego porównania modeli lub nie ma określonego statusu fizycznego.

### R11 — Uniwersalność między skalami | P3

**Pytanie:** które struktury matematyczne można transferować bez udawania identycznych mechanizmów?  
**Przeszukaj:** symmetry breaking, spontaneous order, nuclear pairing, BCS/HFB, renormalization group, effective theories, universality class, scaling, finite-size scaling.  
**Metoda:** porównanie par modeli (nuclear pairing vs BCS; spin ordering vs inne porządki); wskazać grupę symetrii, parametr porządku, skale i zachowania korelacji; test collapse na niezależnych danych i wobec permutacji.  
**Wynik:** tabela formalnych równoważności, ograniczonych analogii i błędnych analogii.  
**Fals.:** wspólny kształt znika przy poprawnej skali lub odpowiada różnym klasom zjawisk.

### R12 — Poszukiwanie brakującego spoiwa | P3

**Pytanie:** czy potrzebujemy nowego układu współrzędnych, relacji, członu efektywnego czy mechanizmu?  
**Przeszukaj:** quantum state geometry, information geometry, fidelity susceptibility, variational principle, entanglement, response theory, multi-scale modeling, statistical inference, missing operators.  
**Metoda:** zbudować drzewo wyjaśnień: dane → konwencja → błąd numeryczny → znany pominięty człon → niewłaściwy model → nowa relacja → nowy mechanizm. Dla każdej reszty obliczyć prawdopodobne skale i alternatywy. Każdy nowy termin musi mieć symetrie, jednostkę, limit znanej fizyki, parametry niezależnie ograniczalne i przewidywanie odróżniające.  
**Kontrola:** model zerowy, losowe deskryptory, penalizacja złożoności, osobny holdout.  
**Wynik:** rejestr kandydatów do integracji wraz z kontrargumentami i testem.  
**Fals.:** poprawa tylko in-sample, brak identyfikowalności lub sprzeczność z innymi danymi.

### R13 — Geometria informacji kwantowej i metryki | P2/P3

**Pytanie:** czy geometryczna odpowiedź stanów ujawnia przejścia i granice, których nie widać w energii?  
**Przeszukaj:** quantum geometric tensor, Fubini–Study metric, Berry curvature, quantum Fisher information, fidelity susceptibility, finite system quantum criticality.  
**Metoda:** dokładna diagonalizacja małych modeli o stałej przestrzeni Hilberta, np. dwupoziomowego avoided crossing i krótkiego łańcucha spinowego; policzyć widmo, Hessian i QGT, sprawdzić niezmienniczość fazy. Dopiero potem szukać adekwatnego modelu jądrowego i elektronowego.  
**Kontrola:** sztuczny model z analitycznie znaną metryką, siatka λ i stabilność różnic numerycznych.  
**Wynik:** benchmark metryki, jasna definicja zakresu, porównanie do zwykłego gapu/podatności.  
**Fals.:** nie ma poprawy ponad standardowe obserwable albo nie da się zdefiniować porównywalnej rodziny stanów.

### R14 — Pochodzenie, niepewność i reprodukcja | P0

**Pytanie:** czy każda liczba i mapa jest odtwarzalna i poprawnie oznaczona?  
**Metoda:** import i checksum źródeł; jednostki, daty, mapowanie ID, maski braku, porównanie AME do pliku RDKit; parsery z testami; kontrola źródeł wspólnych; pełne wersje modeli. Wytworzyć dataset card i raport pokrycia.  
**Kontrola:** sztucznie zduplikowany nuklid, brak masy, niepewność, oznaczenie ekstrapolacji, błędna jednostka i konflikt rekordów.  
**Wynik:** kanoniczny rejestr danych, raport różnic i stabilność pipeline.  
**Fals.:** niezaliczony import blokuje wszystkie twierdzenia predykcyjne z tych danych.

### R15 — Osiągalność, chemia i ewolucja | P2

**Pytanie:** czym różni się konfiguracja energetycznie dopuszczalna od tej osiągalnej w realnym środowisku?  
**Przeszukaj:** reaction network, detailed balance, kinetic Monte Carlo, chemical potential, metastable phases, thermodynamic convex hull, nucleosynthesis network, non-equilibrium thermodynamics.  
**Metoda:** graf stanów i hiperkrawędzi reakcji, bilanse, osobny model szybkości i środowiska, analityczne testy małych sieci i równowagi szczegółowej gdy obowiązuje. Nie symulować od nieznanych przekrojów czynnych przez losowe wartości udające fizykę.  
**Kontrola:** zanik C-14 z NCE-SIM, odwracalna reakcja zabawkowa, znana faza metastabilna.  
**Wynik:** mapy D_reach oraz różnice względem D_sep i D_phase.  
**Fals.:** przewidywana dostępność jest artefaktem arbitralnych szybkości lub nie zachowuje bilansu.

### R16 — Graf niepołączonych kropek i przegląd nowości | P0, ciągły

**Pytanie:** gdzie rzeczywiście istnieje luka, a gdzie brak tylko wspólnego języka?  
**Metoda:** indeks prac, daty, DOI, modele, obserwable i krawędzie typu `derives`, `measures`, `constrains`, `contradicts`, `analogy`, `hypothesized_link`. Szukać badań przekrojowo po nazwach zjawisk i równaniach, również wyników przeczących. Przykład: poszukać połączenia nuclear symmetry energy + chemical potentials + geometry + quantum response, a nie tylko nazwy NICEIL.  
**Kontrola:** niezależny agent literaturowy ma zakwestionować twierdzenia o nowości.  
**Wynik:** mapa znanych połączeń, prawdziwych luk, zależności pośrednich i niewiadomych, z datą ostatniego wyszukania.  
**Fals.:** odkrycie wcześniejszej pracy wymaga zmiany etykiety z nowej hipotezy na znane powiązanie; projekt może nadal badać integrację lub ograniczenie istniejącej metody.

## 10. Szczegółowy plan eksperymentów i bramki

Wszystkie eksperymenty numeryczne są projektami, chyba że wyraźnie oznaczone jako wykonane. `NICEIL_BASELINE.md` zawiera jedynie mały eksperyment E00 oraz audyt źródła, nie wyniki pozostałych E. Parametry i kryteria poniżej są proponowane, a nie dane eksperymentalne. Agent może zmienić je przed rozpoczęciem właściwego testu po zapisaniu uzasadnienia i wersji prerejestracji.

| ID | Eksperyment | Wejście / kontrola | Metryka i bramka |
|---|---|---|---|
| E00 | Reprodukcja SEMF | jawne współczynniki, siatka, maski | identyczne liczebności i metryki po ponownym wykonaniu; zakres tylko demonstracyjny |
| E01 | Audyt źródłowej bazy | 3109 rekordów, AME wersjonowane | poprawne ID, maski braków i status measured/estimated; testy parsera |
| E02 | Kalibracja i benchmark mas | train starsze lub bloki izotopowe; validation i test niezależne | RMSE/MAE B lub mass excess w MeV, bias, rozkład reszt; osobny benchmark S_n/S_p |
| E03 | Obrys i rozszerzenie siatki | SEMF, ≥2 porównywalne modele mas | granice i Jaccard, liczba komponentów, ucięte przekroje; nie postulować domknięcia jeśli niezgodne |
| E04 | Kontrfaktyczny Coulomb | λ=0,0.25,0.5,0.75,1, kontrola symetrii | η, Jaccard odbicia, błąd symetrii energii; physical λ=1 oddzielnie |
| E05 | Transformacja współrzędnych | (Z,N), (A,T_z), (A,Z−Z₀), (μ+,μ−) | η i stabilność przekrojów; mapy kolizji; kontrola wymuszonej normalizacji |
| E06 | Siły wielociałowe | istniejące wyniki O, Ca, NN vs NN+3N | S_n/S_2n, obrys i błąd na testach; zgodność warunków obliczeń |
| E07 | Powłoki, deformacje, pairing | porównywalne EDF/FRDM i dane | shell gaps, różnice parzystości, obrys bez/s poprawką; niezależne stany |
| E08 | Asymetria i CSB | pary lustrzane, IMME | reszty displacement energies i rozkład; test na nieużytych parach |
| E09 | Gęstość i potencjały | rodziny EOS, S₂,L, μ | zgodność pochodnych, błędy względem EOS i ograniczeń pomiarowych |
| E10 | Bariery i lifetime | NUBASE i istniejące modele | log-error, kalibracja przedziałów, cenzurowanie; porównanie do B/A |
| E11 | Most jądro–atom | promienie, momenty, izotopy | isotope shifts / hyperfine w jednostkach eksperymentu, baseline bez korekty |
| E12 | Struktura i gap | C grafit/diament, Si, Ge, Cu, Fe; struktury jawne | gap/metal vs insulator, geometria, zbieżność solvera; NiO jako trudna kontrola |
| E13 | Magnetyzm i transport | Fe, Cu, ferryt, temperatura i faza | moment/porządek i σ lub proxy oznaczone osobno; test zmiany fazy |
| E14 | Tensor odpowiedzi i QGT | małe modele dokładnie rozwiązywalne | test analityczny, niezmienniczość fazy, porównanie do gapu; propagacja błędu |
| E15 | Warstwy ekstremalne | rodziny EOS i warunki T/P/ρ/B_ext | poprawny reżim, stabilność, zgodność ograniczeń; bez wymuszenia liścia |
| E16 | Predykcja historyczna | stara edycja danych → nowa, brak wycieku | błąd masy, separacji, coverage i ranking; status nowego pomiaru potwierdzony |
| E17 | Test nowej relacji | prerejestrowany model i ablacja | poprawa na holdout względem modeli o podobnej złożoności + fizyczna interpretacja |
| E18 | Audyt końcowy | niezależny agent / środowisko | odtworzenie krytycznych wyników, sprzeczności jawnie zapisane, brak nieoznaczonych twierdzeń |

### 10.1. Kryteria ilościowe (przyjąć przed testem, nie po obejrzeniu wyników)

- W testach implementacji deterministycznych: zgodność integer counts, zgodność wartości float w jawnej tolerancji (np. rtol=1e−9 dla modelu prostego z tą samą implementacją i double precision), jawny próg okolic zera.
- Dla mas: MAE/RMSE, błąd średni, 90/95 percentyl bezwzględnych reszt; osobne grupy Z,N, even–even i odd-A; porównanie do referencji fizycznej.
- Dla drip lines: nie tylko liczba kandydatów, ale odległość od granicy i klasyfikacja znanych przypadków; brak etykiety ≠ negatywna etykieta. Wyniki porównywać przy zgodnych kryteriach i zakresach.
- Dla symetrii: raportować różnicę η / Jaccard wraz z bootstrapem na blokach A lub odpowiednią propagacją niepewności; nie używać samego p-value. Miara symetrii jest dodatkowa, nie funkcja celu zastępująca dane.
- Dla nowych deskryptorów: zaproponowane minimalne praktyczne ulepszenie np. ≥5% MAE względem ustalonego baseline, z przedziałem ufności poprawy nieobejmującym zera, o ile wielkość i struktura zbioru to uzasadniają. To próg inżynierski do prerejestracji, nie prawo fizyczne.
- Dla predykcji prawdopodobieństwa: Brier score, reliability plot, coverage; udział modeli przewidujących związanie nie jest automatycznie skalibrowanym prawdopodobieństwem rzeczywistego istnienia.
- Dla metryk między skalami: użyć bezwymiarowych cech lub fizycznie uzasadnionych jednostek; nie mieszać MeV jądrowych z eV elektronowymi bez konwersji i interpretacji. Test porównujący różne układy musi określić, co dokładnie jest transferowane.

## 11. Dane i bibliografia — reguły wejścia

Pełny katalog oraz zweryfikowane odnośniki są w `NICEIL_DATA_CATALOG.md`. Przed wykonaniem benchmarku pozyskać autorytatywne dane, sprawdzić datę najnowszej dostępnej edycji, zachować także historyczną wersję potrzebną do testu temporalnego. AME i NUBASE zawierają oceny i ekstrapolacje; nie wszystkie rekordy są pomiarami. Nie wpisywać niepewności = 0 przy braku informacji. Różne bazy mogą korzystać z tych samych eksperymentów lub modeli. Materiały obliczone przez Materials Project czy JARVIS nie są automatycznie danymi eksperymentalnymi. Użyć pomiarów i obliczeń jako różnych klas dowodu.

Minimalna hierarchia pochodzenia: 1) praca eksperymentalna / oficjalna ocena danych; 2) publikowana tabela teoretyczna wraz z modelem; 3) reprodukcja i testy własne; 4) zasoby wtórne; 5) intuicja, analogia, niezweryfikowane twierdzenie. Źródła mogą być sprzeczne — zapisać konflikt, a nie uśredniać bez modelu.

## 12. Metodologia i rygor naukowy

### 12.1. Procedura pojedynczej hipotezy

1. Zapisać Hxx, znaczenie, null i alternative, zakres oraz observable. Zdefiniować wynik, który zaprzeczy H.
2. Zbadać literaturę z kilku dziedzin; zanotować datę, zapytania, źródła, co jest już znane i jakie są luki. Rozdzielić brak badań od braku dostępu do badań.
3. Zidentyfikować odpowiednie modele referencyjne i wykonać podstawowy test jakości danych.
4. Prerejestrować podział danych i metryki, warianty obliczeń, zakres parametrów, kryteria wykluczenia i budżet.
5. Wykonać model zerowy. Zapisać parametry, komendy, seed, wersje, środowisko, jednostki, wejściowy hash i wyjściowy hash.
6. Wykonać kontrolowany eksperyment i ablacje. Zmieniać tylko zdefiniowany człon, nie mieszać zmian kodu, zbioru i hipotezy.
7. Sprawdzić wynik na testowym zbiorze dopiero po zamrożeniu metody. Zgłosić również porażkę.
8. Zbadać niepewność pomiarową, numeryczną i modelową oddzielnie. Wykonać sensitivity analysis.
9. Uzyskać niezależną replikację lub review. Ustalić status i aktualizować graf dowodowy.
10. Zaproponować następny eksperyment tylko wtedy, gdy jest logiczną konsekwencją wyniku.

### 12.2. Leakage i poprawność statystyczna

Losowy podział sąsiednich izotopów może przeceniać zdolność ekstrapolacji; stosować testy po blokach Z, łańcuchach izotopowych, granicy N/Z oraz podziały czasowe. Parametry wyuczone na AME2020 nie są niezależne od tej samej edycji. Różne teoretyczne tabele mogą mieć wspólne dane dopasowania, dlatego porównanie ensemble nie daje automatycznie niezależnych replikacji. W materiałach grupować przez skład/prototyp/fazę, unikać duplikatów CIF i wariantów tej samej struktury. Wszelką normalizację, feature selection i tuning wykonywać na train/validation. Nie optymalizować na końcowym teście. Stosować korektę wielokrotnych porównań lub jawnie odróżnić analizę eksploracyjną od potwierdzającej. Raportować effect size i praktyczne znaczenie, a nie tylko statystykę.

### 12.3. Statusy dowodów

| Status | Definicja |
|---|---|
| ESTABLISHED | potwierdzona wiedza, z zakresem ważności i źródłem |
| THEORETICAL | opublikowane przewidywanie/model, nie automatycznie potwierdzone |
| OPEN_PROBLEM | luka udokumentowana przeglądem lub literaturą |
| KNOWN_CONNECTION | udokumentowana zależność między zjawiskami |
| CANDIDATE_CONNECTION | potencjalna, niewystarczająco zweryfikowana relacja |
| ANALOGY | podobieństwo formalne lub jakościowe bez dowodu wspólnej przyczyny |
| HYPOTHESIS | hipoteza z proponowanym testem |
| UNREPRODUCED | brak kodu/danych pozwalających odtworzyć wynik |
| TESTED | test wykonany, wynik nie musi być pozytywny |
| REJECTED | odrzucona w podanym zakresie i przy danych założeniach |
| VALIDATED | niezależnie potwierdzona w jasno określonej domenie |
| BLOCKED | brak niezbędnych danych, narzędzi lub zasobów |

Status `VALIDATED` dotyczy określonego modelu, obserwabli i reżimu, nie całej nowej teorii. Statusy można zmieniać wyłącznie w rejestrze decyzji z dowodami. Nie utożsamiać benchmarku wewnętrznego z niezależnym potwierdzeniem.

## 13. Architektura NICEIL

| Moduł | Cel | Wyjście |
|---|---|---|
| CORE | zasady fizyczne, konwencje, rejestr modeli | model contracts i testy |
| LEAF | geometria, granice, symetria, transformacje | maski Z,N, metryki, wykresy |
| FIELD / MPF | potencjały, gradienty, tensor odpowiedzi | typed observables |
| NEXUS / BRIDGE | łączenie skal i graf dowodów | krawędzie, źródła, luki |
| GENESIS | przejście od prostych do złożonych stanów | hierarchia i modele efektywne |
| SIM | backend obliczeń, API, solver adapters | wyniki wersjonowane |
| LAB | eksperymenty, ablacja i falsyfikacja | run manifests, testy |
| ATLAS | eksploracja stanów znanych i przewidywanych | mapy z uncertainty/provenance |
| FRONTIER | poszukiwanie nowych hipotez | ranking pytań, nie ranking pewności bez danych |

### 13.1. Sugerowana struktura repozytorium (do wdrożenia, nie istnieje jeszcze w pełni)

```text
niceil/
  AGENTS.md
  research/             # brief, hipotezy, logi, przeglądy
    hypotheses/
    literature/
    graph/
    experiments/
  data/
    raw/                # immutable snapshots + hashes
    normalized/
    splits/
    metadata/
  core/                 # units, states, conventions, model interfaces
  models/
    nuclear/            # SEMF, table adapters, EDF results
    atomic/             # spectra/relativistic adapters
    materials/          # DFT/transport adapters
    thermo/             # EOS, phase rules
  geometry/             # masks, coordinates, metrics
  response/             # MPF, potentials, finite differences
  simulation/           # state transitions, solver orchestration
  validation/           # benchmark and holdout definitions
  runs/                 # manifests, result artifacts
  ui/                   # NCE-SIM source, then versioned NICEIL-SIM
  tests/
  docs/
```

Preferować Python + NumPy/SciPy do początkowej walidacji i skanów, format kolumnowy/JSON/SQLite według wielkości, testy pytest i wersjonowane środowisko. Można implementować backend w C# lub innym języku po ustabilizowaniu kontraktów; wybór technologii jest wtórny do poprawności fizycznej. Nie pisać od zera dużego solvera QCD, EDF lub DFT, jeśli istnieją wiarygodne publikowane wyniki lub narzędzia. DFT/QCD wymagają specjalistycznego sprzętu i wiedzy, a nie tylko długiego promptu. Najpierw import opublikowanych tabel i małe reprodukowalne modele, potem integracja zaawansowanych solverów.

### 13.2. Kontrakt modelu (propozycja)

```text
ModelSpec(id, version, theory, assumptions, valid_domain, input_units,
          output_units, source_ids, parameters, uncertainty_method)
StateKey(level, Z?, N?, isomer?, charge?, electronic_state?, structure_id?,
         phase?, environment_id?)
Observation(state_id, quantity, value?, unit, uncertainty?, status,
            source_id, model_id?, conditions, reference_convention)
Prediction(observation, run_id, applicability, candidate_status)
Transition(initial_states, final_states, channel, Q?, rate?, rate_unit?,
           conditions, conservation_check, source_or_model)
```

`?` oznacza pole opcjonalne, nie zero. `level` rozróżnia nucleus, atom, molecule, material, bulk_matter. Zakazać automatycznego kopiowania wartości z nucleus do material. Obserwabla `mass_excess` ma inną konwencję niż `binding_energy`; `B` może oznaczać pole lub energię tylko w różnych jawnych nazwach, np. `external_B_T`, `binding_MeV`. Każdy adapter zwraca `unsupported` poza domeną modelu. Wartości przewidywane nie nadpisują pomiarów. Jeśli dostępne są różne pomiary, zachować osobne rekordy, a ich ocenę jako osobny rekord.

### 13.3. UI i symulator — wymagania

- Mapa Z–N z nakładkami: dane ocenione, pomiary, ekstrapolacje, teoria, brak danych, zakaz przez konkretne kryterium, ucięcie domeny.
- Wybór dowolnego kandydata z siatki niezależnie od obecności w bazie; panel wskazuje brak danych i wynik konkretnego modelu, nigdy fikcyjną masę jako pomiar.
- Tryb kontrfaktyczny λ i jawna etykieta „niefizyczne parametry”.
- Przełączniki kryteriów D_sep / D_life / D_reach i modelu; przy każdym pokazany zakres i niepewność.
- Projekcje (N,Z), (A,δ), (A,Z−Z₀), (μ+,μ−); możliwość oglądania danych źródłowych bez normalizacji.
- Porównanie obrysów, różnice model–model i model–obserwacja; żadnego interpolowania przerw bez maski.
- Widok struktur elektronowych i faz materiałów osobno, połączony przez state ID / dane izotopowe.
- Panel dowodowy: źródło, model, jednostka, konwencja, rozpad/warunki, uncertainty.
- Eksport wyników, parametrów i manifestu. Wykresy generowane z danych, nie ręczne figury imitujące solver.
- Testy UI dla brakujących rekordów, granicy skanu, NaN, ekstremalnych wejść; możliwość odtworzenia widoku z manifestu.

## 14. Harmonogram — stały plan 12 etapów i raportowanie procentów

Wagi poniżej są nową, proponowaną strukturą **NICEIL**, nie harmonogramem innego projektu. Suma 100%. Procent implementacji i niezależnej walidacji liczyć osobno, na podstawie spełnionych bramek. Etap częściowy opisywać tekstem; nie dodawać arbitralnie procentów. Agent może zaproponować zmianę planu wyłącznie w rejestrze decyzji, z zachowaniem historii wersji i porównywalnego starego wskaźnika.

| Etap | Waga | Działające wyjście — bramka implementacji | Niezależna bramka walidacji |
|---|---:|---|---|
| P0. Specyfikacja i audyt | 5% | manifest, rejestr H/R/E, parser pliku, źródła | niezależny audyt źródła i protokołu, testy integralności |
| P1. Dane referencyjne | 10% | import wersjonowanych AME/NUBASE i metadanych | porównanie losowych i granicznych rekordów do oficjalnych danych, poprawne flagi |
| P2. Model zerowy | 10% | działający solver SEMF, jednostki i maski | odtworzenie przez drugie środowisko, benchmark z holdout i raport błędów |
| P3. Geometria LEAF | 10% | skany, metryki, transformacje, rozłączne obszary | testy syntetyczne, stabilność siatki, porównanie z niezależnymi modelami |
| P4. Symetria i powłoki | 10% | E04/E06/E07/E08, ablacja, raport | wyniki dla nieużytych izotopów i reprodukcja znanych efektów |
| P5. Potencjały / MPF | 10% | konwencje μ, pochodne, mapy i jednostki | testy spójności, modele porównawcze i predykcja holdout |
| P6. Dynamika i trwałość | 10% | E10, graf reakcji, jawne progi i rate data | niezależne porównania czasów życia, bilans i ocena cenzurowania |
| P7. Most do atomu | 8% | E11, model wpływów jądrowych na atom | dane spektroskopowe nieużyte do dopasowania |
| P8. Materia skondensowana | 10% | E12/E13, benchmark struktur i odpowiedzi | test faz, znanych materiałów i przypadku trudnego |
| P9. Środowiska ekstremalne | 5% | EOS i diagramy z maskami reżimów | zgodność z niezależnymi ograniczeniami i warunkami stosowalności |
| P10. Integracja / Frontier | 7% | graf dowodowy, E14/E16/E17, katalog hipotez | próba obalenia, porównanie baseline, niezależna weryfikacja twierdzeń |
| P11. Atlas i publikowalna reprodukcja | 5% | UI, eksport, pełne archiwum, raport końcowy | E18, niezależna replikacja kluczowych wyników i review |

Formuły: implementation_progress = Σ wag etapów, których bramkę implementacji spełniono. validation_progress = Σ wag etapów, których bramkę walidacji spełniono. Zakończenie 100% oznacza wykonanie zaplanowanego zakresu, **nie potwierdzenie wszystkich hipotez ani rozwiązanie fizyki**. Na starcie niniejszego pakietu nie przypisuje się automatycznie ukończenia P0/P2: przygotowano brief, wyciąg danych i demonstracyjny eksperyment, natomiast oficjalne bramki niezależnej walidacji pozostają otwarte. Weryfikacja częściowa może być raportowana opisowo.

### 14.1. Kolejność i zależności

P0 → P1 → P2 → P3 → P4 → P5. Po P2 można równolegle rozpocząć P6 i przygotowanie P7/P8, lecz bez obniżenia wymagań danych. P9 zależy od P5 i właściwego EOS. P10 wymaga sprawdzonych bazowych wyników P3–P9 dla faktycznie wybranych hipotez. P11 nie może publikować niesprawdzonych twierdzeń jako wyników. R16 prowadzić przez cały program. Złożone obliczenia rozdzielić na małe eksperymenty i checkpointy.

## 15. Organizacja wielu agentów

| Rola | Zadanie | Ograniczenie |
|---|---|---|
| Coordinator | utrzymuje roadmap, graf zależności, decyzje | nie zastępuje eksperymentów narracją |
| Literature agent | źródła, prior art, kontrargumenty | nie uznaje wyników wyszukania za pełne pokrycie literatury |
| Data steward | import, jednostki, flagi, splits | nie imputuje braków jako faktów |
| Nuclear modeler | SEMF, EDF adapters, obrysy | nie utożsamia modelu z naturą |
| Geometry analyst | metryki, transformacje, null tests | nie wybiera osi po zobaczeniu testu dla symetrii |
| Quantum/response analyst | MPF, QGT, potencjały, odpowiedź | nie myli obserwabli z konwencją cechowania |
| Electronic/materials analyst | struktury, pasma, spin, transport | nie traktuje etykiet materiału jako wejść do blind testu |
| Extreme matter analyst | EOS, fazy, gęstości | nie rozszerza bez kontroli reżimu |
| Red-team reviewer | próbuje obalić hipotezy i szuka prior art | niezależny od dopasowania modelu |
| Reproducibility reviewer | odtwarza kod, sprawdza dowody | nie waliduje na podstawie samych wykresów |

Każdy agent zaczyna od konkretnego R/E i kończy zapisanym artefaktem, np. `research/experiments/E04/report.md`. Koordynator scala wyłącznie jawne wyniki; gdy agenci mają odmienne konkluzje, zachowuje obie z przyczyną. Nie traktować głosowania wielu modeli LLM jako niezależnych danych fizycznych. Oszczędzać kontekst przez indeks, krótkie manifesty i odczytywanie danych porcjami; nie przekazywać wszystkich 3109 rekordów do każdego wątku, jeżeli zadanie potrzebuje kilku.

## 16. Oczekiwany format raportu i artefakty

Każda iteracja musi mieć identyfikator, datę, statusy, wersję danych/modelu, źródła, polecenia lub kod, definicje metryk, wyniki z jednostkami i niepewnością, ograniczenia, kolejne kroki oraz dwa wskaźniki postępu. Szablony znajdują się w `NICEIL_RESEARCH_LOG_TEMPLATE.md`. Nie prezentować tylko obrazków lub tabel bez źródła. Gdy nie ma wyników, napisać „nie wykonano”, a nie „wstępnie potwierdzono”.

Minimalny pakiet do publikacji wyniku: pytanie, prerejestracja, model/dane, kod, manifest, wyniki, wykres, negative controls, porównanie do literatury, recenzja, status. Do katalogu ATLAS dodać model, datę i określony confidence/uncertainty; jeśli nie można go skalibrować, opisać jakościowo zastrzeżenia zamiast liczby.

## 17. Najważniejsze ryzyka i ścieżki ich eliminacji

| Ryzyko | Objaw | Mitigacja |
|---|---|---|
| Confirmation bias | idealny liść rysowany przed obliczeniami | H00, kontrola prostokątnej normalizacji, red team |
| Pseudoodkrycie | znana fizyka otrzymuje nazwę projektu | prior art, cytowania, dokładne oddzielenie innowacji architektonicznej od fizycznej |
| Błąd skali | magnetyzm elektronowy „wiąże” jądro | oszacowanie eV vs MeV, oddzielne Hamiltoniany |
| Artefakt siatki | ostatni punkt = rzekomy koniec materii | rozszerzenie zakresu, maska cutoffs |
| Zła konwencja mas | mieszanie atomowych i jądrowych Q | unit tests i jasno nazwane reference energy |
| Brak = zero | brak rekordu jako zakaz lub stabilność | nullable fields i flagi pochodzenia |
| Overfit | nowy parametr poprawia trening i kształt | holdout, porównanie złożoności i kalibracja |
| Fałszywa niezależność | te same dane w kilku bazach | lineage i wersje, blokowe/temporalne splity |
| Niedokładny solver | DFT gap=0 jako dowód metaliczności | convergence, korelacje, lepsza metoda i pomiar |
| Nieporównywalne fazy | porównanie izolowanego atomu z kryształem | phase/environment ID, kontrola geometrii |
| Zbyt szeroki scope | próba rozwiązania QCD, grawitacji i chemii od zera | modele efektywne, małe bramki, wątki niezależne |
| Hallucination | wymyślone prace/liczby/obliczenia | DOI, hash, log, niezależny review, status UNREPRODUCED |

## 18. Co byłoby sukcesem — trzy możliwe scenariusze

**S1: integracja bez nowej fizyki.** Znane oddziaływania, termodynamika i kwantowa odpowiedź wystarczają. Powstaje lepsza reprezentacja krajobrazu, przewidywań i niepewności. Jest to wartościowy rezultat, nawet jeśli idealny liść nie istnieje.

**S2: nowa relacja lub deskryptor.** Połączenie istniejących wielkości w fizycznie uzasadnionym formalizmie poprawia predykcję i wyjaśnia wcześniej niedostatecznie zbadane zależności. Konieczne są prior art i niezależne testy. Nie należy ogłaszać nowej siły.

**S3: anomalia wymagająca nowego mechanizmu.** Reszty pozostają powtarzalne, nie znikają po poprawieniu danych i modeli, a nowy człon daje odróżniające przewidywanie zgodne z innymi obserwacjami. Wymaga eksperymentalnego potwierdzenia przez niezależne badania. Jest to najbardziej wymagający scenariusz, a nie oczekiwany obowiązkowy wynik.

## 19. Polecenie startowe do skopiowania agentowi

> Jesteś głównym agentem badawczym NICEIL. Przeczytaj AGENTS.md i ten brief. Twoim zadaniem jest prowadzić niezależne, falsyfikowalne badania nad naturalną geometrią dopuszczalnych konfiguracji materii oraz relacjami energii, potencjałów, symetrii, odpowiedzi kwantowej i właściwości materiałów. Nie zakładaj prawdziwości hipotezy liścia ani istnienia brakującej siły. W pierwszej iteracji wykonaj audyt danych, rejestr prior art, odtwórz E00 i zaproponuj prerejestrację E01–E05, uwzględniając pomiary, dane ekstrapolowane, wersje i kontrolę negatywną. Przejdź do dalszych etapów wyłącznie z jasno zapisanymi założeniami i rzeczywistymi wynikami. Dla każdej hipotezy wskaż, co jest znane, co pozostaje otwarte i jak można ją obalić. Raportuj wykonane działania, wnioski negatywne, niepewność, postęp implementacji i niezależnej walidacji względem stałej roadmapy. Nie ogłaszaj nowego odkrycia bez dowodów. Priorytet: znaleźć rzeczywiste powiązania, których nie wyjaśniono lub nie przetestowano wystarczająco, nie powtarzać istniejącej teorii pod nową nazwą.

### Pytania przewodnie do dalszej eksploracji

- Czy istnieje niezależny od bazy danych i przyjętej siatki naturalny obrys wybranej, dobrze zdefiniowanej klasy stanów jądrowych?
- Czy asymetria po korekcie Coulomba i innych znanych efektów zawiera systematyczny, powtarzalny sygnał?
- Czy istnieje fizycznie uzasadniona metryka, a nie tylko transformacja współrzędnych, która wyjaśnia strukturę krajobrazu?
- Czy pochodne potencjału i odpowiedź kwantowa dodają wartość ponad same energie, klasyczne deskryptory i znane modele?
- Czy formalny most między jądrem, atomem a materiałem wskazuje mierzalne sprzężenia między skalami, czy jedynie podobny język matematyczny?
- Czy rzeczywiście brakuje parametru, relacji, czy raczej dokładniejszych obliczeń i danych?
- Czy model umie przewidywać konfiguracje i właściwości niewpisane do bazy, zachowując poprawną niepewność?

**Nadrzędna zasada: badamy to, co może istnieć w zgodzie z fizyką, a nie dopasowujemy fizyki do tego, co chcielibyśmy zobaczyć.**

<!-- END NICEIL_MASTER_RESEARCH.md -->

<!-- BEGIN NICEIL_DATA_CATALOG.md -->

# NICEIL — Data Catalog & Literature Seed

**Version 1.0 / 2026-12-05** · starter katalog; nie wyczerpujący systematyczny przegląd literatury. Odnośniki oznaczone V zostały sprawdzone w wynikach publicznego wyszukiwania podczas przygotowania pakietu; L oznacza link startowy / znany zasób wymagający sprawdzenia przez agenta. Weryfikacja adresu i opisu nie oznacza pobrania kompletnej bazy ani potwierdzenia wszystkich twierdzeń naukowych. Nie przypisujemy etykiety najnowszej edycji AME żadnemu numerowi bez weryfikacji u wydawcy. Nie przechowujemy tutaj kluczy API ani chronionych danych.

## 1. Źródłowe dane projektu

`NICEIL_LEGACY_NUCLIDES.md` zawiera całą tablicę `DATA` z pliku użytkownika `index (47).html` (NCE-SIM, deklarowane RDKit 2025.09.4). 3109 rekordów, 113 różnych Z, max N=177, brak Z 105–109. Pochodzenie individualnych rekordów: `legacy_reference_unknown`. Mas atomowych nie zastąpiono ani nie poprawiono. Niepewność, stan pomiarowy i historia oceny nie są dostarczone. Zbiór jest przydatny do regresji UI i importu; nie jest autorytatywnym ground truth.

## 2. Bazy i źródła danych

| ID | Źródło i link | Zakres | Status i uwagi |
|---|---|---|---|
| D01 | [Atomic Mass Data Resources, Argonne](https://www.anl.gov/phy/atomic-mass-data-resources) | AME / NUBASE, wersjonowane tabele | V; ustalić wersję, pobrać pliki i opisy formatów |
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

**Do pozyskania przez agenta:** oficjalne pliki mas i właściwości, niepewności i flagi ekstrapolacji; stara edycja do testu temporalnego; ≥2 porównywalne tabele teoretyczne; dane o promieniach ładunkowych, momentach i izotopowych przesunięciach; źródłowe struktury i pomiary materiałów. Nie zostały one w całości pobrane w niniejszym pakiecie. Nie skopiowano też zawartości publikacji; katalog jest mapą dostępu i instrukcją pozyskania.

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

<!-- END NICEIL_DATA_CATALOG.md -->

<!-- BEGIN NICEIL_BASELINE.md -->

# NICEIL — E00 / Baseline Demonstration

**Status: TESTED (demonstracja własna, bez niezależnej walidacji).**

Wykonano kod poniżej w Python 3.13.5, NumPy 2.3.5, float64, deterministycznie, bez dopasowania do danych i bez użycia bazy mas. Nie zachowano kodu z wcześniejszej rozmowy, więc nie można potwierdzić jego tożsamości z poniższym. Ten jawny eksperyment odtwarza jednak wartości 7040, 10 264 i maksymalne Z=173 oraz N=424 w konkretnym modelu i zakresie. Liczba kombinacji dla Z=2–250, N=2–1000 wynosi 248 751, nie 249 750. To nowy, reprodukowalny punkt odniesienia, nie walidacja całej wcześniejszej hipotezy.

## Definicja

Model SEMF, parametry a_v=15.75, a_s=17.8, a_c=0.711, a_a=23.7, a_pair=12 MeV; pairing ±12/√A. To wybrane do demonstracji współczynniki, nie optymalne parametry ustalone przez pomiar. Dla każdej siatki uwzględniono wyłącznie Z,N≥2, żeby wszystkie cztery testowane różnice separacji miały nieujemne liczniki; wyklucza to rzeczywiste lekkie nuklidy. Model szacuje też niektóre nierealistyczne układy córek z Z=0 lub N=0; nie należy traktować tego jako wiarygodnego modelu ich istnienia. Maski: B>0 i min(S1n,S1p,S2n,S2p)>10⁻⁹ MeV. Dodatkowy, **wyłącznie schematyczny** filtr klasycznej podatności na rozszczepienie x=E_C/(2E_surface)<1, nie pełen model barier, rozszczepień ani czasów życia. Nie uwzględniono korekt elektronowych, efektów powłokowych, kanałów α/β, rezonansów ani niepewności. Nie stosować do wniosków o liczbie istniejących jąder. Cel: sprawdzić, czy liczebność i obrys zależą od zakresu i filtrów.

## Wykonane wyniki

| Siatka (Z,N) / λ | Liczba punktów | B + separacje | Dodatkowy filtr x<1 | Maks. Z po filtrze | Maks. N po filtrze | Dotyka krawędzi Z/N po filtrze? |
|---|---:|---:|---:|---:|---:|---|
| Z2-120_N2-400 | 47481 | 7040 | 7040 | 120 | 282 | True/False |
| Z2-200_N2-400 | 79401 | 13992 | 10226 | 169 | 400 | False/True |
| Z2-250_N2-1000 | 248751 | 19922 | 10264 | 173 | 424 | False/False |
| Z2-350_N2-1500 | 523151 | 22198 | 10264 | 173 | 424 | False/False |
| lambda=0.0 | 62001 | 31995 | 31995 | 250 | 250 | True/True |
| lambda=0.25 | 62001 | 23440 | 23440 | 250 | 250 | True/True |
| lambda=0.5 | 62001 | 15655 | 15655 | 214 | 250 | False/True |
| lambda=0.75 | 62001 | 11051 | 10901 | 167 | 250 | False/True |
| lambda=1.0 | 62001 | 8037 | 7705 | 140 | 250 | False/True |

Test idealizowanej symetrii przy λ=0: maksymalna różnica |B(Z,N)−B(N,Z)| = **0 MeV** na symetrycznej siatce 2–250. To kontrola algebraiczna modelu, nie odkrycie nowej symetrii natury. Filtr klasycznej podatności ma arbitralnie ograniczony zakres stosowalności; zamknięcie w tym modelu, jeżeli wystąpiło, nie jest fizyczną granicą pierwiastków. Zmiany λ wykonano na kwadratowej siatce, więc nie porównuj ich liczebności bezpośrednio ze skanami o innych granicach. Przed wnioskami o geometrii należy wykonać pełne E03–E08 i benchmark AME.

## Kod do odtworzenia

```python
import numpy as np
import json

def binding(z,n,lam=1.0):
    z,n=np.asarray(z,dtype=float),np.asarray(n,dtype=float)
    a=z+n
    safe=np.where(a>0,a,1.)
    pair=np.where((z%2==0)&(n%2==0),12/np.sqrt(safe),np.where((z%2==1)&(n%2==1),-12/np.sqrt(safe),0.))
    b=15.75*safe-17.8*safe**(2/3)-lam*0.711*z*(z-1)/safe**(1/3)-23.7*(n-z)**2/safe+pair
    return np.where((a>0)&(z>=0)&(n>=0),b,np.nan)

def scan(zmax,nmax,lam):
    z,n=np.meshgrid(np.arange(2,zmax+1),np.arange(2,nmax+1),indexing='ij')
    b=binding(z,n,lam)
    sep=np.minimum.reduce([b-binding(z,n-1,lam),b-binding(z-1,n,lam),b-binding(z,n-2,lam),b-binding(z-2,n,lam)])
    mask=(b>0)&(sep>1e-9)
    # Schematic classical fissility condition only, not a lifetime or full fission barrier model.
    a=z+n
    x=lam*.711*z*(z-1)/(2*17.8*a)
    screened=mask&(x<1)
    def describe(m):
        return dict(count=int(m.sum()),max_z=int(z[m].max()) if m.any() else None,max_n=int(n[m].max()) if m.any() else None,touch_z_max=bool(m[-1,:].any()),touch_n_max=bool(m[:,-1].any()),count_Z2_120=int((m&(z<=120)).sum()))
    return dict(shape=list(mask.shape),combinations=int(mask.size),separation=describe(mask),fissility_screen=describe(screened))

if __name__=='__main__':
    out={}
    for zmax,nmax in [(120,400),(200,400),(250,1000),(350,1500)]:
        out[f'Z2-{zmax}_N2-{nmax}']=scan(zmax,nmax,1.)
    for lam in [0.,.25,.5,.75,1.]:
        out[f'lambda={lam}']=scan(250,250,lam)
    z,n=np.meshgrid(np.arange(2,251),np.arange(2,251),indexing='ij')
    out['lambda0_mirror_max_abs_MeV']=float(np.max(np.abs(binding(z,n,0)-binding(n,z,0))))
    print(json.dumps(out,indent=2,sort_keys=True))
```

## Pełny wynik JSON

```json
{
  "Z2-120_N2-400": {
    "combinations": 47481,
    "fissility_screen": {
      "count": 7040,
      "count_Z2_120": 7040,
      "max_n": 282,
      "max_z": 120,
      "touch_n_max": false,
      "touch_z_max": true
    },
    "separation": {
      "count": 7040,
      "count_Z2_120": 7040,
      "max_n": 282,
      "max_z": 120,
      "touch_n_max": false,
      "touch_z_max": true
    },
    "shape": [
      119,
      399
    ]
  },
  "Z2-200_N2-400": {
    "combinations": 79401,
    "fissility_screen": {
      "count": 10226,
      "count_Z2_120": 7040,
      "max_n": 400,
      "max_z": 169,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "separation": {
      "count": 13992,
      "count_Z2_120": 7040,
      "max_n": 400,
      "max_z": 200,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "shape": [
      199,
      399
    ]
  },
  "Z2-250_N2-1000": {
    "combinations": 248751,
    "fissility_screen": {
      "count": 10264,
      "count_Z2_120": 7040,
      "max_n": 424,
      "max_z": 173,
      "touch_n_max": false,
      "touch_z_max": false
    },
    "separation": {
      "count": 19922,
      "count_Z2_120": 7040,
      "max_n": 642,
      "max_z": 250,
      "touch_n_max": false,
      "touch_z_max": true
    },
    "shape": [
      249,
      999
    ]
  },
  "Z2-350_N2-1500": {
    "combinations": 523151,
    "fissility_screen": {
      "count": 10264,
      "count_Z2_120": 7040,
      "max_n": 424,
      "max_z": 173,
      "touch_n_max": false,
      "touch_z_max": false
    },
    "separation": {
      "count": 22198,
      "count_Z2_120": 7040,
      "max_n": 842,
      "max_z": 318,
      "touch_n_max": false,
      "touch_z_max": false
    },
    "shape": [
      349,
      1499
    ]
  },
  "lambda0_mirror_max_abs_MeV": 0.0,
  "lambda=0.0": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 31995,
      "count_Z2_120": 11090,
      "max_n": 250,
      "max_z": 250,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "separation": {
      "count": 31995,
      "count_Z2_120": 11090,
      "max_n": 250,
      "max_z": 250,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "shape": [
      249,
      249
    ]
  },
  "lambda=0.25": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 23440,
      "count_Z2_120": 10115,
      "max_n": 250,
      "max_z": 250,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "separation": {
      "count": 23440,
      "count_Z2_120": 10115,
      "max_n": 250,
      "max_z": 250,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "shape": [
      249,
      249
    ]
  },
  "lambda=0.5": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 15655,
      "count_Z2_120": 9111,
      "max_n": 250,
      "max_z": 214,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "separation": {
      "count": 15655,
      "count_Z2_120": 9111,
      "max_n": 250,
      "max_z": 214,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "shape": [
      249,
      249
    ]
  },
  "lambda=0.75": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 10901,
      "count_Z2_120": 8039,
      "max_n": 250,
      "max_z": 167,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "separation": {
      "count": 11051,
      "count_Z2_120": 8039,
      "max_n": 250,
      "max_z": 176,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "shape": [
      249,
      249
    ]
  },
  "lambda=1.0": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 7705,
      "count_Z2_120": 6884,
      "max_n": 250,
      "max_z": 140,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "separation": {
      "count": 8037,
      "count_Z2_120": 6884,
      "max_n": 250,
      "max_z": 152,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "shape": [
      249,
      249
    ]
  }
}
```

<!-- END NICEIL_BASELINE.md -->

<!-- BEGIN NICEIL_RESEARCH_LOG_TEMPLATE.md -->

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

<!-- END NICEIL_RESEARCH_LOG_TEMPLATE.md -->

<!-- BEGIN NICEIL_LEGACY_NUCLIDES.md -->

# NICEIL — Legacy NCE-SIM nuclide records

**Źródło:** `index (47).html` przesłany w rozmowie. SHA-256 całego pliku: `10453e26a6b59fbe52fe44536a3591a22bf62a903022d4108e22cad0b179d48a`.

Ekstrakcja tablicy `const DATA` bez modyfikacji wartości ani kolejności. Liczba rekordów: **3109**, unikalne pary Z,N: **3109**, 113 wartości Z, brak Z=105–109, maksymalny N=177. Deklarowana baza: RDKit periodic table 2025.09.4. Nie potwierdzono indywidualnie statusu pomiarowego ani niepewności. Wszystkie rekordy oznaczać `legacy_reference_unknown`. Używać do regresji, kontroli importu i wstępnej eksploracji; nie jako niezależnego benchmarku fizycznego. Brak lub 0 w natural abundance nie oznacza braku istnienia. Dane nie obejmują stanów izomerycznych jako oddzielnie identyfikowanych wpisów.

Format: CSV w bloku Markdown, gotowy do wyodrębnienia przez agenta. Kolumny `Z,N,atomic_mass_u,abundance_pct`. A=Z+N. Masa to masa atomowa w u, abundance w procentach zgodnie z konwencją źródła. Nie dodano sztucznych rekordów.

```csv
Z,N,atomic_mass_u,abundance_pct
1,0,1.007825032,99.9885
1,1,2.014101778,0.0115
1,2,3.016049278,0.0
1,3,4.02781,0.0
1,4,5.03531,0.0
1,5,6.04494,0.0
1,6,7.05275,0.0
2,1,3.016029319,0.000137
2,2,4.002603254,99.999863
2,3,5.01222,0.0
2,4,6.0188891,0.0
2,5,7.028021,0.0
2,6,8.033922,0.0
2,7,9.04395,0.0
2,8,10.0524,0.0
3,1,4.02719,0.0
3,2,5.01254,0.0
3,3,6.015122795,7.59
3,4,7.01600455,92.41
3,5,8.02248736,0.0
3,6,9.0267895,0.0
3,7,10.035481,0.0
3,8,11.043798,0.0
3,9,12.05378,0.0
4,2,6.019726,0.0
4,3,7.01692983,0.0
4,4,8.0053051,0.0
4,5,9.0121822,100.0
4,6,10.0135338,0.0
4,7,11.021658,0.0
4,8,12.026921,0.0
4,9,13.03569,0.0
4,10,14.04289,0.0
4,11,15.05346,0.0
4,12,16.06192,0.0
5,1,6.04681,0.0
5,2,7.02992,0.0
5,3,8.0246072,0.0
5,4,9.0133288,0.0
5,5,10.012937,19.9
5,6,11.0093054,80.1
5,7,12.0143521,0.0
5,8,13.0177802,0.0
5,9,14.025404,0.0
5,10,15.031103,0.0
5,11,16.03981,0.0
5,12,17.04699,0.0
5,13,18.05617,0.0
5,14,19.06373,0.0
6,2,8.037675,0.0
6,3,9.0310367,0.0
6,4,10.0168532,0.0
6,5,11.0114336,0.0
6,6,12.0,98.93
6,7,13.00335484,1.07
6,8,14.00324199,0.0
6,9,15.0105993,0.0
6,10,16.014701,0.0
6,11,17.022586,0.0
6,12,18.02676,0.0
6,13,19.03481,0.0
6,14,20.04032,0.0
6,15,21.04934,0.0
6,16,22.0572,0.0
7,3,10.04165,0.0
7,4,11.02609,0.0
7,5,12.0186132,0.0
7,6,13.00573861,0.0
7,7,14.003074,99.632
7,8,15.0001089,0.368
7,9,16.0061017,0.0
7,10,17.00845,0.0
7,11,18.014079,0.0
7,12,19.017029,0.0
7,13,20.02337,0.0
7,14,21.02711,0.0
7,15,22.03439,0.0
7,16,23.04122,0.0
7,17,24.05104,0.0
7,18,25.06066,0.0
8,4,12.034405,0.0
8,5,13.024812,0.0
8,6,14.00859625,0.0
8,7,15.0030656,0.0
8,8,15.99491462,99.757
8,9,16.9991317,0.038
8,10,17.999161,0.205
8,11,19.00358,0.0
8,12,20.0040767,0.0
8,13,21.008656,0.0
8,14,22.00997,0.0
8,15,23.01569,0.0
8,16,24.02047,0.0
8,17,25.02946,0.0
8,18,26.03834,0.0
8,19,27.04826,0.0
8,20,28.05781,0.0
9,5,14.03506,0.0
9,6,15.01801,0.0
9,7,16.011466,0.0
9,8,17.00209524,0.0
9,9,18.000938,0.0
9,10,18.99840322,100.0
9,11,19.99998132,0.0
9,12,20.999949,0.0
9,13,22.002999,0.0
9,14,23.00357,0.0
9,15,24.00812,0.0
9,16,25.0121,0.0
9,17,26.01962,0.0
9,18,27.02676,0.0
9,19,28.03567,0.0
9,20,29.04326,0.0
9,21,30.0525,0.0
9,22,31.06043,0.0
10,6,16.025761,0.0
10,7,17.017672,0.0
10,8,18.0057082,0.0
10,9,19.0018802,0.0
10,10,19.99244018,90.48
10,11,20.99384668,0.27
10,12,21.99138511,9.25
10,13,22.9944669,0.0
10,14,23.9936108,0.0
10,15,24.997737,0.0
10,16,26.000461,0.0
10,17,27.00759,0.0
10,18,28.01207,0.0
10,19,29.01939,0.0
10,20,30.0248,0.0
10,21,31.03311,0.0
10,22,32.04002,0.0
10,23,33.04938,0.0
10,24,34.05703,0.0
11,7,18.02597,0.0
11,8,19.013877,0.0
11,9,20.007351,0.0
11,10,20.9976552,0.0
11,11,21.9944364,0.0
11,12,22.98976928,100.0
11,13,23.99096278,0.0
11,14,24.989954,0.0
11,15,25.992633,0.0
11,16,26.994077,0.0
11,17,27.998938,0.0
11,18,29.002861,0.0
11,19,30.008976,0.0
11,20,31.01359,0.0
11,21,32.02047,0.0
11,22,33.02672,0.0
11,23,34.03517,0.0
11,24,35.04249,0.0
11,25,36.05148,0.0
11,26,37.05934,0.0
12,7,19.03547,0.0
12,8,20.018863,0.0
12,9,21.011713,0.0
12,10,21.9995738,0.0
12,11,22.9941237,0.0
12,12,23.9850417,78.99
12,13,24.98583692,10.0
12,14,25.98259293,11.01
12,15,26.98434059,0.0
12,16,27.9838768,0.0
12,17,28.9886,0.0
12,18,29.990434,0.0
12,19,30.996546,0.0
12,20,31.998975,0.0
12,21,33.005254,0.0
12,22,34.00946,0.0
12,23,35.01734,0.0
12,24,36.023,0.0
12,25,37.0314,0.0
12,26,38.03757,0.0
12,27,39.04677,0.0
12,28,40.05393,0.0
13,8,21.02804,0.0
13,9,22.01952,0.0
13,10,23.007267,0.0
13,11,23.9999389,0.0
13,12,24.9904281,0.0
13,13,25.98689169,0.0
13,14,26.98153863,100.0
13,15,27.98191031,0.0
13,16,28.980445,0.0
13,17,29.98296,0.0
13,18,30.983947,0.0
13,19,31.98812,0.0
13,20,32.99084,0.0
13,21,33.99685,0.0
13,22,34.99986,0.0
13,23,36.00621,0.0
13,24,37.01068,0.0
13,25,38.01723,0.0
13,26,39.02297,0.0
13,27,40.03145,0.0
13,28,41.03833,0.0
13,29,42.04689,0.0
14,8,22.03453,0.0
14,9,23.02552,0.0
14,10,24.011546,0.0
14,11,25.004106,0.0
14,12,25.99233,0.0
14,13,26.98670491,0.0
14,14,27.97692653,92.2297
14,15,28.9764947,4.6832
14,16,29.97377017,3.0872
14,17,30.97536323,0.0
14,18,31.97414808,0.0
14,19,32.978,0.0
14,20,33.978576,0.0
14,21,34.98458,0.0
14,22,35.9866,0.0
14,23,36.99294,0.0
14,24,37.99563,0.0
14,25,39.00207,0.0
14,26,40.00587,0.0
14,27,41.01456,0.0
14,28,42.01979,0.0
14,29,43.02866,0.0
14,30,44.03526,0.0
15,9,24.03435,0.0
15,10,25.02026,0.0
15,11,26.01178,0.0
15,12,26.99923,0.0
15,13,27.992315,0.0
15,14,28.9818006,0.0
15,15,29.9783138,0.0
15,16,30.97376163,100.0
15,17,31.97390727,0.0
15,18,32.9717255,0.0
15,19,33.973636,0.0
15,20,34.9733141,0.0
15,21,35.97826,0.0
15,22,36.97961,0.0
15,23,37.98416,0.0
15,24,38.98618,0.0
15,25,39.9913,0.0
15,26,40.99434,0.0
15,27,42.00101,0.0
15,28,43.00619,0.0
15,29,44.01299,0.0
15,30,45.01922,0.0
15,31,46.02738,0.0
16,10,26.02788,0.0
16,11,27.01883,0.0
16,12,28.00437,0.0
16,13,28.99661,0.0
16,14,29.984903,0.0
16,15,30.9795547,0.0
16,16,31.972071,94.93
16,17,32.97145876,0.76
16,18,33.9678669,4.29
16,19,34.96903216,0.0
16,20,35.96708076,0.02
16,21,36.97112557,0.0
16,22,37.971163,0.0
16,23,38.97513,0.0
16,24,39.97545,0.0
16,25,40.97958,0.0
16,26,41.98102,0.0
16,27,42.98715,0.0
16,28,43.99021,0.0
16,29,44.99651,0.0
16,30,46.00075,0.0
16,31,47.00859,0.0
16,32,48.01417,0.0
16,33,49.02362,0.0
17,11,28.02851,0.0
17,12,29.01411,0.0
17,13,30.00477,0.0
17,14,30.99241,0.0
17,15,31.98569,0.0
17,16,32.9774519,0.0
17,17,33.97376282,0.0
17,18,34.96885268,75.78
17,19,35.96830698,0.0
17,20,36.96590259,24.22
17,21,37.96801043,0.0
17,22,38.9680082,0.0
17,23,39.97042,0.0
17,24,40.97068,0.0
17,25,41.97325,0.0
17,26,42.97405,0.0
17,27,43.97828,0.0
17,28,44.98029,0.0
17,29,45.98421,0.0
17,30,46.98871,0.0
17,31,47.99495,0.0
17,32,49.00032,0.0
17,33,50.00784,0.0
17,34,51.01449,0.0
18,12,30.02156,0.0
18,13,31.01212,0.0
18,14,31.997638,0.0
18,15,32.9899257,0.0
18,16,33.9802712,0.0
18,17,34.9752576,0.0
18,18,35.96754511,0.3365
18,19,36.96677632,0.0
18,20,37.9627324,0.0632
18,21,38.964313,0.0
18,22,39.96238312,99.6003
18,23,40.9645006,0.0
18,24,41.963046,0.0
18,25,42.965636,0.0
18,26,43.964924,0.0
18,27,44.96804,0.0
18,28,45.96809,0.0
18,29,46.97219,0.0
18,30,47.97454,0.0
18,31,48.98052,0.0
18,32,49.98443,0.0
18,33,50.99163,0.0
18,34,51.99678,0.0
18,35,53.00494,0.0
19,13,32.02192,0.0
19,14,33.00726,0.0
19,15,33.99841,0.0
19,16,34.98801,0.0
19,17,35.981292,0.0
19,18,36.97337589,0.0
19,19,37.9690812,0.0
19,20,38.96370668,93.2581
19,21,39.96399848,0.0117
19,22,40.96182576,6.7302
19,23,41.96240281,0.0
19,24,42.960716,0.0
19,25,43.96156,0.0
19,26,44.960699,0.0
19,27,45.961977,0.0
19,28,46.961678,0.0
19,29,47.965514,0.0
19,30,48.96745,0.0
19,31,49.97278,0.0
19,32,50.97638,0.0
19,33,51.98261,0.0
19,34,52.98712,0.0
19,35,53.9942,0.0
19,36,54.99971,0.0
20,14,34.01412,0.0
20,15,35.00494,0.0
20,16,35.99309,0.0
20,17,36.98587,0.0
20,18,37.976318,0.0
20,19,38.9707197,0.0
20,20,39.96259098,96.941
20,21,40.96227806,0.0
20,22,41.95861801,0.647
20,23,42.9587666,0.135
20,24,43.9554818,2.086
20,25,44.9561866,0.0
20,26,45.9536926,0.004
20,27,46.954546,0.0
20,28,47.952534,0.187
20,29,48.955674,0.0
20,30,49.957519,0.0
20,31,50.9615,0.0
20,32,51.9651,0.0
20,33,52.97005,0.0
20,34,53.97435,0.0
20,35,54.98055,0.0
20,36,55.98557,0.0
20,37,56.99236,0.0
21,15,36.01492,0.0
21,16,37.00305,0.0
21,17,37.9947,0.0
21,18,38.98479,0.0
21,19,39.977967,0.0
21,20,40.96925113,0.0
21,21,41.96551643,0.0
21,22,42.9611507,0.0
21,23,43.9594028,0.0
21,24,44.9559119,100.0
21,25,45.9551719,0.0
21,26,46.9524075,0.0
21,27,47.952231,0.0
21,28,48.950024,0.0
21,29,49.952188,0.0
21,30,50.953603,0.0
21,31,51.95668,0.0
21,32,52.95961,0.0
21,33,53.96326,0.0
21,34,54.96824,0.0
21,35,55.97287,0.0
21,36,56.97779,0.0
21,37,57.98371,0.0
21,38,58.98922,0.0
21,39,59.99571,0.0
22,16,38.00977,0.0
22,17,39.00161,0.0
22,18,39.9905,0.0
22,19,40.98315,0.0
22,20,41.973031,0.0
22,21,42.968522,0.0
22,22,43.9596901,0.0
22,23,44.9581256,0.0
22,24,45.9526316,8.25
22,25,46.9517631,7.44
22,26,47.9479463,73.72
22,27,48.94787,5.41
22,28,49.9447912,5.18
22,29,50.946615,0.0
22,30,51.946897,0.0
22,31,52.94973,0.0
22,32,53.95105,0.0
22,33,54.95527,0.0
22,34,55.9582,0.0
22,35,56.96399,0.0
22,36,57.96697,0.0
22,37,58.97293,0.0
22,38,59.97676,0.0
22,39,60.9832,0.0
22,40,61.98749,0.0
22,41,62.99442,0.0
23,17,40.01109,0.0
23,18,40.99978,0.0
23,19,41.99123,0.0
23,20,42.98065,0.0
23,21,43.97411,0.0
23,22,44.965776,0.0
23,23,45.9602005,0.0
23,24,46.9549089,0.0
23,25,47.9522537,0.0
23,26,48.9485161,0.0
23,27,49.9471585,0.25
23,28,50.9439595,99.75
23,29,51.9447755,0.0
23,30,52.944338,0.0
23,31,53.94644,0.0
23,32,54.94723,0.0
23,33,55.95053,0.0
23,34,56.95256,0.0
23,35,57.95683,0.0
23,36,58.96021,0.0
23,37,59.96503,0.0
23,38,60.96848,0.0
23,39,61.97378,0.0
23,40,62.97755,0.0
23,41,63.98347,0.0
23,42,64.98792,0.0
24,18,42.00643,0.0
24,19,42.99771,0.0
24,20,43.98555,0.0
24,21,44.97964,0.0
24,22,45.968359,0.0
24,23,46.9629,0.0
24,24,47.954032,0.0
24,25,48.9513357,0.0
24,26,49.9460442,4.345
24,27,50.9447674,0.0
24,28,51.9405075,83.789
24,29,52.9406494,9.501
24,30,53.9388804,2.365
24,31,54.9408397,0.0
24,32,55.9406531,0.0
24,33,56.943613,0.0
24,34,57.94435,0.0
24,35,58.94859,0.0
24,36,59.95008,0.0
24,37,60.95472,0.0
24,38,61.95661,0.0
24,39,62.96186,0.0
24,40,63.96441,0.0
24,41,64.97016,0.0
24,42,65.97338,0.0
24,43,66.97955,0.0
25,19,44.00687,0.0
25,20,44.99451,0.0
25,21,45.98672,0.0
25,22,46.9761,0.0
25,23,47.96852,0.0
25,24,48.959618,0.0
25,25,49.9542382,0.0
25,26,50.9482108,0.0
25,27,51.9455655,0.0
25,28,52.9412901,0.0
25,29,53.9403589,0.0
25,30,54.9380451,100.0
25,31,55.9389049,0.0
25,32,56.9382854,0.0
25,33,57.93998,0.0
25,34,58.94044,0.0
25,35,59.94291,0.0
25,36,60.94465,0.0
25,37,61.94843,0.0
25,38,62.95024,0.0
25,39,63.95425,0.0
25,40,64.95634,0.0
25,41,65.96108,0.0
25,42,66.96414,0.0
25,43,67.9693,0.0
25,44,68.97284,0.0
26,19,45.01458,0.0
26,20,46.00081,0.0
26,21,46.99289,0.0
26,22,47.9805,0.0
26,23,48.97361,0.0
26,24,49.96299,0.0
26,25,50.95682,0.0
26,26,51.948114,0.0
26,27,52.9453079,0.0
26,28,53.9396105,5.845
26,29,54.9382934,0.0
26,30,55.9349375,91.754
26,31,56.935394,2.119
26,32,57.9332756,0.282
26,33,58.9348755,0.0
26,34,59.934072,0.0
26,35,60.936745,0.0
26,36,61.936767,0.0
26,37,62.94037,0.0
26,38,63.9412,0.0
26,39,64.94538,0.0
26,40,65.94678,0.0
26,41,66.95095,0.0
26,42,67.9537,0.0
26,43,68.95878,0.0
26,44,69.96146,0.0
26,45,70.96672,0.0
26,46,71.96962,0.0
27,20,47.01149,0.0
27,21,48.00176,0.0
27,22,48.98972,0.0
27,23,49.98154,0.0
27,24,50.97072,0.0
27,25,51.96359,0.0
27,26,52.954219,0.0
27,27,53.9484596,0.0
27,28,54.941999,0.0
27,29,55.9398393,0.0
27,30,56.9362914,0.0
27,31,57.9357528,0.0
27,32,58.933195,100.0
27,33,59.9338171,0.0
27,34,60.9324758,0.0
27,35,61.934051,0.0
27,36,62.933612,0.0
27,37,63.93581,0.0
27,38,64.936478,0.0
27,39,65.93976,0.0
27,40,66.94089,0.0
27,41,67.94487,0.0
27,42,68.94632,0.0
27,43,69.951,0.0
27,44,70.9529,0.0
27,45,71.95781,0.0
27,46,72.96024,0.0
27,47,73.96538,0.0
27,48,74.96833,0.0
28,20,48.01975,0.0
28,21,49.00966,0.0
28,22,49.99593,0.0
28,23,50.98772,0.0
28,24,51.97568,0.0
28,25,52.96847,0.0
28,26,53.95791,0.0
28,27,54.95133,0.0
28,28,55.942132,0.0
28,29,56.9397935,0.0
28,30,57.9353429,68.0769
28,31,58.9343467,0.0
28,32,59.9307864,26.2231
28,33,60.931056,1.1399
28,34,61.9283451,3.6345
28,35,62.9296694,0.0
28,36,63.927966,0.9256
28,37,64.9300843,0.0
28,38,65.9291393,0.0
28,39,66.931569,0.0
28,40,67.931869,0.0
28,41,68.93561,0.0
28,42,69.9365,0.0
28,43,70.94074,0.0
28,44,71.94209,0.0
28,45,72.94647,0.0
28,46,73.94807,0.0
28,47,74.95287,0.0
28,48,75.95533,0.0
28,49,76.96055,0.0
28,50,77.96318,0.0
29,23,51.99718,0.0
29,24,52.98555,0.0
29,25,53.97671,0.0
29,26,54.96605,0.0
29,27,55.95856,0.0
29,28,56.949211,0.0
29,29,57.9445385,0.0
29,30,58.939498,0.0
29,31,59.937365,0.0
29,32,60.9334578,0.0
29,33,61.932584,0.0
29,34,62.9295975,69.17
29,35,63.9297642,0.0
29,36,64.9277895,30.83
29,37,65.9288688,0.0
29,38,66.9277303,0.0
29,39,67.9296109,0.0
29,40,68.9294293,0.0
29,41,69.9323923,0.0
29,42,70.9326768,0.0
29,43,71.9358203,0.0
29,44,72.936675,0.0
29,45,73.939875,0.0
29,46,74.9419,0.0
29,47,75.945275,0.0
29,48,76.94785,0.0
29,49,77.95196,0.0
29,50,78.95456,0.0
29,51,79.96087,0.0
30,24,53.99295,0.0
30,25,54.98398,0.0
30,26,55.97238,0.0
30,27,56.96479,0.0
30,28,57.95459,0.0
30,29,58.94926,0.0
30,30,59.941827,0.0
30,31,60.939511,0.0
30,32,61.93433,0.0
30,33,62.9332116,0.0
30,34,63.9291422,48.63
30,35,64.929241,0.0
30,36,65.9260334,27.9
30,37,66.9271273,4.1
30,38,67.9248442,18.75
30,39,68.9265503,0.0
30,40,69.9253193,0.62
30,41,70.927722,0.0
30,42,71.926858,0.0
30,43,72.92978,0.0
30,44,73.92946,0.0
30,45,74.93294,0.0
30,46,75.93329,0.0
30,47,76.93696,0.0
30,48,77.93844,0.0
30,49,78.94265,0.0
30,50,79.94434,0.0
30,51,80.95048,0.0
30,52,81.95442,0.0
30,53,82.96103,0.0
31,25,55.99491,0.0
31,26,56.98293,0.0
31,27,57.97425,0.0
31,28,58.96337,0.0
31,29,59.95706,0.0
31,30,60.94945,0.0
31,31,61.944175,0.0
31,32,62.9392942,0.0
31,33,63.9368387,0.0
31,34,64.9327348,0.0
31,35,65.931589,0.0
31,36,66.9282017,0.0
31,37,67.9279801,0.0
31,38,68.9255736,60.108
31,39,69.926022,0.0
31,40,70.9247013,39.892
31,41,71.9263663,0.0
31,42,72.9251747,0.0
31,43,73.926946,0.0
31,44,74.9265002,0.0
31,45,75.9288276,0.0
31,46,76.9291543,0.0
31,47,77.9316082,0.0
31,48,78.93289,0.0
31,49,79.93652,0.0
31,50,80.93775,0.0
31,51,81.94299,0.0
31,52,82.94698,0.0
31,53,83.95265,0.0
31,54,84.957,0.0
31,55,85.96312,0.0
32,26,57.99101,0.0
32,27,58.98175,0.0
32,28,59.97019,0.0
32,29,60.96379,0.0
32,30,61.95465,0.0
32,31,62.94964,0.0
32,32,63.94165,0.0
32,33,64.93944,0.0
32,34,65.93384,0.0
32,35,66.932734,0.0
32,36,67.928094,0.0
32,37,68.9279645,0.0
32,38,69.9242474,20.84
32,39,70.924951,0.0
32,40,71.9220758,27.54
32,41,72.9234589,7.73
32,42,73.9211778,36.28
32,43,74.9228589,0.0
32,44,75.9214026,7.61
32,45,76.9235486,0.0
32,46,77.922853,0.0
32,47,78.9254,0.0
32,48,79.92537,0.0
32,49,80.92882,0.0
32,50,81.92955,0.0
32,51,82.93462,0.0
32,52,83.93747,0.0
32,53,84.94303,0.0
32,54,85.94649,0.0
32,55,86.95251,0.0
32,56,87.95691,0.0
32,57,88.96383,0.0
33,27,59.99313,0.0
33,28,60.98062,0.0
33,29,61.9732,0.0
33,30,62.96369,0.0
33,31,63.95757,0.0
33,32,64.94956,0.0
33,33,65.94471,0.0
33,34,66.93919,0.0
33,35,67.93677,0.0
33,36,68.93227,0.0
33,37,69.93092,0.0
33,38,70.927112,0.0
33,39,71.926752,0.0
33,40,72.923825,0.0
33,41,73.9239287,0.0
33,42,74.9215965,100.0
33,43,75.922394,0.0
33,44,76.9206473,0.0
33,45,77.921827,0.0
33,46,78.920948,0.0
33,47,79.922534,0.0
33,48,80.922132,0.0
33,49,81.9245,0.0
33,50,82.92498,0.0
33,51,83.92906,0.0
33,52,84.93202,0.0
33,53,85.9365,0.0
33,54,86.9399,0.0
33,55,87.94494,0.0
33,56,88.94939,0.0
33,57,89.9555,0.0
33,58,90.96043,0.0
33,59,91.9668,0.0
34,31,64.96466,0.0
34,32,65.95521,0.0
34,33,66.95009,0.0
34,34,67.9418,0.0
34,35,68.93956,0.0
34,36,69.93339,0.0
34,37,70.93224,0.0
34,38,71.927112,0.0
34,39,72.926765,0.0
34,40,73.9224764,0.89
34,41,74.9225234,0.0
34,42,75.9192136,9.37
34,43,76.919914,7.63
34,44,77.9173091,23.77
34,45,78.9184991,0.0
34,46,79.9165213,49.61
34,47,80.9179925,0.0
34,48,81.9166994,8.73
34,49,82.919118,0.0
34,50,83.918462,0.0
34,51,84.92225,0.0
34,52,85.924272,0.0
34,53,86.92852,0.0
34,54,87.93142,0.0
34,55,88.93645,0.0
34,56,89.93996,0.0
34,57,90.94596,0.0
34,58,91.94992,0.0
34,59,92.95629,0.0
34,60,93.96049,0.0
35,32,66.96479,0.0
35,33,67.95852,0.0
35,34,68.95011,0.0
35,35,69.94479,0.0
35,36,70.93874,0.0
35,37,71.93664,0.0
35,38,72.93169,0.0
35,39,73.929891,0.0
35,40,74.925776,0.0
35,41,75.924541,0.0
35,42,76.921379,0.0
35,43,77.921146,0.0
35,44,78.9183371,50.69
35,45,79.9185293,0.0
35,46,80.9162906,49.31
35,47,81.9168041,0.0
35,48,82.91518,0.0
35,49,83.916479,0.0
35,50,84.915608,0.0
35,51,85.918798,0.0
35,52,86.920711,0.0
35,53,87.92407,0.0
35,54,88.92639,0.0
35,55,89.93063,0.0
35,56,90.93397,0.0
35,57,91.93926,0.0
35,58,92.94305,0.0
35,59,93.94868,0.0
35,60,94.95287,0.0
35,61,95.95853,0.0
35,62,96.9628,0.0
36,33,68.96518,0.0
36,34,69.95526,0.0
36,35,70.94963,0.0
36,36,71.942092,0.0
36,37,72.939289,0.0
36,38,73.9330844,0.0
36,39,74.930946,0.0
36,40,75.92591,0.0
36,41,76.92467,0.0
36,42,77.9203648,0.35
36,43,78.920082,0.0
36,44,79.916379,2.28
36,45,80.916592,0.0
36,46,81.9134836,11.58
36,47,82.914136,11.49
36,48,83.911507,57.0
36,49,84.9125273,0.0
36,50,85.91061073,17.3
36,51,86.91335486,0.0
36,52,87.914447,0.0
36,53,88.91763,0.0
36,54,89.919517,0.0
36,55,90.92345,0.0
36,56,91.926156,0.0
36,57,92.93127,0.0
36,58,93.93436,0.0
36,59,94.93984,0.0
36,60,95.94307,0.0
36,61,96.94856,0.0
36,62,97.95191,0.0
36,63,98.9576,0.0
36,64,99.96114,0.0
37,34,70.96532,0.0
37,35,71.95908,0.0
37,36,72.95056,0.0
37,37,73.944265,0.0
37,38,74.93857,0.0
37,39,75.9350722,0.0
37,40,76.930408,0.0
37,41,77.928141,0.0
37,42,78.923989,0.0
37,43,79.922519,0.0
37,44,80.918996,0.0
37,45,81.9182086,0.0
37,46,82.91511,0.0
37,47,83.914385,0.0
37,48,84.91178974,72.17
37,49,85.91116742,0.0
37,50,86.90918053,27.83
37,51,87.91131559,0.0
37,52,88.912278,0.0
37,53,89.914802,0.0
37,54,90.916537,0.0
37,55,91.919729,0.0
37,56,92.922042,0.0
37,57,93.926405,0.0
37,58,94.929303,0.0
37,59,95.93427,0.0
37,60,96.93735,0.0
37,61,97.94179,0.0
37,62,98.94538,0.0
37,63,99.94987,0.0
37,64,100.9532,0.0
37,65,101.95887,0.0
38,35,72.96597,0.0
38,36,73.95631,0.0
38,37,74.94995,0.0
38,38,75.94177,0.0
38,39,76.937945,0.0
38,40,77.93218,0.0
38,41,78.929708,0.0
38,42,79.924521,0.0
38,43,80.923212,0.0
38,44,81.918402,0.0
38,45,82.917557,0.0
38,46,83.913425,0.56
38,47,84.912933,0.0
38,48,85.9092602,9.86
38,49,86.9088771,7.0
38,50,87.9056121,82.58
38,51,88.9074507,0.0
38,52,89.907738,0.0
38,53,90.910203,0.0
38,54,91.911038,0.0
38,55,92.914026,0.0
38,56,93.915361,0.0
38,57,94.919359,0.0
38,58,95.921697,0.0
38,59,96.926153,0.0
38,60,97.928453,0.0
38,61,98.93324,0.0
38,62,99.93535,0.0
38,63,100.94052,0.0
38,64,101.94302,0.0
38,65,102.94895,0.0
38,66,103.95233,0.0
38,67,104.95858,0.0
39,37,75.95845,0.0
39,38,76.94965,0.0
39,39,77.94361,0.0
39,40,78.93735,0.0
39,41,79.93428,0.0
39,42,80.92913,0.0
39,43,81.92679,0.0
39,44,82.92235,0.0
39,45,83.92039,0.0
39,46,84.916433,0.0
39,47,85.914886,0.0
39,48,86.9108757,0.0
39,49,87.9095011,0.0
39,50,88.9058483,100.0
39,51,89.9071519,0.0
39,52,90.907305,0.0
39,53,91.908949,0.0
39,54,92.909583,0.0
39,55,93.911595,0.0
39,56,94.912821,0.0
39,57,95.915891,0.0
39,58,96.918134,0.0
39,59,97.922203,0.0
39,60,98.924636,0.0
39,61,99.92776,0.0
39,62,100.93031,0.0
39,63,101.93356,0.0
39,64,102.93673,0.0
39,65,103.94105,0.0
39,66,104.94487,0.0
39,67,105.94979,0.0
39,68,106.95414,0.0
39,69,107.95948,0.0
40,38,77.95523,0.0
40,39,78.94916,0.0
40,40,79.9404,0.0
40,41,80.93721,0.0
40,42,81.93109,0.0
40,43,82.92865,0.0
40,44,83.92325,0.0
40,45,84.92147,0.0
40,46,85.91647,0.0
40,47,86.914816,0.0
40,48,87.910227,0.0
40,49,88.90889,0.0
40,50,89.9047044,51.45
40,51,90.9056458,11.22
40,52,91.9050408,17.15
40,53,92.906476,0.0
40,54,93.9063152,17.38
40,55,94.9080426,0.0
40,56,95.9082734,2.8
40,57,96.9109531,0.0
40,58,97.912735,0.0
40,59,98.916512,0.0
40,60,99.91776,0.0
40,61,100.92114,0.0
40,62,101.92298,0.0
40,63,102.9266,0.0
40,64,103.92878,0.0
40,65,104.93305,0.0
40,66,105.93591,0.0
40,67,106.94075,0.0
40,68,107.94396,0.0
40,69,108.94924,0.0
40,70,109.95287,0.0
41,40,80.94903,0.0
41,41,81.94313,0.0
41,42,82.93671,0.0
41,43,83.93357,0.0
41,44,84.92791,0.0
41,45,85.92504,0.0
41,46,86.92036,0.0
41,47,87.91833,0.0
41,48,88.913418,0.0
41,49,89.911265,0.0
41,50,90.906996,0.0
41,51,91.907194,0.0
41,52,92.9063781,100.0
41,53,93.9072839,0.0
41,54,94.9068358,0.0
41,55,95.908101,0.0
41,56,96.9080986,0.0
41,57,97.910328,0.0
41,58,98.911618,0.0
41,59,99.914182,0.0
41,60,100.915252,0.0
41,61,101.91804,0.0
41,62,102.91914,0.0
41,63,103.92246,0.0
41,64,104.92394,0.0
41,65,105.92797,0.0
41,66,106.93031,0.0
41,67,107.93484,0.0
41,68,108.93763,0.0
41,69,109.94244,0.0
41,70,110.94565,0.0
41,71,111.95083,0.0
41,72,112.9547,0.0
42,41,82.94874,0.0
42,42,83.94009,0.0
42,43,84.93655,0.0
42,44,85.9307,0.0
42,45,86.92733,0.0
42,46,87.921953,0.0
42,47,88.91948,0.0
42,48,89.913937,0.0
42,49,90.91175,0.0
42,50,91.906811,14.84
42,51,92.906813,0.0
42,52,93.9050883,9.25
42,53,94.9058421,15.92
42,54,95.9046795,16.68
42,55,96.9060215,9.55
42,56,97.9054082,24.13
42,57,98.9077119,0.0
42,58,99.907477,9.63
42,59,100.910347,0.0
42,60,101.910297,0.0
42,61,102.91321,0.0
42,62,103.91376,0.0
42,63,104.91697,0.0
42,64,105.918137,0.0
42,65,106.92169,0.0
42,66,107.92345,0.0
42,67,108.92781,0.0
42,68,109.92973,0.0
42,69,110.93441,0.0
42,70,111.93684,0.0
42,71,112.94188,0.0
42,72,113.94492,0.0
42,73,114.95029,0.0
43,42,84.94883,0.0
43,43,85.94288,0.0
43,44,86.93653,0.0
43,45,87.93268,0.0
43,46,88.92717,0.0
43,47,89.92356,0.0
43,48,90.91843,0.0
43,49,91.91526,0.0
43,50,92.910249,0.0
43,51,93.909657,0.0
43,52,94.907657,0.0
43,53,95.907871,0.0
43,54,96.906365,0.0
43,55,97.907216,0.0
43,56,98.9062547,0.0
43,57,99.9076578,0.0
43,58,100.907315,0.0
43,59,101.909215,0.0
43,60,102.909181,0.0
43,61,103.91145,0.0
43,62,104.91166,0.0
43,63,105.914358,0.0
43,64,106.91508,0.0
43,65,107.91846,0.0
43,66,108.91998,0.0
43,67,109.92382,0.0
43,68,110.92569,0.0
43,69,111.92915,0.0
43,70,112.93159,0.0
43,71,113.93588,0.0
43,72,114.93869,0.0
43,73,115.94337,0.0
43,74,116.94648,0.0
43,75,117.95148,0.0
44,43,86.94918,0.0
44,44,87.94026,0.0
44,45,88.93611,0.0
44,46,89.92989,0.0
44,47,90.92629,0.0
44,48,91.92012,0.0
44,49,92.91705,0.0
44,50,93.91136,0.0
44,51,94.910413,0.0
44,52,95.907598,5.54
44,53,96.907555,0.0
44,54,97.905287,1.87
44,55,98.9059393,12.76
44,56,99.9042195,12.6
44,57,100.9055821,17.06
44,58,101.9043493,31.55
44,59,102.9063238,0.0
44,60,103.905433,18.62
44,61,104.907753,0.0
44,62,105.907329,0.0
44,63,106.90991,0.0
44,64,107.91017,0.0
44,65,108.9132,0.0
44,66,109.91414,0.0
44,67,110.9177,0.0
44,68,111.91897,0.0
44,69,112.92249,0.0
44,70,113.92428,0.0
44,71,114.92869,0.0
44,72,115.93081,0.0
44,73,116.93558,0.0
44,74,117.93782,0.0
44,75,118.94284,0.0
44,76,119.94531,0.0
45,44,88.94884,0.0
45,45,89.94287,0.0
45,46,90.93655,0.0
45,47,91.93198,0.0
45,48,92.92574,0.0
45,49,93.9217,0.0
45,50,94.9159,0.0
45,51,95.914461,0.0
45,52,96.91134,0.0
45,53,97.910708,0.0
45,54,98.908132,0.0
45,55,99.908122,0.0
45,56,100.906164,0.0
45,57,101.906843,0.0
45,58,102.905504,100.0
45,59,103.906656,0.0
45,60,104.905694,0.0
45,61,105.907287,0.0
45,62,106.906748,0.0
45,63,107.90873,0.0
45,64,108.908737,0.0
45,65,109.91114,0.0
45,66,110.91159,0.0
45,67,111.91439,0.0
45,68,112.91553,0.0
45,69,113.91881,0.0
45,70,114.92033,0.0
45,71,115.92406,0.0
45,72,116.92598,0.0
45,73,117.93007,0.0
45,74,118.93211,0.0
45,75,119.93641,0.0
45,76,120.93872,0.0
45,77,121.94321,0.0
46,45,90.94911,0.0
46,46,91.94042,0.0
46,47,92.93591,0.0
46,48,93.92877,0.0
46,49,94.92469,0.0
46,50,95.91816,0.0
46,51,96.91648,0.0
46,52,97.912721,0.0
46,53,98.911768,0.0
46,54,99.908506,0.0
46,55,100.908289,0.0
46,56,101.905609,1.02
46,57,102.906087,0.0
46,58,103.904036,11.14
46,59,104.905085,22.33
46,60,105.903486,27.33
46,61,106.905133,0.0
46,62,107.903892,26.46
46,63,108.90595,0.0
46,64,109.905153,11.72
46,65,110.907671,0.0
46,66,111.907314,0.0
46,67,112.91015,0.0
46,68,113.910363,0.0
46,69,114.91368,0.0
46,70,115.91416,0.0
46,71,116.91784,0.0
46,72,117.91898,0.0
46,73,118.92311,0.0
46,74,119.92469,0.0
46,75,120.92887,0.0
46,76,121.93055,0.0
46,77,122.93493,0.0
46,78,123.93688,0.0
47,46,92.94978,0.0
47,47,93.94278,0.0
47,48,94.93548,0.0
47,49,95.93068,0.0
47,50,96.92397,0.0
47,51,97.92157,0.0
47,52,98.9176,0.0
47,53,99.9161,0.0
47,54,100.9128,0.0
47,55,101.91169,0.0
47,56,102.908973,0.0
47,57,103.908629,0.0
47,58,104.906529,0.0
47,59,105.906669,0.0
47,60,106.905097,51.839
47,61,107.905956,0.0
47,62,108.904752,48.161
47,63,109.906107,0.0
47,64,110.905291,0.0
47,65,111.907005,0.0
47,66,112.906567,0.0
47,67,113.908804,0.0
47,68,114.90876,0.0
47,69,115.91136,0.0
47,70,116.91168,0.0
47,71,117.91458,0.0
47,72,118.91567,0.0
47,73,119.91879,0.0
47,74,120.91985,0.0
47,75,121.92353,0.0
47,76,122.9249,0.0
47,77,123.92864,0.0
47,78,124.93043,0.0
47,79,125.9345,0.0
47,80,126.93677,0.0
47,81,127.94117,0.0
47,82,128.94369,0.0
47,83,129.95045,0.0
48,47,94.94987,0.0
48,48,95.93977,0.0
48,49,96.93494,0.0
48,50,97.9274,0.0
48,51,98.92501,0.0
48,52,99.92029,0.0
48,53,100.91868,0.0
48,54,101.91446,0.0
48,55,102.913419,0.0
48,56,103.909849,0.0
48,57,104.909468,0.0
48,58,105.906459,1.25
48,59,106.906618,0.0
48,60,107.904184,0.89
48,61,108.904982,0.0
48,62,109.9030021,12.49
48,63,110.9041781,12.8
48,64,111.9027578,24.13
48,65,112.9044017,12.22
48,66,113.9033585,28.73
48,67,114.905431,0.0
48,68,115.904756,7.49
48,69,116.907219,0.0
48,70,117.906915,0.0
48,71,118.90992,0.0
48,72,119.90985,0.0
48,73,120.91298,0.0
48,74,121.91333,0.0
48,75,122.917,0.0
48,76,123.91765,0.0
48,77,124.92125,0.0
48,78,125.92235,0.0
48,79,126.92644,0.0
48,80,127.92776,0.0
48,81,128.93215,0.0
48,82,129.9339,0.0
48,83,130.94067,0.0
48,84,131.94555,0.0
49,48,96.94954,0.0
49,49,97.94214,0.0
49,50,98.93422,0.0
49,51,99.93111,0.0
49,52,100.92634,0.0
49,53,101.92409,0.0
49,54,102.919914,0.0
49,55,103.9183,0.0
49,56,104.914674,0.0
49,57,105.913465,0.0
49,58,106.910295,0.0
49,59,107.909698,0.0
49,60,108.907151,0.0
49,61,109.907165,0.0
49,62,110.905103,0.0
49,63,111.905532,0.0
49,64,112.904058,4.29
49,65,113.904914,0.0
49,66,114.903878,95.71
49,67,115.90526,0.0
49,68,116.904514,0.0
49,69,117.906354,0.0
49,70,118.905845,0.0
49,71,119.90796,0.0
49,72,120.907846,0.0
49,73,121.91028,0.0
49,74,122.910438,0.0
49,75,123.91318,0.0
49,76,124.9136,0.0
49,77,125.91646,0.0
49,78,126.91735,0.0
49,79,127.92017,0.0
49,80,128.9217,0.0
49,81,129.92497,0.0
49,82,130.92685,0.0
49,83,131.93299,0.0
49,84,132.93781,0.0
49,85,133.94415,0.0
49,86,134.94933,0.0
50,49,98.94933,0.0
50,50,99.93904,0.0
50,51,100.93606,0.0
50,52,101.9303,0.0
50,53,102.9281,0.0
50,54,103.92314,0.0
50,55,104.92135,0.0
50,56,105.91688,0.0
50,57,106.91564,0.0
50,58,107.911925,0.0
50,59,108.911283,0.0
50,60,109.907843,0.0
50,61,110.907734,0.0
50,62,111.904818,0.97
50,63,112.905171,0.0
50,64,113.902779,0.66
50,65,114.903342,0.34
50,66,115.901741,14.54
50,67,116.902952,7.68
50,68,117.901603,24.22
50,69,118.903308,8.59
50,70,119.9021947,32.58
50,71,120.9042355,0.0
50,72,121.903439,4.63
50,73,122.9057208,0.0
50,74,123.9052739,5.79
50,75,124.9077841,0.0
50,76,125.907653,0.0
50,77,126.91036,0.0
50,78,127.910537,0.0
50,79,128.91348,0.0
50,80,129.913967,0.0
50,81,130.917,0.0
50,82,131.917816,0.0
50,83,132.92383,0.0
50,84,133.92829,0.0
50,85,134.93473,0.0
50,86,135.93934,0.0
50,87,136.94599,0.0
51,52,102.93969,0.0
51,53,103.93647,0.0
51,54,104.93149,0.0
51,55,105.92879,0.0
51,56,106.92415,0.0
51,57,107.92216,0.0
51,58,108.918132,0.0
51,59,109.91675,0.0
51,60,110.91316,0.0
51,61,111.912398,0.0
51,62,112.909372,0.0
51,63,113.90927,0.0
51,64,114.906598,0.0
51,65,115.906794,0.0
51,66,116.904836,0.0
51,67,117.905529,0.0
51,68,118.903942,0.0
51,69,119.905072,0.0
51,70,120.9038157,57.21
51,71,121.9051737,0.0
51,72,122.904214,42.79
51,73,123.9059357,0.0
51,74,124.9052538,0.0
51,75,125.90725,0.0
51,76,126.906924,0.0
51,77,127.909169,0.0
51,78,128.909148,0.0
51,79,129.911656,0.0
51,80,130.911982,0.0
51,81,131.914467,0.0
51,82,132.915252,0.0
51,83,133.92038,0.0
51,84,134.92517,0.0
51,85,135.93035,0.0
51,86,136.93531,0.0
51,87,137.94079,0.0
51,88,138.94598,0.0
52,53,104.94364,0.0
52,54,105.9375,0.0
52,55,106.93501,0.0
52,56,107.92944,0.0
52,57,108.92742,0.0
52,58,109.92241,0.0
52,59,110.92111,0.0
52,60,111.91701,0.0
52,61,112.91589,0.0
52,62,113.91209,0.0
52,63,114.9119,0.0
52,64,115.90846,0.0
52,65,116.908645,0.0
52,66,117.905828,0.0
52,67,118.906404,0.0
52,68,119.90402,0.09
52,69,120.904936,0.0
52,70,121.9030439,2.55
52,71,122.90427,0.89
52,72,123.9028179,4.74
52,73,124.9044307,7.07
52,74,125.9033117,18.84
52,75,126.9052263,0.0
52,76,127.9044631,31.74
52,77,128.9065982,0.0
52,78,129.9062244,34.08
52,79,130.9085239,0.0
52,80,131.908553,0.0
52,81,132.910955,0.0
52,82,133.911369,0.0
52,83,134.91645,0.0
52,84,135.9201,0.0
52,85,136.92532,0.0
52,86,137.92922,0.0
52,87,138.93473,0.0
52,88,139.93885,0.0
52,89,140.94465,0.0
52,90,141.94908,0.0
53,55,107.94348,0.0
53,56,108.93815,0.0
53,57,109.93524,0.0
53,58,110.93028,0.0
53,59,111.92797,0.0
53,60,112.92364,0.0
53,61,113.92185,0.0
53,62,114.91805,0.0
53,63,115.91681,0.0
53,64,116.91365,0.0
53,65,117.913074,0.0
53,66,118.91007,0.0
53,67,119.910048,0.0
53,68,120.907367,0.0
53,69,121.907589,0.0
53,70,122.905589,0.0
53,71,123.9062099,0.0
53,72,124.9046302,0.0
53,73,125.905624,0.0
53,74,126.904473,100.0
53,75,127.905809,0.0
53,76,128.904988,0.0
53,77,129.906674,0.0
53,78,130.9061246,0.0
53,79,131.907997,0.0
53,80,132.907797,0.0
53,81,133.909744,0.0
53,82,134.910048,0.0
53,83,135.91465,0.0
53,84,136.917871,0.0
53,85,137.92235,0.0
53,86,138.9261,0.0
53,87,139.931,0.0
53,88,140.93503,0.0
53,89,141.94018,0.0
53,90,142.94456,0.0
53,91,143.94999,0.0
54,56,109.94428,0.0
54,57,110.9416,0.0
54,58,111.93562,0.0
54,59,112.93334,0.0
54,60,113.92798,0.0
54,61,114.926294,0.0
54,62,115.921581,0.0
54,63,116.920359,0.0
54,64,117.916179,0.0
54,65,118.915411,0.0
54,66,119.911784,0.0
54,67,120.911462,0.0
54,68,121.908368,0.0
54,69,122.908482,0.0
54,70,123.905893,0.09
54,71,124.9063955,0.0
54,72,125.904274,0.09
54,73,126.905184,0.0
54,74,127.9035313,1.92
54,75,128.9047794,26.44
54,76,129.903508,4.08
54,77,130.9050824,21.18
54,78,131.9041535,26.89
54,79,132.9059107,0.0
54,80,133.9053945,10.44
54,81,134.907227,0.0
54,82,135.907219,8.87
54,83,136.911562,0.0
54,84,137.91395,0.0
54,85,138.918793,0.0
54,86,139.92164,0.0
54,87,140.92665,0.0
54,88,141.92971,0.0
54,89,142.93511,0.0
54,90,143.93851,0.0
54,91,144.94407,0.0
54,92,145.94775,0.0
54,93,146.95356,0.0
55,57,111.9503,0.0
55,58,112.94449,0.0
55,59,113.94145,0.0
55,60,114.93591,0.0
55,61,115.93337,0.0
55,62,116.92867,0.0
55,63,117.926559,0.0
55,64,118.922377,0.0
55,65,119.920677,0.0
55,66,120.917229,0.0
55,67,121.91611,0.0
55,68,122.912996,0.0
55,69,123.912258,0.0
55,70,124.909728,0.0
55,71,125.909452,0.0
55,72,126.907418,0.0
55,73,127.907749,0.0
55,74,128.906064,0.0
55,75,129.906709,0.0
55,76,130.905464,0.0
55,77,131.9064343,0.0
55,78,132.9054519,100.0
55,79,133.9067185,0.0
55,80,134.905977,0.0
55,81,135.9073116,0.0
55,82,136.9070895,0.0
55,83,137.911017,0.0
55,84,138.913364,0.0
55,85,139.917282,0.0
55,86,140.920046,0.0
55,87,141.924299,0.0
55,88,142.927352,0.0
55,89,143.932077,0.0
55,90,144.935526,0.0
55,91,145.94029,0.0
55,92,146.94416,0.0
55,93,147.94922,0.0
55,94,148.95293,0.0
55,95,149.95817,0.0
55,96,150.96219,0.0
56,58,113.95068,0.0
56,59,114.94737,0.0
56,60,115.94138,0.0
56,61,116.9385,0.0
56,62,117.93304,0.0
56,63,118.93066,0.0
56,64,119.92604,0.0
56,65,120.92405,0.0
56,66,121.9199,0.0
56,67,122.918781,0.0
56,68,123.915094,0.0
56,69,124.914473,0.0
56,70,125.91125,0.0
56,71,126.911094,0.0
56,72,127.908318,0.0
56,73,128.908679,0.0
56,74,129.9063208,0.106
56,75,130.906941,0.0
56,76,131.9050613,0.101
56,77,132.9060075,0.0
56,78,133.9045084,2.417
56,79,134.9056886,6.592
56,80,135.9045759,7.854
56,81,136.9058274,11.232
56,82,137.9052472,71.698
56,83,138.9088413,0.0
56,84,139.910605,0.0
56,85,140.914411,0.0
56,86,141.916453,0.0
56,87,142.920627,0.0
56,88,143.922953,0.0
56,89,144.92763,0.0
56,90,145.93022,0.0
56,91,146.93495,0.0
56,92,147.93772,0.0
56,93,148.94258,0.0
56,94,149.94568,0.0
56,95,150.95081,0.0
56,96,151.95427,0.0
56,97,152.95961,0.0
57,60,116.95007,0.0
57,61,117.94673,0.0
57,62,118.94099,0.0
57,63,119.93807,0.0
57,64,120.93301,0.0
57,65,121.93071,0.0
57,66,122.92624,0.0
57,67,123.92457,0.0
57,68,124.920816,0.0
57,69,125.91951,0.0
57,70,126.916375,0.0
57,71,127.91559,0.0
57,72,128.912693,0.0
57,73,129.912369,0.0
57,74,130.91007,0.0
57,75,131.9101,0.0
57,76,132.90822,0.0
57,77,133.908514,0.0
57,78,134.906977,0.0
57,79,135.90764,0.0
57,80,136.906494,0.0
57,81,137.907112,0.09
57,82,138.9063533,99.91
57,83,139.9094776,0.0
57,84,140.910962,0.0
57,85,141.914079,0.0
57,86,142.916063,0.0
57,87,143.9196,0.0
57,88,144.92165,0.0
57,89,145.92579,0.0
57,90,146.92824,0.0
57,91,147.93223,0.0
57,92,148.93473,0.0
57,93,149.93877,0.0
57,94,150.94172,0.0
57,95,151.94625,0.0
57,96,152.94962,0.0
57,97,153.9545,0.0
57,98,154.95835,0.0
58,61,118.95276,0.0
58,62,119.94664,0.0
58,63,120.94342,0.0
58,64,121.93791,0.0
58,65,122.9354,0.0
58,66,123.93041,0.0
58,67,124.92844,0.0
58,68,125.92397,0.0
58,69,126.92273,0.0
58,70,127.91891,0.0
58,71,128.9181,0.0
58,72,129.91474,0.0
58,73,130.91442,0.0
58,74,131.91146,0.0
58,75,132.911515,0.0
58,76,133.908925,0.0
58,77,134.909151,0.0
58,78,135.907172,0.185
58,79,136.907806,0.0
58,80,137.905991,0.251
58,81,138.906653,0.0
58,82,139.9054387,88.45
58,83,140.9082763,0.0
58,84,141.909244,11.114
58,85,142.912386,0.0
58,86,143.913647,0.0
58,87,144.91723,0.0
58,88,145.91876,0.0
58,89,146.92267,0.0
58,90,147.92443,0.0
58,91,148.9284,0.0
58,92,149.93041,0.0
58,93,150.93398,0.0
58,94,151.93654,0.0
58,95,152.94058,0.0
58,96,153.94342,0.0
58,97,154.94804,0.0
58,98,155.95126,0.0
58,99,156.95634,0.0
59,62,120.95536,0.0
59,63,121.95181,0.0
59,64,122.94596,0.0
59,65,123.94296,0.0
59,66,124.93783,0.0
59,67,125.93531,0.0
59,68,126.93083,0.0
59,69,127.92879,0.0
59,70,128.9251,0.0
59,71,129.92359,0.0
59,72,130.92026,0.0
59,73,131.91926,0.0
59,74,132.916331,0.0
59,75,133.91571,0.0
59,76,134.913112,0.0
59,77,135.912692,0.0
59,78,136.910705,0.0
59,79,137.910755,0.0
59,80,138.908938,0.0
59,81,139.909076,0.0
59,82,140.9076528,100.0
59,83,141.9100448,0.0
59,84,142.9108169,0.0
59,85,143.913305,0.0
59,86,144.914512,0.0
59,87,145.91764,0.0
59,88,146.918996,0.0
59,89,147.922135,0.0
59,90,148.92372,0.0
59,91,149.926673,0.0
59,92,150.928319,0.0
59,93,151.9315,0.0
59,94,152.93384,0.0
59,95,153.93752,0.0
59,96,154.94012,0.0
59,97,155.94427,0.0
59,98,156.94743,0.0
59,99,157.95198,0.0
59,100,158.9555,0.0
60,64,123.95223,0.0
60,65,124.94888,0.0
60,66,125.94322,0.0
60,67,126.9405,0.0
60,68,127.93539,0.0
60,69,128.93319,0.0
60,70,129.92851,0.0
60,71,130.92725,0.0
60,72,131.923321,0.0
60,73,132.92235,0.0
60,74,133.91879,0.0
60,75,134.918181,0.0
60,76,135.914976,0.0
60,77,136.914567,0.0
60,78,137.91195,0.0
60,79,138.911978,0.0
60,80,139.90955,0.0
60,81,140.90961,0.0
60,82,141.9077233,27.2
60,83,142.9098143,12.2
60,84,143.9100873,23.8
60,85,144.9125736,8.3
60,86,145.9131169,17.2
60,87,146.9161004,0.0
60,88,147.916893,5.7
60,89,148.920149,0.0
60,90,149.920891,5.6
60,91,150.923829,0.0
60,92,151.924682,0.0
60,93,152.927698,0.0
60,94,153.92948,0.0
60,95,154.93293,0.0
60,96,155.93502,0.0
60,97,156.93903,0.0
60,98,157.9416,0.0
60,99,158.94609,0.0
60,100,159.94909,0.0
60,101,160.95388,0.0
61,65,125.95752,0.0
61,66,126.95163,0.0
61,67,127.94842,0.0
61,68,128.94316,0.0
61,69,129.94045,0.0
61,70,130.93587,0.0
61,71,131.93375,0.0
61,72,132.92978,0.0
61,73,133.92835,0.0
61,74,134.92488,0.0
61,75,135.92357,0.0
61,76,136.920479,0.0
61,77,137.919548,0.0
61,78,138.916804,0.0
61,79,139.91604,0.0
61,80,140.913555,0.0
61,81,141.912874,0.0
61,82,142.910933,0.0
61,83,143.912591,0.0
61,84,144.912749,0.0
61,85,145.914696,0.0
61,86,146.9151385,0.0
61,87,147.917475,0.0
61,88,148.918334,0.0
61,89,149.920984,0.0
61,90,150.921207,0.0
61,91,151.923497,0.0
61,92,152.924117,0.0
61,93,153.92646,0.0
61,94,154.9281,0.0
61,95,155.93106,0.0
61,96,156.93304,0.0
61,97,157.93656,0.0
61,98,158.93897,0.0
61,99,159.94299,0.0
61,100,160.94586,0.0
61,101,161.95029,0.0
61,102,162.95368,0.0
62,66,127.95808,0.0
62,67,128.95464,0.0
62,68,129.94892,0.0
62,69,130.94611,0.0
62,70,131.94069,0.0
62,71,132.93867,0.0
62,72,133.93397,0.0
62,73,134.93252,0.0
62,74,135.928276,0.0
62,75,136.92697,0.0
62,76,137.923244,0.0
62,77,138.922297,0.0
62,78,139.918995,0.0
62,79,140.918476,0.0
62,80,141.915198,0.0
62,81,142.914628,0.0
62,82,143.911999,3.07
62,83,144.91341,0.0
62,84,145.913041,0.0
62,85,146.9148979,14.99
62,86,147.9148227,11.24
62,87,148.9171847,13.82
62,88,149.9172755,7.38
62,89,150.9199324,0.0
62,90,151.9197324,26.75
62,91,152.9220974,0.0
62,92,153.9222093,22.75
62,93,154.9246402,0.0
62,94,155.925528,0.0
62,95,156.92836,0.0
62,96,157.92999,0.0
62,97,158.93321,0.0
62,98,159.93514,0.0
62,99,160.93883,0.0
62,100,161.94122,0.0
62,101,162.94536,0.0
62,102,163.94828,0.0
62,103,164.95298,0.0
63,67,129.96357,0.0
63,68,130.95775,0.0
63,69,131.95437,0.0
63,70,132.94924,0.0
63,71,133.94651,0.0
63,72,134.94182,0.0
63,73,135.9396,0.0
63,74,136.93557,0.0
63,75,137.93371,0.0
63,76,138.929792,0.0
63,77,139.92809,0.0
63,78,140.924931,0.0
63,79,141.92343,0.0
63,80,142.920298,0.0
63,81,143.918817,0.0
63,82,144.916265,0.0
63,83,145.917206,0.0
63,84,146.916746,0.0
63,85,147.918086,0.0
63,86,148.917931,0.0
63,87,149.919702,0.0
63,88,150.9198502,47.81
63,89,151.9217445,0.0
63,90,152.9212303,52.19
63,91,153.9229792,0.0
63,92,154.9228933,0.0
63,93,155.924752,0.0
63,94,156.925424,0.0
63,95,157.92785,0.0
63,96,158.929089,0.0
63,97,159.93197,0.0
63,98,160.93368,0.0
63,99,161.93704,0.0
63,100,162.93921,0.0
63,101,163.94299,0.0
63,102,164.94572,0.0
63,103,165.94997,0.0
63,104,166.95321,0.0
64,70,133.95537,0.0
64,71,134.95257,0.0
64,72,135.94734,0.0
64,73,136.94502,0.0
64,74,137.94012,0.0
64,75,138.93824,0.0
64,76,139.93367,0.0
64,77,140.932126,0.0
64,78,141.92812,0.0
64,79,142.92675,0.0
64,80,143.92296,0.0
64,81,144.921709,0.0
64,82,145.918311,0.0
64,83,146.919094,0.0
64,84,147.918115,0.0
64,85,148.919341,0.0
64,86,149.918659,0.0
64,87,150.920348,0.0
64,88,151.919791,0.2
64,89,152.9217495,0.0
64,90,153.9208656,2.18
64,91,154.922622,14.8
64,92,155.9221227,20.47
64,93,156.9239601,15.65
64,94,157.9241039,24.84
64,95,158.9263887,0.0
64,96,159.9270541,21.86
64,97,160.9296692,0.0
64,98,161.930985,0.0
64,99,162.93399,0.0
64,100,163.93586,0.0
64,101,164.93938,0.0
64,102,165.9416,0.0
64,103,166.94557,0.0
64,104,167.94836,0.0
64,105,168.95287,0.0
65,71,135.96138,0.0
65,72,136.95598,0.0
65,73,137.95316,0.0
65,74,138.94829,0.0
65,75,139.94581,0.0
65,76,140.94145,0.0
65,77,141.93874,0.0
65,78,142.93512,0.0
65,79,143.93305,0.0
65,80,144.92927,0.0
65,81,145.92725,0.0
65,82,146.924045,0.0
65,83,147.924272,0.0
65,84,148.923246,0.0
65,85,149.92366,0.0
65,86,150.923103,0.0
65,87,151.92407,0.0
65,88,152.923435,0.0
65,89,153.92468,0.0
65,90,154.923505,0.0
65,91,155.924747,0.0
65,92,156.9240246,0.0
65,93,157.9254131,0.0
65,94,158.9253468,100.0
65,95,159.9271676,0.0
65,96,160.9275699,0.0
65,97,161.92949,0.0
65,98,162.930648,0.0
65,99,163.93335,0.0
65,100,164.93488,0.0
65,101,165.93799,0.0
65,102,166.94005,0.0
65,103,167.94364,0.0
65,104,168.94622,0.0
65,105,169.95025,0.0
65,106,170.9533,0.0
66,72,137.96249,0.0
66,73,138.95954,0.0
66,74,139.95401,0.0
66,75,140.95135,0.0
66,76,141.94637,0.0
66,77,142.94383,0.0
66,78,143.93925,0.0
66,79,144.93743,0.0
66,80,145.932845,0.0
66,81,146.931092,0.0
66,82,147.92715,0.0
66,83,148.927305,0.0
66,84,149.925585,0.0
66,85,150.926185,0.0
66,86,151.924718,0.0
66,87,152.925765,0.0
66,88,153.924424,0.0
66,89,154.925754,0.0
66,90,155.924283,0.06
66,91,156.925466,0.0
66,92,157.924409,0.1
66,93,158.9257392,0.0
66,94,159.9251975,2.34
66,95,160.9269334,18.91
66,96,161.9267984,25.51
66,97,162.9287312,24.9
66,98,163.9291748,28.18
66,99,164.9317033,0.0
66,100,165.9328067,0.0
66,101,166.93566,0.0
66,102,167.93713,0.0
66,103,168.94031,0.0
66,104,169.94239,0.0
66,105,170.9462,0.0
66,106,171.94876,0.0
66,107,172.953,0.0
67,73,139.96854,0.0
67,74,140.9631,0.0
67,75,141.95977,0.0
67,76,142.95461,0.0
67,77,143.95148,0.0
67,78,144.9472,0.0
67,79,145.94464,0.0
67,80,146.94006,0.0
67,81,147.93772,0.0
67,82,148.933775,0.0
67,83,149.933496,0.0
67,84,150.931688,0.0
67,85,151.931714,0.0
67,86,152.930199,0.0
67,87,153.930602,0.0
67,88,154.929103,0.0
67,89,155.92984,0.0
67,90,156.928256,0.0
67,91,157.928941,0.0
67,92,158.927712,0.0
67,93,159.928729,0.0
67,94,160.927855,0.0
67,95,161.929096,0.0
67,96,162.9287339,0.0
67,97,163.9302335,0.0
67,98,164.9303221,100.0
67,99,165.9322842,0.0
67,100,166.933133,0.0
67,101,167.93552,0.0
67,102,168.936872,0.0
67,103,169.93962,0.0
67,104,170.94147,0.0
67,105,171.94482,0.0
67,106,172.94729,0.0
67,107,173.95115,0.0
67,108,174.95405,0.0
68,75,142.96634,0.0
68,76,143.96038,0.0
68,77,144.95739,0.0
68,78,145.952,0.0
68,79,146.94949,0.0
68,80,147.94455,0.0
68,81,148.94231,0.0
68,82,149.937914,0.0
68,83,150.937449,0.0
68,84,151.93505,0.0
68,85,152.935063,0.0
68,86,153.932783,0.0
68,87,154.933209,0.0
68,88,155.931065,0.0
68,89,156.93192,0.0
68,90,157.929893,0.0
68,91,158.930684,0.0
68,92,159.929083,0.0
68,93,160.929995,0.0
68,94,161.928778,0.14
68,95,162.930033,0.0
68,96,163.9292,1.61
68,97,164.930726,0.0
68,98,165.9302931,33.61
68,99,166.9320482,22.93
68,100,167.9323702,26.78
68,101,168.9345904,0.0
68,102,169.9354643,14.93
68,103,170.9380298,0.0
68,104,171.939356,0.0
68,105,172.9424,0.0
68,106,173.94423,0.0
68,107,174.94777,0.0
68,108,175.95008,0.0
68,109,176.95405,0.0
69,76,144.97007,0.0
69,77,145.96643,0.0
69,78,146.96096,0.0
69,79,147.95784,0.0
69,80,148.95272,0.0
69,81,149.94996,0.0
69,82,150.945483,0.0
69,83,151.94442,0.0
69,84,152.942012,0.0
69,85,153.941568,0.0
69,86,154.939199,0.0
69,87,155.93898,0.0
69,88,156.93697,0.0
69,89,157.93698,0.0
69,90,158.93498,0.0
69,91,159.93526,0.0
69,92,160.93355,0.0
69,93,161.933995,0.0
69,94,162.932651,0.0
69,95,163.93356,0.0
69,96,164.932435,0.0
69,97,165.933554,0.0
69,98,166.9328516,0.0
69,99,167.934173,0.0
69,100,168.9342133,100.0
69,101,169.9358014,0.0
69,102,170.9364294,0.0
69,103,171.9384,0.0
69,104,172.939604,0.0
69,105,173.94217,0.0
69,106,174.94384,0.0
69,107,175.94699,0.0
69,108,176.94904,0.0
69,109,177.95264,0.0
69,110,178.95534,0.0
70,78,147.96742,0.0
70,79,148.96404,0.0
70,80,149.95842,0.0
70,81,150.9554,0.0
70,82,151.95029,0.0
70,83,152.94948,0.0
70,84,153.946394,0.0
70,85,154.945782,0.0
70,86,155.942818,0.0
70,87,156.942628,0.0
70,88,157.939866,0.0
70,89,158.94005,0.0
70,90,159.937552,0.0
70,91,160.937902,0.0
70,92,161.935768,0.0
70,93,162.936334,0.0
70,94,163.934489,0.0
70,95,164.93528,0.0
70,96,165.933882,0.0
70,97,166.93495,0.0
70,98,167.933897,0.13
70,99,168.93519,0.0
70,100,169.9347618,3.04
70,101,170.9363258,14.28
70,102,171.9363815,21.83
70,103,172.9382108,16.13
70,104,173.9388621,31.83
70,105,174.9412765,0.0
70,106,175.9425717,12.76
70,107,176.9452608,0.0
70,108,177.946647,0.0
70,109,178.95017,0.0
70,110,179.95233,0.0
70,111,180.95615,0.0
71,79,149.97323,0.0
71,80,150.96758,0.0
71,81,151.96412,0.0
71,82,152.95877,0.0
71,83,153.95752,0.0
71,84,154.954316,0.0
71,85,155.95303,0.0
71,86,156.950098,0.0
71,87,157.949313,0.0
71,88,158.94663,0.0
71,89,159.94603,0.0
71,90,160.94357,0.0
71,91,161.94328,0.0
71,92,162.94118,0.0
71,93,163.94134,0.0
71,94,164.939407,0.0
71,95,165.93986,0.0
71,96,166.93827,0.0
71,97,167.93874,0.0
71,98,168.937651,0.0
71,99,169.938475,0.0
71,100,170.9379131,0.0
71,101,171.939086,0.0
71,102,172.9389306,0.0
71,103,173.9403375,0.0
71,104,174.9407718,97.41
71,105,175.9426863,2.59
71,106,176.9437581,0.0
71,107,177.945955,0.0
71,108,178.947327,0.0
71,109,179.94988,0.0
71,110,180.95197,0.0
71,111,181.95504,0.0
71,112,182.95757,0.0
71,113,183.96091,0.0
72,81,152.97069,0.0
72,82,153.96486,0.0
72,83,154.96339,0.0
72,84,155.95936,0.0
72,85,156.9584,0.0
72,86,157.954799,0.0
72,87,158.953995,0.0
72,88,159.950684,0.0
72,89,160.950275,0.0
72,90,161.94721,0.0
72,91,162.94709,0.0
72,92,163.944367,0.0
72,93,164.94457,0.0
72,94,165.94218,0.0
72,95,166.9426,0.0
72,96,167.94057,0.0
72,97,168.94126,0.0
72,98,169.93961,0.0
72,99,170.94049,0.0
72,100,171.939448,0.0
72,101,172.94051,0.0
72,102,173.940046,0.16
72,103,174.941509,0.0
72,104,175.9414086,5.26
72,105,176.9432207,18.6
72,106,177.9436988,27.28
72,107,178.9458161,13.62
72,108,179.94655,35.08
72,109,180.9491012,0.0
72,110,181.950554,0.0
72,111,182.95353,0.0
72,112,183.95545,0.0
72,113,184.95882,0.0
72,114,185.96089,0.0
72,115,186.96459,0.0
72,116,187.96685,0.0
73,82,154.97459,0.0
73,83,155.9723,0.0
73,84,156.96819,0.0
73,85,157.9667,0.0
73,86,158.963018,0.0
73,87,159.96149,0.0
73,88,160.95842,0.0
73,89,161.95729,0.0
73,90,162.95433,0.0
73,91,163.95353,0.0
73,92,164.950773,0.0
73,93,165.95051,0.0
73,94,166.94809,0.0
73,95,167.94805,0.0
73,96,168.94601,0.0
73,97,169.94618,0.0
73,98,170.94448,0.0
73,99,171.9449,0.0
73,100,172.94375,0.0
73,101,173.94445,0.0
73,102,174.94374,0.0
73,103,175.94486,0.0
73,104,176.944472,0.0
73,105,177.945778,0.0
73,106,178.9459295,0.0
73,107,179.9474648,0.012
73,108,180.9479958,99.988
73,109,181.9501518,0.0
73,110,182.9513726,0.0
73,111,183.954008,0.0
73,112,184.955559,0.0
73,113,185.95855,0.0
73,114,186.96053,0.0
73,115,187.9637,0.0
73,116,188.96583,0.0
73,117,189.96923,0.0
74,84,157.97456,0.0
74,85,158.97292,0.0
74,86,159.96848,0.0
74,87,160.96736,0.0
74,88,161.963497,0.0
74,89,162.96252,0.0
74,90,163.958954,0.0
74,91,164.95828,0.0
74,92,165.955027,0.0
74,93,166.954816,0.0
74,94,167.951808,0.0
74,95,168.951779,0.0
74,96,169.949228,0.0
74,97,170.94945,0.0
74,98,171.94729,0.0
74,99,172.94769,0.0
74,100,173.94608,0.0
74,101,174.94672,0.0
74,102,175.94563,0.0
74,103,176.94664,0.0
74,104,177.945876,0.0
74,105,178.94707,0.0
74,106,179.946704,0.12
74,107,180.948197,0.0
74,108,181.9482042,26.5
74,109,182.950223,14.31
74,110,183.9509312,30.64
74,111,184.9534193,0.0
74,112,185.9543641,28.43
74,113,186.9571605,0.0
74,114,187.958489,0.0
74,115,188.96191,0.0
74,116,189.96318,0.0
74,117,190.9666,0.0
74,118,191.96817,0.0
75,85,159.98212,0.0
75,86,160.97759,0.0
75,87,161.976,0.0
75,88,162.972081,0.0
75,89,163.97032,0.0
75,90,164.967089,0.0
75,91,165.96581,0.0
75,92,166.9626,0.0
75,93,167.96157,0.0
75,94,168.95879,0.0
75,95,169.95822,0.0
75,96,170.95572,0.0
75,97,171.95542,0.0
75,98,172.95324,0.0
75,99,173.95312,0.0
75,100,174.95138,0.0
75,101,175.95162,0.0
75,102,176.95033,0.0
75,103,177.95099,0.0
75,104,178.949988,0.0
75,105,179.950789,0.0
75,106,180.950068,0.0
75,107,181.95121,0.0
75,108,182.95082,0.0
75,109,183.952521,0.0
75,110,184.952955,37.4
75,111,185.9549861,0.0
75,112,186.9557531,62.6
75,113,187.9581144,0.0
75,114,188.959229,0.0
75,115,189.96182,0.0
75,116,190.963125,0.0
75,117,191.96596,0.0
75,118,192.96747,0.0
75,119,193.97042,0.0
76,86,161.98443,0.0
76,87,162.98269,0.0
76,88,163.97804,0.0
76,89,164.97676,0.0
76,90,165.972691,0.0
76,91,166.97155,0.0
76,92,167.967804,0.0
76,93,168.967019,0.0
76,94,169.963577,0.0
76,95,170.963185,0.0
76,96,171.960023,0.0
76,97,172.959808,0.0
76,98,173.957062,0.0
76,99,174.956946,0.0
76,100,175.95481,0.0
76,101,176.954965,0.0
76,102,177.953251,0.0
76,103,178.953816,0.0
76,104,179.952379,0.0
76,105,180.95324,0.0
76,106,181.95211,0.0
76,107,182.95313,0.0
76,108,183.9524891,0.02
76,109,184.9540423,0.0
76,110,185.9538382,1.59
76,111,186.9557505,1.96
76,112,187.9558382,13.24
76,113,188.9581475,16.15
76,114,189.958447,26.26
76,115,190.9609297,0.0
76,116,191.9614807,40.78
76,117,192.9641516,0.0
76,118,193.9651821,0.0
76,119,194.96813,0.0
76,120,195.96964,0.0
77,87,163.9922,0.0
77,88,164.98752,0.0
77,89,165.98582,0.0
77,90,166.981665,0.0
77,91,167.97988,0.0
77,92,168.976295,0.0
77,93,169.97497,0.0
77,94,170.97163,0.0
77,95,171.97046,0.0
77,96,172.967502,0.0
77,97,173.966861,0.0
77,98,174.964113,0.0
77,99,175.963649,0.0
77,100,176.961302,0.0
77,101,177.961082,0.0
77,102,178.959122,0.0
77,103,179.959229,0.0
77,104,180.957625,0.0
77,105,181.958076,0.0
77,106,182.956846,0.0
77,107,183.95748,0.0
77,108,184.9567,0.0
77,109,185.957946,0.0
77,110,186.957363,0.0
77,111,187.958853,0.0
77,112,188.958719,0.0
77,113,189.960546,0.0
77,114,190.960594,37.3
77,115,191.962605,0.0
77,116,192.9629264,62.7
77,117,193.9650784,0.0
77,118,194.9659796,0.0
77,119,195.9684,0.0
77,120,196.969653,0.0
77,121,197.97228,0.0
77,122,198.9738,0.0
78,88,165.99486,0.0
78,89,166.99298,0.0
78,90,167.98815,0.0
78,91,168.98672,0.0
78,92,169.982495,0.0
78,93,170.98124,0.0
78,94,171.977347,0.0
78,95,172.97644,0.0
78,96,173.972819,0.0
78,97,174.972421,0.0
78,98,175.968945,0.0
78,99,176.968469,0.0
78,100,177.965649,0.0
78,101,178.965363,0.0
78,102,179.963031,0.0
78,103,180.963097,0.0
78,104,181.961171,0.0
78,105,182.961597,0.0
78,106,183.959922,0.0
78,107,184.96062,0.0
78,108,185.959351,0.0
78,109,186.96059,0.0
78,110,187.959395,0.0
78,111,188.960834,0.0
78,112,189.959932,0.014
78,113,190.961677,0.0
78,114,191.961038,0.782
78,115,192.9629874,0.0
78,116,193.9626803,32.967
78,117,194.9647911,33.832
78,118,195.9649515,25.242
78,119,196.9673402,0.0
78,120,197.967893,7.163
78,121,198.970593,0.0
78,122,199.971441,0.0
78,123,200.97451,0.0
78,124,201.97574,0.0
79,90,168.99808,0.0
79,91,169.99612,0.0
79,92,170.991879,0.0
79,93,171.99004,0.0
79,94,172.986237,0.0
79,95,173.98476,0.0
79,96,174.98127,0.0
79,97,175.9801,0.0
79,98,176.976865,0.0
79,99,177.97603,0.0
79,100,178.973213,0.0
79,101,179.972521,0.0
79,102,180.970079,0.0
79,103,181.969618,0.0
79,104,182.967593,0.0
79,105,183.967452,0.0
79,106,184.965789,0.0
79,107,185.965953,0.0
79,108,186.964568,0.0
79,109,187.965324,0.0
79,110,188.963948,0.0
79,111,189.9647,0.0
79,112,190.9637,0.0
79,113,191.964813,0.0
79,114,192.96415,0.0
79,115,193.965365,0.0
79,116,194.9650346,0.0
79,117,195.96657,0.0
79,118,196.9665687,100.0
79,119,197.9682423,0.0
79,120,198.9687652,0.0
79,121,199.97073,0.0
79,122,200.971657,0.0
79,123,201.97381,0.0
79,124,202.975155,0.0
79,125,203.97772,0.0
79,126,204.97987,0.0
80,91,171.00376,0.0
80,92,171.99883,0.0
80,93,172.99724,0.0
80,94,173.992864,0.0
80,95,174.99142,0.0
80,96,175.987355,0.0
80,97,176.98628,0.0
80,98,177.982483,0.0
80,99,178.981834,0.0
80,100,179.978266,0.0
80,101,180.977819,0.0
80,102,181.97469,0.0
80,103,182.97445,0.0
80,104,183.971713,0.0
80,105,184.971899,0.0
80,106,185.969362,0.0
80,107,186.969814,0.0
80,108,187.967577,0.0
80,109,188.96819,0.0
80,110,189.966322,0.0
80,111,190.967157,0.0
80,112,191.965634,0.0
80,113,192.966665,0.0
80,114,193.965439,0.0
80,115,194.96672,0.0
80,116,195.965833,0.15
80,117,196.967213,0.0
80,118,197.966769,9.97
80,119,198.9682799,16.87
80,120,199.968326,23.1
80,121,200.9703023,13.18
80,122,201.970643,29.86
80,123,202.9728725,0.0
80,124,203.9734939,6.87
80,125,204.976073,0.0
80,126,205.977514,0.0
80,127,206.98259,0.0
80,128,207.98594,0.0
80,129,208.99104,0.0
80,130,209.99451,0.0
81,95,176.00059,0.0
81,96,176.996427,0.0
81,97,177.9949,0.0
81,98,178.99109,0.0
81,99,179.98991,0.0
81,100,180.986257,0.0
81,101,181.98567,0.0
81,102,182.982193,0.0
81,103,183.98187,0.0
81,104,184.97879,0.0
81,105,185.97833,0.0
81,106,186.975906,0.0
81,107,187.97601,0.0
81,108,188.973588,0.0
81,109,189.97388,0.0
81,110,190.971786,0.0
81,111,191.97223,0.0
81,112,192.97067,0.0
81,113,193.9712,0.0
81,114,194.969774,0.0
81,115,195.970481,0.0
81,116,196.969575,0.0
81,117,197.97048,0.0
81,118,198.96988,0.0
81,119,199.970963,0.0
81,120,200.970819,0.0
81,121,201.972106,0.0
81,122,202.9723442,29.524
81,123,203.9738635,0.0
81,124,204.9744275,70.476
81,125,205.9761103,0.0
81,126,206.977419,0.0
81,127,207.9820187,0.0
81,128,208.985359,0.0
81,129,209.990074,0.0
81,130,210.99348,0.0
81,131,211.99823,0.0
82,96,178.00383,0.0
82,97,179.00215,0.0
82,98,179.997918,0.0
82,99,180.99662,0.0
82,100,181.992672,0.0
82,101,182.99187,0.0
82,102,183.988142,0.0
82,103,184.98761,0.0
82,104,185.984239,0.0
82,105,186.983918,0.0
82,106,187.980874,0.0
82,107,188.98081,0.0
82,108,189.978082,0.0
82,109,190.97827,0.0
82,110,191.975785,0.0
82,111,192.97617,0.0
82,112,193.974012,0.0
82,113,194.974542,0.0
82,114,195.972774,0.0
82,115,196.973431,0.0
82,116,197.972034,0.0
82,117,198.972917,0.0
82,118,199.971827,0.0
82,119,200.972885,0.0
82,120,201.972159,0.0
82,121,202.973391,0.0
82,122,203.9730436,1.4
82,123,204.9744818,0.0
82,124,205.9744653,24.1
82,125,206.9758969,22.1
82,126,207.9766521,52.4
82,127,208.9810901,0.0
82,128,209.9841885,0.0
82,129,210.988737,0.0
82,130,211.9918975,0.0
82,131,212.996581,0.0
82,132,213.9998054,0.0
82,133,215.00481,0.0
83,101,184.00112,0.0
83,102,184.99763,0.0
83,103,185.9966,0.0
83,104,186.993158,0.0
83,105,187.99227,0.0
83,106,188.9892,0.0
83,107,189.9883,0.0
83,108,190.985786,0.0
83,109,191.98546,0.0
83,110,192.98296,0.0
83,111,193.98283,0.0
83,112,194.980651,0.0
83,113,195.980667,0.0
83,114,196.978864,0.0
83,115,197.97921,0.0
83,116,198.977672,0.0
83,117,199.978132,0.0
83,118,200.977009,0.0
83,119,201.977742,0.0
83,120,202.976876,0.0
83,121,203.977813,0.0
83,122,204.977389,0.0
83,123,205.978499,0.0
83,124,206.9784707,0.0
83,125,207.9797422,0.0
83,126,208.9803987,100.0
83,127,209.9841204,0.0
83,128,210.987269,0.0
83,129,211.9912857,0.0
83,130,212.994385,0.0
83,131,213.998712,0.0
83,132,215.00177,0.0
83,133,216.006306,0.0
83,134,217.00947,0.0
83,135,218.01432,0.0
84,104,187.999422,0.0
84,105,188.998481,0.0
84,106,189.995101,0.0
84,107,190.994574,0.0
84,108,191.991335,0.0
84,109,192.99103,0.0
84,110,193.988186,0.0
84,111,194.98811,0.0
84,112,195.985535,0.0
84,113,196.98566,0.0
84,114,197.983389,0.0
84,115,198.983666,0.0
84,116,199.981799,0.0
84,117,200.98226,0.0
84,118,201.980758,0.0
84,119,202.98142,0.0
84,120,203.980318,0.0
84,121,204.981203,0.0
84,122,205.980481,0.0
84,123,206.981593,0.0
84,124,207.9812457,0.0
84,125,208.9824304,0.0
84,126,209.9828737,0.0
84,127,210.9866532,0.0
84,128,211.988868,0.0
84,129,212.992857,0.0
84,130,213.9952014,0.0
84,131,214.99942,0.0
84,132,216.001915,0.0
84,133,217.006335,0.0
84,134,218.008973,0.0
84,135,219.01374,0.0
84,136,220.0166,0.0
85,108,192.99984,0.0
85,109,193.99873,0.0
85,110,194.996268,0.0
85,111,195.99579,0.0
85,112,196.99319,0.0
85,113,197.99284,0.0
85,114,198.99053,0.0
85,115,199.990351,0.0
85,116,200.988417,0.0
85,117,201.98863,0.0
85,118,202.986942,0.0
85,119,203.987251,0.0
85,120,204.986074,0.0
85,121,205.986667,0.0
85,122,206.985784,0.0
85,123,207.98659,0.0
85,124,208.986173,0.0
85,125,209.987148,0.0
85,126,210.9874963,0.0
85,127,211.990745,0.0
85,128,212.992937,0.0
85,129,213.996372,0.0
85,130,214.998653,0.0
85,131,216.002423,0.0
85,132,217.004719,0.0
85,133,218.008694,0.0
85,134,219.011162,0.0
85,135,220.01541,0.0
85,136,221.01805,0.0
85,137,222.02233,0.0
85,138,223.02519,0.0
86,109,195.00544,0.0
86,110,196.002115,0.0
86,111,197.00158,0.0
86,112,197.998679,0.0
86,113,198.99837,0.0
86,114,199.995699,0.0
86,115,200.99563,0.0
86,116,201.993263,0.0
86,117,202.993387,0.0
86,118,203.991429,0.0
86,119,204.99172,0.0
86,120,205.990214,0.0
86,121,206.990734,0.0
86,122,207.989642,0.0
86,123,208.990415,0.0
86,124,209.989696,0.0
86,125,210.990601,0.0
86,126,211.990704,0.0
86,127,212.993883,0.0
86,128,213.995363,0.0
86,129,214.998745,0.0
86,130,216.000274,0.0
86,131,217.003928,0.0
86,132,218.0056013,0.0
86,133,219.0094802,0.0
86,134,220.011394,0.0
86,135,221.015537,0.0
86,136,222.0175777,0.0
86,137,223.02179,0.0
86,138,224.02409,0.0
86,139,225.02844,0.0
86,140,226.03089,0.0
86,141,227.03541,0.0
86,142,228.03799,0.0
87,112,199.00726,0.0
87,113,200.00657,0.0
87,114,201.00386,0.0
87,115,202.00337,0.0
87,116,203.000925,0.0
87,117,204.000653,0.0
87,118,204.998594,0.0
87,119,205.99867,0.0
87,120,206.99695,0.0
87,121,207.99714,0.0
87,122,208.995954,0.0
87,123,209.996408,0.0
87,124,210.995537,0.0
87,125,211.996202,0.0
87,126,212.996189,0.0
87,127,213.998971,0.0
87,128,215.000341,0.0
87,129,216.003198,0.0
87,130,217.004632,0.0
87,131,218.007578,0.0
87,132,219.009252,0.0
87,133,220.012327,0.0
87,134,221.014255,0.0
87,135,222.017552,0.0
87,136,223.0197359,0.0
87,137,224.02325,0.0
87,138,225.02557,0.0
87,139,226.02939,0.0
87,140,227.03184,0.0
87,141,228.03573,0.0
87,142,229.03845,0.0
87,143,230.04251,0.0
87,144,231.04544,0.0
87,145,232.04977,0.0
88,114,202.00989,0.0
88,115,203.00927,0.0
88,116,204.0065,0.0
88,117,205.00627,0.0
88,118,206.003827,0.0
88,119,207.0038,0.0
88,120,208.00184,0.0
88,121,209.00199,0.0
88,122,210.000495,0.0
88,123,211.000898,0.0
88,124,211.999794,0.0
88,125,213.000384,0.0
88,126,214.000108,0.0
88,127,215.00272,0.0
88,128,216.003533,0.0
88,129,217.00632,0.0
88,130,218.00714,0.0
88,131,219.010085,0.0
88,132,220.011028,0.0
88,133,221.013917,0.0
88,134,222.015375,0.0
88,135,223.0185022,0.0
88,136,224.0202118,0.0
88,137,225.023612,0.0
88,138,226.0254098,0.0
88,139,227.0291778,0.0
88,140,228.0310703,0.0
88,141,229.034958,0.0
88,142,230.037056,0.0
88,143,231.04122,0.0
88,144,232.04364,0.0
88,145,233.04806,0.0
88,146,234.0507,0.0
89,117,206.0145,0.0
89,118,207.01195,0.0
89,119,208.01155,0.0
89,120,209.00949,0.0
89,121,210.00944,0.0
89,122,211.00773,0.0
89,123,212.00781,0.0
89,124,213.00661,0.0
89,125,214.006902,0.0
89,126,215.006454,0.0
89,127,216.00872,0.0
89,128,217.009347,0.0
89,129,218.01164,0.0
89,130,219.01242,0.0
89,131,220.014763,0.0
89,132,221.01559,0.0
89,133,222.017844,0.0
89,134,223.019137,0.0
89,135,224.021723,0.0
89,136,225.02323,0.0
89,137,226.026098,0.0
89,138,227.0277521,0.0
89,139,228.0310211,0.0
89,140,229.03302,0.0
89,141,230.03629,0.0
89,142,231.03856,0.0
89,143,232.04203,0.0
89,144,233.04455,0.0
89,145,234.04842,0.0
89,146,235.05123,0.0
89,147,236.0553,0.0
90,119,209.01772,0.0
90,120,210.015075,0.0
90,121,211.01493,0.0
90,122,212.01298,0.0
90,123,213.01301,0.0
90,124,214.0115,0.0
90,125,215.01173,0.0
90,126,216.011062,0.0
90,127,217.013114,0.0
90,128,218.013284,0.0
90,129,219.01554,0.0
90,130,220.015748,0.0
90,131,221.018184,0.0
90,132,222.018468,0.0
90,133,223.020811,0.0
90,134,224.021467,0.0
90,135,225.023951,0.0
90,136,226.024903,0.0
90,137,227.0277041,0.0
90,138,228.0287411,0.0
90,139,229.031762,0.0
90,140,230.0331338,0.0
90,141,231.0363043,0.0
90,142,232.0380553,100.0
90,143,233.0415818,0.0
90,144,234.043601,0.0
90,145,235.04751,0.0
90,146,236.04987,0.0
90,147,237.05389,0.0
90,148,238.0565,0.0
91,121,212.0232,0.0
91,122,213.02111,0.0
91,123,214.02092,0.0
91,124,215.01919,0.0
91,125,216.01911,0.0
91,126,217.01832,0.0
91,127,218.020042,0.0
91,128,219.01988,0.0
91,129,220.02188,0.0
91,130,221.02188,0.0
91,131,222.02374,0.0
91,132,223.02396,0.0
91,133,224.025626,0.0
91,134,225.02613,0.0
91,135,226.027948,0.0
91,136,227.028805,0.0
91,137,228.031051,0.0
91,138,229.0320968,0.0
91,139,230.034541,0.0
91,140,231.035884,100.0
91,141,232.038592,0.0
91,142,233.0402473,0.0
91,143,234.043308,0.0
91,144,235.04544,0.0
91,145,236.04868,0.0
91,146,237.05115,0.0
91,147,238.0545,0.0
91,148,239.05726,0.0
91,149,240.06098,0.0
92,125,217.02437,0.0
92,126,218.02354,0.0
92,127,219.02492,0.0
92,128,220.02472,0.0
92,129,221.0264,0.0
92,130,222.02609,0.0
92,131,223.02774,0.0
92,132,224.027605,0.0
92,133,225.029391,0.0
92,134,226.029339,0.0
92,135,227.031156,0.0
92,136,228.031374,0.0
92,137,229.033506,0.0
92,138,230.03394,0.0
92,139,231.036294,0.0
92,140,232.0371562,0.0
92,141,233.0396352,0.0
92,142,234.0409521,0.0055
92,143,235.0439299,0.72
92,144,236.045568,0.0
92,145,237.0487302,0.0
92,146,238.0507882,99.2745
92,147,239.0542933,0.0
92,148,240.056592,0.0
92,149,241.06033,0.0
92,150,242.06293,0.0
93,132,225.03391,0.0
93,133,226.03515,0.0
93,134,227.03496,0.0
93,135,228.03618,0.0
93,136,229.03626,0.0
93,137,230.03783,0.0
93,138,231.03825,0.0
93,139,232.04011,0.0
93,140,233.04074,0.0
93,141,234.042895,0.0
93,142,235.0440633,0.0
93,143,236.04657,0.0
93,144,237.0481734,0.0
93,145,238.0509464,0.0
93,146,239.052939,0.0
93,147,240.056162,0.0
93,148,241.05825,0.0
93,149,242.06164,0.0
93,150,243.06428,0.0
93,151,244.06785,0.0
94,134,228.03874,0.0
94,135,229.04015,0.0
94,136,230.03965,0.0
94,137,231.041101,0.0
94,138,232.041187,0.0
94,139,233.043,0.0
94,140,234.043317,0.0
94,141,235.045286,0.0
94,142,236.046058,0.0
94,143,237.0484097,0.0
94,144,238.0495599,0.0
94,145,239.0521634,0.0
94,146,240.0538135,0.0
94,147,241.0568515,0.0
94,148,242.0587426,0.0
94,149,243.062003,0.0
94,150,244.064204,0.0
94,151,245.067747,0.0
94,152,246.070205,0.0
94,153,247.07407,0.0
95,136,231.04556,0.0
95,137,232.04659,0.0
95,138,233.04635,0.0
95,139,234.04781,0.0
95,140,235.04795,0.0
95,141,236.04958,0.0
95,142,237.05,0.0
95,143,238.05198,0.0
95,144,239.0530245,0.0
95,145,240.0553,0.0
95,146,241.0568291,0.0
95,147,242.0595492,0.0
95,148,243.0613811,0.0
95,149,244.0642848,0.0
95,150,245.066452,0.0
95,151,246.069775,0.0
95,152,247.07209,0.0
95,153,248.07575,0.0
95,154,249.07848,0.0
96,137,233.05077,0.0
96,138,234.05016,0.0
96,139,235.05143,0.0
96,140,236.05141,0.0
96,141,237.0529,0.0
96,142,238.05303,0.0
96,143,239.05496,0.0
96,144,240.0555295,0.0
96,145,241.057653,0.0
96,146,242.0588358,0.0
96,147,243.0613891,0.0
96,148,244.0627526,0.0
96,149,245.0654912,0.0
96,150,246.0672237,0.0
96,151,247.070354,0.0
96,152,248.072349,0.0
96,153,249.075953,0.0
96,154,250.078357,0.0
96,155,251.082285,0.0
96,156,252.08487,0.0
97,138,235.05658,0.0
97,139,236.05733,0.0
97,140,237.057,0.0
97,141,238.05828,0.0
97,142,239.05828,0.0
97,143,240.05976,0.0
97,144,241.06023,0.0
97,145,242.06198,0.0
97,146,243.063008,0.0
97,147,244.065181,0.0
97,148,245.0663616,0.0
97,149,246.06867,0.0
97,150,247.070307,0.0
97,151,248.07309,0.0
97,152,249.0749867,0.0
97,153,250.078317,0.0
97,154,251.08076,0.0
97,155,252.08431,0.0
97,156,253.08688,0.0
97,157,254.0906,0.0
98,139,237.06207,0.0
98,140,238.06141,0.0
98,141,239.06242,0.0
98,142,240.0623,0.0
98,143,241.06373,0.0
98,144,242.0637,0.0
98,145,243.06543,0.0
98,146,244.066001,0.0
98,147,245.068049,0.0
98,148,246.0688053,0.0
98,149,247.071001,0.0
98,150,248.072185,0.0
98,151,249.0748535,0.0
98,152,250.0764061,0.0
98,153,251.079587,0.0
98,154,252.081626,0.0
98,155,253.085133,0.0
98,156,254.087323,0.0
98,157,255.09105,0.0
98,158,256.09344,0.0
99,141,240.06892,0.0
99,142,241.06854,0.0
99,143,242.06975,0.0
99,144,243.06955,0.0
99,145,244.07088,0.0
99,146,245.07132,0.0
99,147,246.0729,0.0
99,148,247.07366,0.0
99,149,248.07547,0.0
99,150,249.07641,0.0
99,151,250.07861,0.0
99,152,251.079992,0.0
99,153,252.08298,0.0
99,154,253.0848247,0.0
99,155,254.088022,0.0
99,156,255.090273,0.0
99,157,256.0936,0.0
99,158,257.09598,0.0
99,159,258.09952,0.0
100,142,242.07343,0.0
100,143,243.07435,0.0
100,144,244.07408,0.0
100,145,245.07539,0.0
100,146,246.0753,0.0
100,147,247.07685,0.0
100,148,248.077195,0.0
100,149,249.07903,0.0
100,150,250.079521,0.0
100,151,251.081575,0.0
100,152,252.082467,0.0
100,153,253.085185,0.0
100,154,254.0868542,0.0
100,155,255.089962,0.0
100,156,256.091773,0.0
100,157,257.095105,0.0
100,158,258.09708,0.0
100,159,259.1006,0.0
100,160,260.10268,0.0
101,144,245.08083,0.0
101,145,246.08189,0.0
101,146,247.08164,0.0
101,147,248.08282,0.0
101,148,249.08301,0.0
101,149,250.08442,0.0
101,150,251.08484,0.0
101,151,252.08656,0.0
101,152,253.08728,0.0
101,153,254.08966,0.0
101,154,255.091083,0.0
101,155,256.09406,0.0
101,156,257.095541,0.0
101,157,258.098431,0.0
101,158,259.10051,0.0
101,159,260.10365,0.0
101,160,261.10572,0.0
101,161,262.10887,0.0
102,146,248.0866,0.0
102,147,249.08783,0.0
102,148,250.08751,0.0
102,149,251.08901,0.0
102,150,252.088977,0.0
102,151,253.09068,0.0
102,152,254.090955,0.0
102,153,255.093241,0.0
102,154,256.094283,0.0
102,155,257.096877,0.0
102,156,258.09821,0.0
102,157,259.10103,0.0
102,158,260.10264,0.0
102,159,261.10575,0.0
102,160,262.1073,0.0
102,161,263.11055,0.0
102,162,264.11235,0.0
103,148,251.09436,0.0
103,149,252.09537,0.0
103,150,253.09521,0.0
103,151,254.09645,0.0
103,152,255.09668,0.0
103,153,256.09863,0.0
103,154,257.09956,0.0
103,155,258.10181,0.0
103,156,259.1029,0.0
103,157,260.1055,0.0
103,158,261.10688,0.0
103,159,262.10963,0.0
103,160,263.11129,0.0
103,161,264.11404,0.0
103,162,265.11584,0.0
103,163,266.11931,0.0
104,149,253.10069,0.0
104,150,254.10018,0.0
104,151,255.10134,0.0
104,152,256.101166,0.0
104,153,257.10299,0.0
104,154,258.10349,0.0
104,155,259.10564,0.0
104,156,260.10644,0.0
104,157,261.10877,0.0
104,158,262.10993,0.0
104,159,263.11255,0.0
104,160,264.11399,0.0
104,161,265.1167,0.0
104,162,266.11796,0.0
104,163,267.12153,0.0
104,164,268.12364,0.0
110,157,267.14434,0.0
110,158,268.1438,0.0
110,159,269.14512,0.0
110,160,270.14472,0.0
110,161,271.14606,0.0
110,162,272.14632,0.0
110,163,273.14886,0.0
110,164,274.14949,0.0
110,165,275.15218,0.0
110,166,276.15303,0.0
110,167,277.15565,0.0
110,168,278.15647,0.0
110,169,279.15886,0.0
110,170,280.1598,0.0
110,171,281.16206,0.0
111,161,272.15327,0.0
111,162,273.15313,0.0
111,163,274.15525,0.0
111,164,275.15594,0.0
111,165,276.15833,0.0
111,166,277.15907,0.0
111,167,278.16149,0.0
111,168,279.16272,0.0
111,169,280.16514,0.0
111,170,281.16636,0.0
111,171,282.16912,0.0
111,172,283.17054,0.0
112,164,276.16141,0.0
112,165,277.16364,0.0
112,166,278.16416,0.0
112,167,279.16654,0.0
112,168,280.16715,0.0
112,169,281.16975,0.0
112,170,282.1705,0.0
112,171,283.17327,0.0
112,172,284.17416,0.0
112,173,285.17712,0.0
113,165,278.17058,0.0
113,166,279.17095,0.0
113,167,280.17293,0.0
113,168,281.17348,0.0
113,169,282.17567,0.0
113,170,283.17657,0.0
113,171,284.17873,0.0
113,172,285.17973,0.0
113,173,286.18221,0.0
113,174,287.18339,0.0
114,171,285.18364,0.0
114,172,286.18423,0.0
114,173,287.18678,0.0
114,174,288.18757,0.0
114,175,289.19042,0.0
115,172,287.1907,0.0
115,173,288.19274,0.0
115,174,289.19363,0.0
115,175,290.19598,0.0
115,176,291.19707,0.0
116,173,289.19816,0.0
116,174,290.19864,0.0
116,175,291.20108,0.0
116,176,292.20174,0.0
116,177,293.20449,0.0
117,174,291.20553,0.0
117,175,292.20746,0.0
117,176,293.20824,0.0
117,177,294.21046,0.0
118,175,293.21356,0.0
118,176,294.21392,0.0
118,177,295.21624,0.0
```

<!-- END NICEIL_LEGACY_NUCLIDES.md -->
