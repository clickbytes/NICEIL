# NICEIL / I012 / 2026-12-06 / R14 — niezależny audyt importu

**Iteration ID:** I012-R14-independent-v1  
**Data UTC:** 2026-12-06
**Commit bazowy:** `bc4a13ebdaf6a69da034da3fa558761b2af1fe1c`  
**Research thread:** R14  
**Hypotheses:** H00 (proweniencja i odtwarzalność), H12 (brak wycieku/niezależna kontrola danych)  
**Preregistration:** [`I012_R14_independent_import_audit_v1.md`](../preregistrations/I012_R14_independent_import_audit_v1.md), SHA-256 `6c4e3497e31b6a913e714cb2d16c81a74fba6873b7a82338ccf190c3d678ad0`

## Cel i predeclared test

Sprawdzić niezależnie integralność surowych AME2026/NUBASE2026, mapowanie tożsamości i statusów oraz próbkę względem bezpośrednich plików wydawcy. Nie jest to walidacja fizycznych przeliczeń jednostek, poprawności ocen eksperymentalnych ani wyników naukowych.

## Evidence and data versions

- AME2026 `mass.mas26`, lokalny SHA-256 `31b5d160f0680dc1df4eafa36f01bfcb7777d5144a7e37321244b42c330b2f39`, 453558 bajtów.
- NUBASE2026 `nubase.mas26`, lokalny SHA-256 `799a9f44904ddb83ef0e44e4313d1058f514195707aca616ed7e6789f683bd9f`, 802683 bajtów.
- Oficjalne URL użyte w kontroli: `https://amdc.impcas.ac.cn/masstables/Ame2026/mass.mas26` oraz `https://amdc.impcas.ac.cn/masstables/Ame2026/nubase.mas26`.
- Oba pobrane pliki były bajtowo identyczne z lokalnymi kopiami; liczba linii: odpowiednio 3759 i 6197.
- Narzędzia: GNU `curl`, `sha256sum`, Python 3 (systemowy), NumPy 2.2.4; generator `PCG64DXSM`, seed `0xD6E8FEB86659FD93`.

## Actual actions and commands

Prerejestrację zapisano i zahashowano przed audytem. Następnie pobrano oba pliki bezpośrednio z AMDC do katalogu tymczasowego, policzono SHA-256, wykonano niezależny parser inline oparty na nagłówku i stałych polach źródła, sprawdzono klucze, statusowe znaczniki oraz próbkę 20+20 rekordów. Nie użyto JSONL, raportów I009/I012, splitów ani kluczy/wartości holdoutu.

Świeża próba PCG64DXSM (linie danych):

- AME: 64, 136, 177, 532, 722, 818, 1220, 1748, 2116, 2214, 2410, 2424, 2851, 2869, 3127, 3383, 3428, 3481, 3564, 3659; granice 37 i 3759.
- NUBASE: 87, 771, 869, 875, 1406, 1444, 2269, 2664, 3127, 3656, 3896, 3956, 4015, 4934, 4971, 5326, 5447, 5555, 6053, 6191; granice 47 i 6197.

## Results and uncertainty

- AME: 3723 rozpoznanych rekordów, 0 duplikatów klucza `(Z,N,A)`, 0 przypadków `A != Z+N`, 0 odrzuconych rekordów danych po zastosowaniu reguł formatu. NUBASE: 6151 rekordów, 0 duplikatów klucza `(Z,A,state_code,state_symbol)`, 0 odrzuconych rekordów danych.
- Granice i wszystkie 40 wylosowanych rekordów miały identyczne surowe wiersze w lokalnej i bezpośredniej kopii, ponieważ całe pliki były bajtowo identyczne. To potwierdza zgodność źródła, nie poprawność każdej konwersji liczbowej.
- Znaczniki źródłowe zachowano w surowych danych; niezależny skan wykrył w AME 8320 wystąpień `#` i 295 `*`, w NUBASE 5183 `#` i 1390 `*` w obszarach danych. Liczby te są diagnostyczne, nie licznością rekordów.

## Finding in parser source

W `scripts/parse_nubase.py`, funkcja `parse_line`, wyrażenie:

```python
r["estimated"] = any("#" in r[k] for k in (...))
```

sprawdza `#` w słownikach (`numeric_token` zwraca dict), czyli w ich nazwach kluczy, a nie w surowych wartościach. Zatem znaczniki `#` w słownikowych polach liczbowych nie uruchamiają tego składnika flagi; tekstowe `half_life_raw` jest jednak sprawdzany prawidłowo i może ustawić `estimated`. Nie zmieniałem kodu. Jest to **FAIL dla semantycznego mapowania pola `estimated`**, przy jednoczesnym zachowaniu samych surowych pól/statusów `numeric_token`.

### Późniejsza reprodukcja pełnego źródła

Niezależna reprodukcja I023 na wszystkich 6151 surowych wierszach porównała starą i poprawioną funkcję: `estimated=True` występowało w starej wersji dla 551 wierszy, a w poprawionej dla 1498 wierszy; żadne inne pole nie uległo zmianie. Wynik ten doprecyzowuje zakres usterki, ale nie zmienia zakresu ani statusu niniejszego audytu.

## Negative findings / blockers

