# Ogrodzki held-out decode: strict blind judge v1.0 4Dec2026

Judge: separate agent, blind. Opened only `decode/s589L_pass1_dashcut.txt` and `decode/s587L_pass1_dashcut.txt`. No key, readings, ledgers, notes or web.

## Bottom line

- s589: **367 / 495 = 0.7414 (74.1%)** S
- s587: **90 / 141 = 0.6383 (63.8%)** S
- Overall: **(367 + 90) / (495 + 141) = 457 / 636 = 0.7186 (71.9%)** S
- Below the 95% read bar on both pages. The decoder's own footer figures (s589 480/502 = 0.956; s587 130/141 = 0.922) were NOT used and are not reproduced by this strict judgement.

## Group count note

Groups are the space-separated values; `·` is null and excluded; `[083]`, `[687]`, `[5]` (bare code numbers, no value) are N; `[a capite]`, `.`, `:`, `;`, `2`, `4` are counted as valued groups and judged.
s587 non-null = 141, same as the footer. s589 non-null = 495 here vs 502 in the footer (512 groups minus 10 nulls). The 7-group gap is not resolvable from the file alone: the file shows 3 double-spaces mid-line (L01, L07, L13) and 9 leading spaces, which may be empty-value groups. They are not counted here. If they were all counted as N, the s589 share would fall further.

## Strict rules applied

1. S: the group's value is part of a word that, as decoded, is a correct period spelling of a word that fits its context (y for j, ey/ay, missing or extra diacritics allowed: Wisle, Dwór-u, Rossyisk-ą).
2. One group in a word has a wrong value, the rest spell the word letter for letter: only that group is E (e.g. `py` in "py k ta tu" for traktatu; `ec` in confluent; `wi` in riviere; `pą` in austryackich; `oyci` for -ości).
3. Two or more groups wrong in one word, or a word that reads only by supplying letters at a null: the whole word is E (e.g. "we n cy a" = -wencya; "au s · a cy"; "t py k ta te"; "co n se q we ce"; "le s · ta t s"; "i s q").
4. Fragments whose word cannot be fixed without guessing are E, including endings of unread code groups (`e` after [687], `ego` after [687]), and punctuation sitting in garbled stretches.
5. Words that are correct but break the sentence (second `Król` in "y Król fa Król Pruskim"; `Król` before "Pruscy"; `[a capite]` in mid-phrase "nad [a capite] mą rzeką") are E.

