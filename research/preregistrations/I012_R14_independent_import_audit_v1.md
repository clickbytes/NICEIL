# NICEIL I012 / R14 — prerejestracja niezależnego audytu importu

**Utworzono UTC:** 2026-12-06 10:45:00Z  
**Audytor:** niezależny agent  
**Zakres:** AME2026 `mass.mas26` i NUBASE2026 `nubase.mas26`; parsery projektu są tylko przedmiotem audytu, nie źródłem prawdy.  
**Ślepota:** przed zamrożeniem tego dokumentu nie odczytano raportów I009/I012, oczekiwanych liczności, znormalizowanych wyników, plików splitów ani kluczy/wartości holdoutu.

## Pytanie i kryterium

Czy lokalne surowe pliki AME/NUBASE oraz ich deklarowane parsery zachowują pełną tożsamość wierszy, statusy i pola źródłowe bez cichego odrzucania lub duplikacji, a wybrane wiersze odpowiadają bezpośrednim oficjalnym tabelom AMDC/Argonne?

Wynik będzie rozdzielony na: (a) integralność pliku i manifestu, (b) niezależne parsowanie, (c) zgodność z surowym plikiem źródłowym, (d) zgodność próby z bezpośrednim wydaniem. Nie będzie to audyt poprawności fizycznych przeliczeń jednostek ani walidacja naukowa.

## Zamrożona procedura

1. Zapiszę datę, wersje narzędzi, adresy pobrania, rozmiary i SHA-256 lokalnych oraz bezpośrednio pobranych plików. Sprawdzę manifesty przed interpretacją rekordów.
2. Niezależnie od parserów projektu odczytam pliki tekstowe i zdefiniuję kontrolę tożsamości: numer wiersza, surowy tekst, `A`, `Z`, `N`/kod stanu, pola statusów i obecność znaczników `#`, `*`, `&`. Nie będę używać plików JSONL ani raportów projektu jako wejścia kontrolnego.
3. Dla każdego pliku sprawdzę: wszystkie wiersze danych rozpoznawalne według nagłówka, brak niejawnych odrzuceń, unikatowość klucza adekwatnego do źródła, zgodność `A=Z+N` tam, gdzie N jest jawne, zakresy skrajne oraz zgodność numerów wierszy i surowych linii z niezależnym odczytem.
4. Próba kontrolna będzie deterministyczna, ale niezależna od wcześniejszych prób: `seed = 0xD6E8FEB86659FD93`, generator PCG64DXSM, po jednym losowaniu bez powtórzeń z indeksów wszystkich rozpoznanych wierszy. Użyję 20 wierszy AME i 20 NUBASE. Dodatkowo sprawdzę pierwsze, ostatnie oraz co najmniej trzy wiersze wokół każdej zmiany długości/formatu wykrytej przez niezależny skaner. Losowanie nie będzie używać żadnego klucza splitu ani wartości holdoutu.
5. Dla dokładnie tej zamrożonej próby pobiorę/odczytam bezpośrednie oficjalne pliki AMDC/Argonne tej samej edycji i porównam surowe pola, nie tylko liczby po konwersji. Rozbieżności zapiszę z lokalizacją, typem pola i możliwą przyczyną.
6. Dopiero po zamrożeniu wyników i zapisaniu hashy tego audytu otworzę raport I009 oraz materiały I012 wyłącznie do rekonsyliacji. Nie odczytam ani nie użyję wartości/score holdoutu.

## Z góry ustalone testy i interpretacja

- **PASS integralności:** manifestowy SHA-256 zgadza się z lokalnym plikiem; niezależny odczyt wyjaśnia każdy wiersz danych; brak niezgodnych duplikatów.
- **PASS mapowania:** parser projektu można zrekonstruować z surowej linii dla wszystkich rekordów, a statusy nie znikają. Jeśli parser scala lub odrzuca poprawne rekordy, bramka jest FAIL.
- **PASS próby wydawcy:** wszystkie wylosowane i graniczne porównania są zgodne w surowych polach objętych specyfikacją. Brak dostępu do wydawcy pozostawia bramkę OPEN, nie PASS.
- Nie będę ekstrapolować z próby na pełną poprawność numericzną, jednostki, niepewności, ocenę eksperymentalną ani status „measured”. Znacznik bez `#` pozostanie „unmarked/evaluated” zgodnie z deklaracją parsera, a nie automatycznie pomiarem.

## Plan artefaktów i ograniczeń

Dozwolone artefakty: ten prerejestr, raport audytu, plik z hashami/komendami w raporcie. Nie modyfikuję kodu, surowych danych, znormalizowanych danych, splitów ani frozen files. Nie kontaktuję autorów. Jeśli bezpośrednie wydanie różni się wersją lub jest niedostępne, audyt zatrzymuje się z bramką OPEN i opisem blokady.

**Wersje przed wykonaniem:** Python i biblioteki zostaną odnotowane w raporcie; wersja repozytorium: `bc4a13ebdaf6a69da034da3fa558761b2af1fe1c`.

