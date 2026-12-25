# The Hacienda word code in 1910: cables of the London and Paris agency

CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), CDLIV.2a.1910.33, January to July 1910. Manuel de Zamacona replaces Luis and Enrique Camacho at the Mexican Financial Agency in London, finds £13,700 missing, and later helps to close the conversion of the 1899 loan.

**Most of these cables are already known in clear.** The file holds a typed text of the time, or a gloss on the form, for all the cables copied here but three. What is new is the code table, not their content.

- [dictionary.tsv](dictionary.tsv): 993 code words, 223 of them seen in two cables or more. 66 were already in the tables of 1899 and 1900; 927 are new.
- [readings.md](readings.md): the three cables without a clear text (33.10, 33.229, 33.230), read or decoded in part.
- [verification/](verification/): protocols, copies, tests, scripts.

## What it shows
1. **The code of 1899 was still in use in 1910.** The tables of [`../key.tsv`](../key.tsv) (PR #464) and [`../camacho1900/`](../camacho1900/) (OrjanLax345), frozen, were set against 37 cables with their period clear text. 245 of 255 occurrences agree (0.961). Best of 2,000 shuffled tables: 0.157.
2. **The table of 1910 holds on cables it was not made from.** Twelve cables were first taken for cables without a clear text. Their typed texts then turned up elsewhere in the file. The table, frozen before those texts were copied, agrees in 243 of 265 occurrences (0.917). Best of 2,000 shuffled tables: 0.090. 17 of the 22 misses are sums of money, which the typed texts write in figures.
3. **The code is in alphabetical order on both sides.** For example *segregada* recibida, *segrega* recibe, *sentado* recomendando, *sigilar* reducir, *supurante* resolución. The English words in D- are dates, day by day and month by month inside each half-year: *dahlia* 1 June, *dammar* 2 April, *decaying* 8 March, *defunct* 15 April, *dilate* 31 January; then *dimness* 2 July, *divorce* 15 October, *dyke* 31 August. 45 of 47 dates are in order (best of 2,000 shuffles 17). For the other words the longest ordered runs, summed over the first letters, hold 681 of 942 (best shuffle 233). So an unknown word can be bounded by its neighbours, as we do in `readings.md`.

## Limits
- The pairs were set by hand, by one agent, cable against clear text. One value may stand for a phrase in the typed text. The leave-one-out figure (534 of 538, `mesure_A2.txt`) is therefore a check of consistency, not a blind test. Test 2 above is the blind one.
- 770 of the values rest on one cable only.
- Before the test of point 2 the raw output of the table had been seen on the screen, and the first lines of two of the typed texts had been seen in small pictures.
- 33.11 and 33.88 had been seen before the protocol and are left out of the tests and the table.
- Some continuation sheets were not found in the viewer (33.104 and 33.153 stop in mid-text).
- No person has checked the copies. All readers are the same model.

## Copies
Cables: two agents, neither with a key nor the other copy, 27 differences in 3,118 words. Typed texts: two blind copies, 12 differences in 3,271 words, and for the twelve later ones 3 in 892. **Two sheets were copied once only,** by the agent who set the pairs: cable 33.175 and typed text 33.75. The copies are kept as made, with their slips.

`cables_*.txt`, `clears_*.txt`: the number in brackets is the last number of the shelfmark. The protocols and results are in French, as hashed.

    cd verification
    python3 -I -B test1_a.py . 2000
    python3 -I -B test3_a.py . 2000 clears_4a.txt
    python3 -I -B build.py

`test3_a.py` is the test of point 2. `build.py` rebuilds the dictionary and counts the order.

## Prior work
The typed texts 33.29, .32, .90, .173-.179, .192 and .237-.268 had been noted by Daniel Bourdeau's CEHM lane (`research/hunt_2026-12-21/cehm/README.md`), without a table. The code itself: WAINUT / lccompany (1899) and OrjanLax345 (1900). The DECODE list has no record for Camacho, Zamacona or CDLIV. **Not checked:** HCPortal, Narváez's book of 2019, biographies of Limantour, and studies of the 1910 conversion.

## Images
Example: [33.229](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1910/33/229/CDLIV.2a.1910.33.229.0001.jpg). Public viewer, no login; "Todos los derechos reservados". Linked, not copied.
