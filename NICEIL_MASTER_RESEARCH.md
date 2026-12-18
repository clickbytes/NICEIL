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


## Material Time checkpoint MT-2026-12-18

**Status: exploratory research and handoff, not a promoted empirical claim.** Source snapshot: [STO @ 9e19539](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/9e1953938ad36d70dc777232de540513f7872fb1); [live programme index](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time.md).

| Shared finding | Evidence and limitation |
| --- | --- |
| Differential-clock contrast K | [40/40 synthetic checks](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/pilot-results.md); a physical channel offset and uncalibrated differential gain are indistinguishable. A common time factor cancels from K. |
| Branching rates | [Synthetic mixed-state example](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/branching-results.md), K≈1.0153 under the SR null due to selection/loss; single-state hazard assumptions matter. |
| Collider acceptance | [80 million generated synthetic events](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/collider-results.md); matched correction recovered injected effects in the specified toy model; real detector performance is not inferred. |
| NA62 and alternatives | [Kaon screen](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/kaon-anomaly-screen.md), [LEP/LHCb data plan](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/particle-scale-data.md); no event-level data acquired or new anomaly established. |
| Scale extension | [Clock design](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/scale-and-clock-design.md), [moving OH− molecules](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/molecular-beams.md); internal-state rates measured, but unmatched boost/conditions and insufficient precision. |

All four STO scripts were rerun with identical JSON output in the same environment; remote CI did not execute test steps. Neither local repeatability nor reuse in this project counts as independent validation. No empirical universality bound, biological exemption from relativity, or change of accepted physics follows.

### Local implications and next action

Nuclear clock bridge: the fully stripped Ru-94m beam analysis in the source screen motivates a controlled subtraction of storage loss using the ground-state beam. Keep isotope/isomer identity, charge and internal conversion channels distinct; neutral lifetimes cannot substitute for fully stripped ions. Record proper interval in the seven-domain decay simulation, alongside observation clock and numerical time step. Simulate repeated trajectory subdivisions and mixed charge populations under unchanged SR, validating conservation and uncertainty. Compare decay and transport separately; a separation-energy landscape or stable nuclide alone does not determine an elapsed interval. No change to nuclear hypotheses.

### Maintenance and provenance

At each local research handoff, compare the pinned checkpoint above with the live programme index. For a changed upstream result, record its immutable revision, evidence status, shared data roots, local applicability, affected assumptions and next test in this document or the project's canonical records. Keep prior checkpoints and negative results. If no local consequence exists, explicitly record that disposition rather than importing a claim. Use reviewed PRs; do not silently change dependency pins or accepted claims. The live link is a discovery path, not evidence that local synchronization has run automatically.


## Checkpoint MT-2026-12-18-R2 — source data and independent calibration

Pinned source revision [5f8afc7c515d](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time). [Actual data audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/readout.md) · [ALICE and nuclear scan design](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/followup.md) · [Molecular/nuclear/quantum bridge](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/bridge-clock-readout.md).

- Xe-124 RDDS: published summary reprofit gives one upstream flight-length scale, not two independent boost lifetimes; models with and without dilation cannot be distinguished from these data. Two-setting ideal Fisher/simulation design shows independent calibration is essential.
- Th-229: actual 2026 figure-source downloads, four clock-stability fits reproduced; fluorescence lifetime estimates depend on fit method/window; no boost contrast.
- CERN: LHCb educational ROOT has 91,583 candidates and four populated branches. Cut-sensitive diagnostics are not lifetime anomalies. ALICE V0 archive has 287 event directories and 346 V0 records, including 37 repeated fingerprints; full daughter momenta available but primary vertex and response absent. Neither file supports an unbiased boost test.
- Sr2 molecular vibration and Th nuclear clocks motivate matched-worldline tests; synthetic transport rank and quantum composite dispersion clarify differential sensitivity and coherence, not an observed deviation from SR or biological exemption.

**Local disposition:** Retain the local canonical document and reference source without promoting a new claim; add Xe-124 and Bi-209 geometry/calibration requirements, and free-vs-bound hyperon comparison.

**Evidence status:** retrospective source/educational data checks and deterministic synthetic calculations; no accepted physical claim, release, dependency pin or canonical proof promotion. Reproduction in one environment is not independent replication. Prior checkpoint retained.


## MT-2026-12-18-R3 — calibrated geometry and selection audit

Source: [R13–R21 extended readout](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/545dab93765a710af8dbdcfac20875a67e86f2d2/docs/material-time/hour-data-audit/geometry-extended-readout.md) (immutable evidence revision `545dab93765a710af8dbdcfac20875a67e86f2d2`).

- LHCb educational record 400: 175 files / 5,250 events; full reconstructed momentum and production/decay display positions. A pooled plain joint mass/time model gives 619 fs versus 428 fs with a hypothetical logistic acceptance; PDG reference approximately 410 fs. The latter is not a calibrated detector correction. Velocity remains inferred from momentum and the relativistic mass relation.
- In 512 synthetic histograms, omitted selection caused 100% nominal rejection under the selected logistic simulation; matched logistic fit gave about 5.5%, while an unmodeled mixture still miscalibrates inference. This is a synthetic negative control, not a measured anomaly.
- Direct two-detector ion time-of-flight at moderate boost is a stronger route than high-gamma inferred speed. Require independent speed, synchronized timing, cause-labeled decay/loss or ground-state controls, calibrated efficiency, held-out checks and pre-registered null/alternative tests.
- Status: retrospective educational audit, literature and prospective synthetic design only. No accepted violation of special relativity, no biological ageing exemption and no cosmological correction established.

**Local disposition:** Require explicit uncertainty, evidence tiers, independent velocity and nuisance calibration before accepting an empirical claim.
