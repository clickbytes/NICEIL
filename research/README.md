# NICEIL research state

Stan i historia iteracji znajdują się w `research/`; specyfikację programu zawiera `NICEIL_MASTER_RESEARCH.md`. Statusy i procenty pochodzą wyłącznie z zamkniętych bramek roadmapy, nie z czasu pracy ani liczby raportów.

## Bramy i postęp

- **P0 — specyfikacja i audyt: zaliczony** w zakresie niezależnego audytu źródeł/protokołu opisanego w I012 i I024.
- **P1 — dane referencyjne: zaliczony** w zakresie wersjonowanego importu, integralności, statusów i sprawdzeń źródłowych opisanych w I002, I012 i I023.
- **P2 — model zerowy: zaliczony** dla stałego SEMF z jednostkami i maskami; niezależna implementacja Go odtworzyła benchmark holdout zgodnie z I025/I026.
- **Postęp ważony:** 25% implementacji, 25% niezależnej reprodukcji/walidacji bramek roadmapy.

Te bramy nie oznaczają niezależnej walidacji fizycznej predykcji. E02 ocenia stały, demonstracyjny model na ewaluowanej tabeli AME2026; nie jest testem prospektywnym ani walidacją względem niezależnych surowych pomiarów. Każdy zakres i ograniczenie opisują raporty iteracji.

## Aktywne priorytety

1. **R01:** I045 niezależnie odtworzyło hashe i liczebności regułowych list kandydatów FRDM2012/AME2003 i HFB-24/AME2012 (2 149 i 2 353), ale nie potwierdziło faktycznych wejść autorów. I051 znalazło tylko liczebności i ogólne reguły w ograniczonym przeglądzie stron pierwotnych/oficjalnych; odnotowano przekroczenie limitu prerejestracji o jedno zapytanie. I019 ma zero wspólnych pełnych stencili po embargu. Nadal potrzebne są autorytatywne listy członkostwa/wykluczeń oraz identity-only listy kohort DRHFB-64/GP-74. Test predykcyjny pozostaje zamknięty. I035 odnotowuje ekspozycję wyszukiwarki na agregaty.
2. **R02:** I037 wyprowadza, że dokładna symetria SEMF przy `λ=0` wynika z jego założeń, a składnik Coulomba łamie ją o `a_c(N−Z)(A−1)/A^(1/3)`. I040 opisuje lustrzane maski modeli, lecz ma tylko 574–719 lustrzanych, kompletnych punktów na 7 816 wspólnych; to za mało, by wnioskować o całym krajobrazie, a modele nie mają porównywalnych niepewności. I033/I041 nie zakwalifikowały pary M0/M1; I041 odnotowuje ekspozycję tabel przez przeglądarkę źródeł. Nie punktować.
3. **R03:** I042 wykazało w ograniczonym przeglądzie, że łańcuch energia–pochodne–odpowiedź jest standardem EDF/TDDFT; nie określono odrębnej operacji MPF ani wyniku predykcyjnego. I055 wskazuje pomiary siły/momentów GMR, ale nie wersjonowany zbiór ani warunki ponownego użycia; I056 nie znalazło pliku danych w dostępnym widoku APS, a endpoint suplementu był niedostępny dla przeglądarki. I057 nie znalazło relacji do zasobu w Crossref ani licencji danych. I058 nie mogło odczytać dokumentacji EXFOR przez renderer, a I059 otrzymało HTTP 403 przed pobraniem HTML. Schemat, endpoint i warunki EXFOR pozostają niezweryfikowane; to ograniczenie dostępu, nie dowód braku danych. H04 pozostaje niepotwierdzona; nie otwierać pełnego tekstu/suplementu kandydata APS. Dalszy krok wymaga czytelnej dokumentacji oficjalnego źródła i warunków; bez payloadu, wartości, solvera i punktacji.
4. **R04:** I043–I044 wskazują ścieżkę metadanych NUBASE/ENSDF; I053 potwierdza archiwum ENSDF i API w publicznej wersji beta, ale nie widzi wersji schematu ani aktualnych warunków użycia. I054 znajduje historyczne wytyczne NSDD (2004) dotyczące niekomercyjnego użycia i cytowania, lecz nie współczesną licencję danych ENSDF/NUBASE. Nadal nie ma mapowania czasu całkowitego i częściowego alfa, Q ani statusu pomiaru. Nie pobierać rekordów przed wyjaśnieniem aktualnych warunków i pól schematu. H05 nieprzetestowana; nie punktowano. I044 odnotowuje wykluczoną ekspozycję tabeli przez renderer wyszukiwarki.
5. **R05:** I046 oddziela moment jądrowy jako obserwablę stanu od odpowiedzi Zeemana, efektów silnego pola i magnetyzacji materii. Zmiany struktury jądrowej opisane w przeglądanych obliczeniach dotyczą skrajnego reżimu astrofizycznego; nie wykazano wpływu typowych pól na globalny obrys jąder. Następny krok wymaga jednego obserwabla i środowiska, niezależnych danych/niepewności oraz prerejestracji kontroli B=0/finite-B.
6. **R06:** I047 potwierdza znaną rolę 3N w anomalii granicy tlenu oraz znaczenie kontinuum. I048–I049 znajdują pakiet posteriorów CC BY 4.0 (główne `data.zip` ma 1,13 GB) i skrypty wykresów, ale nie potwierdzają sparowanej ablacją NN-only/NN+3N. I050 odczytało wyłącznie katalog ZIP (274 wpisy, 1 MiB z zakresu HTTP); nazwy plików nadal nie potwierdzają pary dla wspólnej obserwabli. Kandydat R06 pozostaje niezakwalifikowany; nie pobierać zawartości bez nowej prerejestracji.
7. **R07:** I060 wskazuje kompilację NIST przesunięć izotopowych Ca I/Ca II, lecz promienie w niej wyznaczono globalnym dopasowaniem obejmującym te przesunięcia; nie są niezależnym holdoutem dla tych samych danych. I061 znajduje, że świeża analiza ołowiu także wyprowadza różnice promieni z optycznych przesunięć, a starsza literatura porównuje przesunięcia muoniczne i optyczne (znany prior art). Nie ustalono wersjonowanego sparowanego zbioru, kowariancji ani warunków ponownego użycia; renderer ujawnił wyniki liczbowe i odchylenie zapisano. I062 koryguje przypisanie hipotezy: dla R07 używać H00/H07; H05 dotyczy czasów życia w R04, a etykiety H05 w I060/I061 pozostają wyłącznie w historii jako błąd dokumentacji. Dalszy krok: niezależne surowe dane muoniczne lub rozpraszania elektronów nakładające się na jedno przejście optyczne oraz odrębne falsyfikowalne pytanie, bez dopasowania przed zamrożeniem pochodzenia i warunków.
8. **R08:** I063 znalazło dwa katalogowe rekordy pomiarowe dla grafitu (matryca grafitu ekspandowanego oraz arkusz grafitowy), ale strony repozytoriów były niedostępne. I064 wykazało w metadanych DataCite licencję CC BY 4.0 dla arkusza grafitowego; rekord matrycy grafitu ekspandowanego nie podaje licencji. Żaden rekord nie podaje wersji, rozmiaru ani formatów plików; nadal brak porównywalnej pary transportu grafit–diament, warunków próbek i niepewności. Renderer wyszukiwarki odsłonił punktowe wyniki innych prac i wykluczono je. Nie używać przerwy pasmowej/DOS jako proxy przewodnictwa ani nie łączyć różnych postaci grafitu.
9. **R09–R13 i R15:** zaplanowane wątki wymagają osobnych pytań, przeglądu źródeł i prerejestracji przed obliczeniami. Nie uruchamiać kosztownych solverów przed kryteriami i danymi.
10. **R16:** dotychczasowe wyszukiwanie literatury jest ukierunkowane, nie systematyczne; nie zgłaszać nowości.

