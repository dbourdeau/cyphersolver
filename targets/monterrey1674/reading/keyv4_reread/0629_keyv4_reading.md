# 0629: Monterrey to Villahermosa, 29 June 1674 (folio 188, image 192R): re-read with key v4

Reader W4 (Claude Opus 5.5, AI agent), 20 Dec 2026. Input: `helper/w4/0629_keyv4_decode.txt`, made by `scripts/decode.py` with `verification/key_v4.tsv` (frozen 20 Dec 2026; passed held-out test H5, 0.8464) applied unchanged to the same blind transcriptions as `decryption/0629.txt` (bare_R1 + bare_R4: `transcription/raw/0629_192R_R1.tsv`, `0629_192R_R4.tsv`). Started from the key v3 reading `reading/0629_reading.md` (W3a, 3 Dec 2026) and changed only what key v4 changes; every other word, bracket and note is the key v3 reader's. The codes whose value differs between key v3 and key v4 were found by aligning the two decodes group for group (`helper/w4/diffdec.py`). No image opened for this re-reading; no period decipherment used.

These key v4 values fit nowhere in this letter and are not used: 153 "ince" and 130 "comte". Each such word is marked `emend`, with the key v3 value kept.

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 93 | 79 | 5 | 0 | 9 | 0 | 32 | 12 | 1 |

Group counts are from the key v4 decode header. Word counts are from `reading/W3/count_words.py` run on this file; on the key v3 reading the same script gives 34 / 10 / 1.

Changes from the key v3 reading: plain to departure: principe (192R l14; 153 = "ince" in key v4) and conde (192R l15; 130 = "comte"). Nothing else changes; the decode counts are the same as with key v3.

## Text

{clear, l1-10: Ayer mañana escrivi a V.E., que haviendo los enemigos marchado para alojar en Cambron, V.E. diesse aviso dello a todos los Governadores de la Provincia de Flandes y Arthois, y tuviesse prevenidos los dos Regimientos de Holanda, que estan en Terramunda y Gante para marchar ... hemos convenido, en que el Regimiento de Marignian, que esta en Gante, marche azia la Villa de}

**192R l11** diesmude y el que esta en

**192R l12** «aquella»[supplied: final a; decoded "a que ll"] uilla a la [?: 56 (l) alone; perhaps for "de"] ypre «haziendo»[disp: chose b (143 haziendo; a 193, a null in key v3)] remplazar el «del»[disp: chose b (m = l; a ~m pe)]

**192R l13** dicho «Marignian»[emend: u→n, 70 read "n" once in key; the clear text names the regiment of Marignian] con el regimiento que esta en

**192R l14** «Terramunda»[disp: chose a ("l 86" = n da; b read the same strokes as 186 uilla)] donde el «principe»[emend: key v4 gives 153 = "ince" (from French "prince"); "ince" makes no Spanish word here; key v3 value principe kept] «hara»[disp: chose b (~a ha)] entrar «otro»[emend: o→otro, key value of ~94 probably "otro" (also 0509 160R l15)] de su

**192R l15** exercito el qual mandara V.E. al «conde»[emend: key v4 gives 130 = "comte" (French); key v3 value conde kept] de «Anape»[name not identified; reader a adds a group 1293, which reader b reads as two groups 12 93] «reciua»[disp: chose b (12 re, 93 ci, 21 ua)]

**192R l16** y «aloje»[emend: se→je; key v3 gives ~17 = se ("alose"), which does not read; sense: quarter]

{clear: Advirtiendo a V.E. que el Principe embiara aun quatro Compañias a Gante del Vizconde d'Ahanre? ... al Baron de Rocca, q[ue] en}

## Where the cipher breaks down
It does not. The one doubtful spot is still "a la l ypre" (l12), where a lone l stands between "la" and "ypre".

## English summary
Unchanged in sense: the regiment of Marignian marches from Ghent towards Dixmude (Diesmude); the regiment now there goes to Ypres; Marignian's regiment is replaced by the one at Dendermonde (Terramunda), where the Prince [of Orange] will put another of his own army, which Villahermosa is to order a count "de Anape" (not identified) to receive and quarter. "Diesmude", "Principe" and "exercito" now rest on key v3 values instead of proposals; "aloje" still rests on sense.