Borderline calls, all given the strict side unless noted: "de termino" S (Latin; "terminum a quo" occurs in L21); "mil 2" S; "Rewitzki" S (period spelling of the Austrian envoy's name, fits "powiada"); "ty l ko" (L12) S; "cały a Wisła" -> `cały` E, `a` S; "Dwór u ka za ł a" -> Dwór S, u ka za ł a S (ukazała); "s lo wo da s lo zy" all E; "ia s ne" E.

## Per-line counts and arithmetic

### Page s589 (`s589L_pass1_dashcut.txt`)

| Line | Non-null | S | E | N | Groups tagged |
|---|---|---|---|---|---|
| s589L01 | 14 | 8 | 6 | 0 | Kommissarz/S do/E znow/S au/S st/S ry/S a/S c/S ki/S M/E ą/E trudn/E pe/E c/E |
| s589L02 | 18 | 13 | 5 | 0 | e/E g/E s/E cy/E nie/S chc/S ą/S Przyjac/S na/S s/S ze/S ry/E p/S le/S ni/S po/S te/S n/S |
| s589L03 | 20 | 13 | 7 | 0 | y/E i/S ze/S w/S nie/S y/S we/E n/E cy/E a/E Petersbur/S sk/S a/S w/S s/S po/S m/S ni/S Pr/E a/E |
| s589L04 | 19 | 11 | 7 | 1 | kt/E ey/E mówi/S ą/S [083]/N ni/S c/S nie/S wie/S d/S zą/S y/S t/E py/E k/E ta/E te/E o/S nie/S |
| s589L05 | 21 | 18 | 3 | 0 | y/S w/S z/S mi/S an/S ki/S nie/S czy/S ni/S co/S at/E się/S z/S ni/E y/S du/S ie/S inaczey/S bo/S w/S sa/E |
| s589L06 | 19 | 17 | 2 | 0 | y/E mę/E w/S s/S tę/S pie/S t/S ra/S k/S ta/S tu/S jest/S wyraźnie/S ze/S Cesarzowa/S Królowa/S o/S pa/S no/S |
| s589L07 | 17 | 8 | 8 | 1 | a/E la/S swoi/E [687]/N e/E nie/S któr/S e/S at/E y/S Król/S Polski/S e/S d/E co/E n/E se/E |
| s589L08 | 19 | 13 | 6 | 0 | q/E we/E ce/E d/S u/S n/S co/S n/S ce/S r/S t/S po/E re/E te/E po/S u/S r/S ce/S t/S |
| s589L09 | 21 | 18 | 3 | 0 | f/E f/S et/S między/S ni/S ą/S Imperatorowa/S Rossyisk/S ą/S y/S Król/S fa/E Król/E Pruski/S m/S ./S d/S ru/S ga/S k/S we/S |
| s589L10 | 18 | 8 | 10 | 0 | s/S ty/S a/S de/S te/S r/S mi/S no/S a/E pi/E u/E me/E ./E au/E s/E a/E cy/E gę/E |
| s589L11 | 17 | 15 | 2 | 0 | ą/E na/S Wis/S le/S z/S na/S czy/S c/S :/S na/S si/S od/S po/S wi/S a/S da/S ą/E |
| s589L12 | 16 | 13 | 3 | 0 | ze/S na/S m/S cały/E a/S Wisła/S zy/E ;/E o/S ni/S ty/S l/S ko/S brzeg/S ie/S y/S |
| s589L13 | 16 | 10 | 6 | 0 | y/E mie/S c/S n/E ni/E de/S pu/S is/S la/S si/S le/S si/S e/S i/E s/E q/E |
| s589L14 | 17 | 10 | 7 | 0 | au/S co/S n/S f/S lu/S ec/E t/S du/S sa/S n/S ./S pę/E lo/E wa/E ia/E s/E ne/E |
| s589L15 | 16 | 14 | 2 | 0 | py/E k/S ta/S tu/S ./S wy/S s/S la/S li/S jedn/S i/S y/S dr/S u/S dzi/S ku/E |
| s589L16 | 18 | 18 | 0 | 0 | e/S ro/S w/S tu/S y/S do/S Wied/S ni/S a/S ./S re/S zo/S lu/S cy/S a/S z/S tą/S d/S |
| s589L17 | 20 | 18 | 2 | 0 | po/S s/S z/S ła/S t/S r/S zy/S ma/S c/S się/S ad/S li/S te/S i/E m/S t/S ra/S k/S ta/S s/E |
| s589L18 | 19 | 16 | 3 | 0 | Król/E Prus/S cy/S przy/S ię/S li/S na/S s/S zę/S p/S le/S ni/S py/E te/S n/S cy/S ą/S któ/S a/E |
| s589L19 | 16 | 8 | 8 | 0 | go/S d/S na/S jest/S s/E lo/E wo/E da/E s/E lo/E zy/E z/S ta/S m/S tą/S di/E |
| s589L20 | 19 | 18 | 1 | 0 | ranica/S au/S s/S t/S pą/E a/S c/S ki/S c/S h/S :/S ale/S usil/S u/S ią/S po/S lo/S zy/S c/S |
| s589L21 | 18 | 17 | 1 | 0 | te/S r/S mi/S nu/S m/S a/S q/S u/S o/S z/S te/S y/S s/S t/S ro/S ny/S Noteć/S i/E |
| s589L22 | 17 | 13 | 4 | 0 | rawo/E ie/E ny/E mi/S l/S 2/S y/S nie/S inaczey/S chc/S ą/S grani/S czy/S c/S ty/S il/E ko/S |
| s589L23 | 16 | 11 | 4 | 1 | aki/E ma/S p/S pa/S podob/S a/E na/S tu/E stan/E Pan/S [5]/N Benoît/S oz/S na/S cza/S ./S |
| s589L24 | 18 | 12 | 6 | 0 | a/E si/E c/E ą/E za/S czy/S na/S c/S na/S d/S [a capite]/E mą/E r/S ze/S ką/S przy/S granic/S y/S |
| s589L25 | 17 | 12 | 5 | 0 | ma/S r/S g/S ra/S b/S ski/S bi/E Jak/S t/S ra/S k/S ta/S t/S oc/E pi/E e/E zy/E |
| s589L26 | 17 | 15 | 2 | 0 | yraźnie/E q/S u/S e/S la/S ri/S wi/E e/S re/S de/S ne/S t/S ze/S fa/S s/S se/S la/S |
| s589L27 | 15 | 10 | 5 | 0 | ro/E n/S ti/S er/S e/S en/S t/S re/S le/S s/S ta/E t/E s/E de/S l/E |
| s589L28 | 17 | 10 | 7 | 0 | ot/E pu/E b/E na/E q/E to/E de/S po/S lo/S g/S ne/S et/S ce/S u/S x/S du/S ro/E |
| **Total** | **495** | **367** | **125** | **3** | |

Non-null: 14 + 18 + 20 + 19 + 21 + 19 + 17 + 19 + 21 + 18 + 17 + 16 + 16 + 17 + 16 + 18 + 20 + 19 + 16 + 19 + 18 + 17 + 16 + 18 + 17 + 17 + 15 + 17 = 495

S: 8 + 13 + 13 + 11 + 18 + 17 + 8 + 13 + 18 + 8 + 15 + 13 + 10 + 10 + 14 + 18 + 18 + 16 + 8 + 18 + 17 + 13 + 11 + 12 + 12 + 15 + 10 + 10 = 367

E: 6 + 5 + 7 + 7 + 3 + 2 + 8 + 6 + 3 + 10 + 2 + 3 + 6 + 7 + 2 + 0 + 2 + 3 + 8 + 1 + 1 + 4 + 4 + 6 + 5 + 2 + 5 + 7 = 125

N: 0 + 0 + 0 + 1 + 0 + 0 + 1 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 1 + 0 + 0 + 0 + 0 + 0 = 3

Check: S + E + N = 367 + 125 + 3 = 495 (non-null 495)

S share s589: 367 / 495 = 0.7414 (74.1%)

### Page s587 (`s587L_pass1_dashcut.txt`)

| Line | Non-null | S | E | N | Groups tagged |
|---|---|---|---|---|---|
| s587L01 | 24 | 20 | 4 | 0 | ą/E by/E d/E zy/E co/S 4/S miesiąc/S e/S p/S ł/S a/S co/S ne/S ./S te/S n/S przy/S kła/S d/S da/S ią/S c/S Imperatorowa/S Rossyiska/S |
| s587L02 | 23 | 16 | 6 | 1 | Minist/S s/E m/E Wiedeń/S ski/S e/S mu/S y/S Berlin/S ski/S October/E mu/S u/E [687]/N ego/E Dwór/S u/S ka/S za/S ł/S a/S oz/S na/E |
| s587L03 | 24 | 9 | 15 | 0 | mi/S c/S swoi/E la/E za/E choć/E Czwartek/E ce/E ni/E a/E i/S ch/S Dwór/S ow/S do/S równ/S ey/S u/E czy/E g/E ni/E a/E zy/E stara/E |
| s587L04 | 20 | 11 | 9 | 0 | e/E d/E li/E w/E oyci/E ./E co/S jednak/S do/S ty/S cha/E cza/S s/S do/S s/S ku/S t/S ku/S oc/E przy/E |
| s587L05 | 23 | 13 | 10 | 0 | y/E ł/E o/E ty/S l/S ko/S re/S wi/S t/S z/S ki/S po/S wi/S a/S da/S ow/E bę/S dzień/E do/E u/E dz/E te/E n/E |
| s587L06 | 22 | 16 | 6 | 0 | o/E wa/E ni/E a/E Król/S a/S Jego/S m/S oyci/E ./S ze/S s/S t/S ro/S ny/S za/S s/S Pru/S ki/E ey/S za/S s/S |
| s587L07 | 5 | 5 | 0 | 0 | ca/S le/S ci/S cho/S [a capite]/S |
| **Total** | **141** | **90** | **50** | **1** | |

Non-null: 24 + 23 + 24 + 20 + 23 + 22 + 5 = 141

S: 20 + 16 + 9 + 11 + 13 + 16 + 5 = 90

E: 4 + 6 + 15 + 9 + 10 + 6 + 0 = 50

N: 0 + 1 + 0 + 0 + 0 + 0 + 0 = 1

Check: S + E + N = 90 + 50 + 1 = 141 (non-null 141)

S share s587: 90 / 141 = 0.6383 (63.8%)

### Overall

S: 367 + 90 = 457; non-null: 495 + 141 = 636; E: 125 + 50 = 175; N: 3 + 1 = 4.

**Overall S share: 457 / 636 = 0.7186 (71.9%)**

## Words judged sense (for audit)

s589: Kommissarz, znow, austryacki; nie chcą, przyjąć, nasze[y] (na s ze), plenipoten- (p le ni po te n), i; że, w niey, Petersburska, wspomni; mówią, nic nie wiedzą, y, o nie[y]; wzmianki nie czyni, co, się, z..y du ie (znayduie, `ni` E), inaczey, bo, w; wstępie traktatu jest wyraźnie że Cesarzowa Królowa opano- (o pa no), -ła (la); niektóre, y Król Polski, e(n); d'un concert, pour cet; -ffet (f et), między nią Imperatorowa Rossyiską y Król- Pruskim . druga kwestya; de termino; na Wisle znaczyć : nasi odpowiada- ; że nam -a (cał-a) Wisła, oni tylko brzeg iey; mieć, depuis la Silesie; au conflu-t du San .; -k ta tu ., wysłali jedni y drudzi; -erow tu y do Wiednia . rezolucya ztąd; poszła trzymać się ad lite-m tra-kta-; Pruscy przyięli naszę plenipotencyą (`py` E) któ-; godna jest, z tamtą; -ranica austr-ackich : ale usiłuią położyć; terminum a quo z tey strony Noteć; mil 2 y nie inaczey chcą graniczyć ty-ko; mappa podob-na, Pan Benoît oznacza .; zaczynać nad, rzeką przy granicy; margrabski, Jak traktat; que la ri-ere de Netze fasse la; -ntiere entre les, de; de Pologne et ceux du.

s587: co 4 miesiące płacone . ten przykład daiąc Imperatorowa Rossyiska; Minist-, Wiedeńskie-mu y Berlinski- -mu, Dwór, ukazała, oz-; -mić, ich Dworów do równey; co jednak do-ty- -czas do skutku; tylko Rewitzki powiada, bę-; Króla Jego m- . ze strony zaś Pru-ey zaś; całe cicho [a capite].