**Następny krok:** dla R02 znaleźć opublikowane obliczenia sparowane z udokumentowanym pochodzeniem, ablacją Coulomba/CSB i porównywalnymi niepewnościami; dla R01 pozyskać publiczne listy samych identyfikatorów oraz reguły selekcji. Zachować status niezweryfikowany, dopóki nie będzie sprawdzalnej proweniencji. Kontakt z autorami wymaga odrębnej autoryzacji użytkownika.

I052 zaktualizowało syntezę I016: I014/I015 pozostają warunkowo zamknięte, H00 pozostaje domyślne, a Q-0001 należy do autora. I053–I054 wykonały audyt częściowo; aktualne warunki użycia i dokładne pola schematu nadal pozostają otwarte.

Szczegóły: `manifest.yaml`, `hypotheses.yaml`, `threads.yaml`, `experiments.yaml`, `iterations/I001.md`–`I064.md` i odpowiadające im prerejestracje.

## Pilot geometrii abstrakcyjnej

- Definicja i metryki: [`M_D_MODEL.md`](M_D_MODEL.md)
- Raport i ograniczenia: [`MD_PILOT_REPORT.md`](MD_PILOT_REPORT.md)
- Rejestr eksperymentów: [`experiments.yaml`](experiments.yaml) (E06/E07)
- Pilot jest matematycznym testem projekcji; nie przypisuje współrzędnym znaczenia fizycznego i nie stanowi dowodu o kształcie jąder.