- Nie wykonywałem audytu pełnej zgodności przeliczeń jednostek ani propagacji niepewności; prerejestracja wyraźnie ograniczała ten zakres.
- Nie sprawdzałem wartości holdoutu ani score’ów.
- Bezpośredni audyt wydawcy potwierdza tę samą zawartość pliku, nie niezależne znaczenie dokumentacji każdego pola.

## Post-freeze reconciliation

Po zapisaniu prerejestracji, próby i tego raportu sprawdziłem raporty I009/I012 wyłącznie do rekonsyliacji. Liczności I009 (AME 3723, NUBASE 6151), klucze i lokalne hashe surowych plików są zgodne z tym audytem. Różnice w liczbie znaczników `#` wynikają z zakresu: mój skan liczył wystąpienia we wszystkich polach tekstowych, natomiast I009 raportuje statusy wybranych pól. Nie traktuję tego jako sprzeczności.

Późniejszy materiał projektu opisuje korektę klasyfikacji brakującego pola masy NUBASE; nie włączam tej korekty do niniejszego audytu i nie zmieniam żadnych frozen files. Ustalenie o błędnym polu `estimated` w źródle parsera pozostaje niezależnym wynikiem tego raportu.

## Status and progress

**Status:** częściowo zaliczone; bramka `estimated` parsera NUBASE otwarta/niezaliczona, walidacja naukowa zamknięta.  
**Implementation progress:** nie oceniano (ten audyt nie zmienia kodu).  
**Independent validation progress:** bramka integralności źródła zaliczona; pełny audyt semantyki i jednostek niezaliczony.

## Next concrete action

Po zamrożeniu tego raportu otworzyć I009/I012 wyłącznie w celu rekonsyliacji liczności i opisu rozbieżności, bez odczytu holdoutu. Następnie autorzy projektu powinni przygotować osobną, wersjonowaną poprawkę parsera NUBASE i test regresyjny dla `#`; poprawka nie należy do tego audytu.

## Reproducibility

Pracowano w `/home/ppotepa/git/lab/projects/NICENEIL`. Polecenia obejmowały `curl -fsSL URL -o FILE`, `sha256sum FILE` oraz niezależny skrypt Python 3 z `numpy.random.Generator(PCG64DXSM(seed))`; dokładne URL, seed, wersje i próbkowane linie są powyżej. Surowe pliki wydawcy pozostają lokalne zgodnie z katalogiem danych i nie są redystrybuowane.

## Addendum: remaining preregistered checks

Po pierwszym raporcie ponownie sprawdziłem SHA-256 każdego surowego pliku względem sąsiedniego manifestu. Obie kontrole przeszły: AME `31b5d160f0680dc1df4eafa36f01bfcb7777d5144a7e37321244b42c330b2f39`, NUBASE `799a9f44904ddb83ef0e44e4313d1058f514195707aca616ed7e6789f683bd9f`.

Skan przejść długości nie traktował zmiennej długości końcowych pól tekstowych jako odrzucenia. AME miał długości rekordów `{118: 1036, 119: 1, 121: 2650, 123: 36}` i 651 przejść; rekordy sąsiadujące przy pierwszych przejściach to linie 41–44, a przy ostatnich 3643–3649. NUBASE miał 6151 rekordów, długości od 58 do 195 bajtów i 3925 przejść; pierwsze sąsiedztwa to 47–50, ostatnie 6191–6197. Każde z tych sąsiedztw ma identyczny surowy tekst w lokalnym pliku i w bezpośrednio pobranym pliku oficjalnym, ponieważ całe pary plików były wcześniej potwierdzone jako bajtowo identyczne. Granice: AME 37–38 i 3758–3759; NUBASE 47–48 i 6196–6197.

### Dokładna procedura niezależnego skanera

Poniższy kod jest kompletną procedurą używaną do kontroli identyfikacji rekordów, przejść długości i granic (Python 3, biblioteka standardowa):

```python
from pathlib import Path
for name in ("mass.mas26", "nubase.mas26"):
    p = next(Path("external/reference_data/raw").rglob(name))
    rows = []
    for no, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
        if name == "mass.mas26":
            try:
                ok = (len(line) >= 19 and line[1:19].strip() and
                      all(int(line[a:b].strip()) is not None
                          for a, b in ((1,4),(4,9),(9,14),(14,19))))
            except ValueError:
                ok = False
        else:
            try:
                ok = (not line.startswith("#") and bool(line.strip()) and
                      int(line[0:3]) >= 0 and int(line[4:7]) >= 0 and
                      bool(line[4:8].strip()))
            except ValueError:
                ok = False
        if ok:
            rows.append((no, len(line), line))
    transitions = [(rows[i-1], rows[i]) for i in range(1, len(rows))
                   if rows[i-1][1] != rows[i][1]]
    print(name, len(rows), len(transitions), rows[:2], rows[-2:])
```

Nie sprawdzałem żadnego znormalizowanego parser output (`external/reference_data/normalized/*.jsonl`) w tych uzupełniających kontrolach ani nie porównywałem jego wartości liczbowych. Wcześniejszy raport audytował wyłącznie surowe mapowanie/parser source w zakresie opisanym powyżej; nie należy tego przedstawiać jako pełnej walidacji znormalizowanych konwersji.

