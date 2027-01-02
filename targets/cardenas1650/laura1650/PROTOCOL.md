# Protocol, written before any value is assigned (1 January 2027)

## What is known before starting
- AGS, Estado, legajo 3605 (Genoa, 1650). Diego de Laura, secretary of the embassy at Genoa, to Pedro Coloma, secretary of the Council of State, 18 March 1650.
- 3605,103 is a cipher duplicate (PARES 3679283); its clear letter of the same day is 3605,102 (PARES 3679276).
- 3605,107 is a cipher duplicate (PARES 3679325); its clear letter of the same day is 3605,106.
- Seen before this protocol: the first image of 103 and of 102 (to see where the cipher is and to check the subject), and thumbnails of 103 images 2-4 and 107 images 1-4. About 40 groups of 103, line 02-05, were read and set against the first sentence of 102, only to see whether the table B of Cárdenas/Caracena 1650 or the onate1648 key reads them: neither does (the same signs give other values). No value was written down. Nothing of 107 or 106 was read.

## Plan
1. **Copy the cipher** of 103 (image 1) and of 107 by shape (`transcripcion/cifra_103.txt`, `cifra_107.txt`), and commit both before any value is assigned.
2. **Copy the clear text** of 102 for the part that image 1 of 103 covers (`transcripcion/claro_102.txt`). It is the learning text.
3. **Build the table** from 103 (image 1) against 102 only (`analisis/tabla.tsv`), and commit it. After that commit it is frozen.
4. **Compare** the frozen table with every published key of 1640-1652, including juanjose1650, onate1648 and the table B of Cárdenas 1650 as Caracena's letters extend it (`/Volumes/Extreme SSD/CartasCaracena1650/analisis/tabla_v2.tsv`). If one of them is the same key, say so and stop: it is not a new key.
5. **Copy the clear text** of 106 (`transcripcion/claro_106.txt`) only after the table is frozen.
6. **Held-out test:** apply the frozen table to 107 and compare the result with 106.

## Held-out test (107 against 106)
- The same measure and rules as in the Briceño 1647 project (github.com/coforfe/carta-briceno-1647, `resultados/protocolo.md`):
  - both texts normalised: lower case, no accents; u=v, i=j=y; h dropped; ç=z; double letters made single; spaces and punctuation dropped;
  - a sign with no value, or a null, gives nothing;
  - measure: letters of the cipher part of 106 matched in order by the table's output (`difflib.SequenceMatcher`, autojunk off, sum of matching blocks), divided by the letters of the cipher part of 106.
- **Control 1:** the values of the frozen table shuffled among its signs, 200 times, seed 1650.
- **Control 2:** the same measure on Cyphersolver's `briceno1645` copy, key and text of the time.
- **Pass:** at least 0.80 and above every shuffled key. **Refuted:** under 0.60, or not above the best shuffled key. **In between:** weak. The table is not changed to pass.

## Count
- Whole words of the clear copies (as in Briceño 1647): (a) 107 with the frozen table; (b) 103 image 1; (c) all the cipher read, after any value added once the test has been run, each with its reason.
