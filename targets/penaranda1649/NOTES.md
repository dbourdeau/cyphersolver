# penaranda1649: extension K2c of the Albornoz embassy cipher, from the Count of Peñaranda's letters of 1649-1650 (AHNOB Osuna)

Status: in progress. **Key extension, frozen and measured once, not read: every letter used in the measure already carries its decipherment of the time.** One letter that has none, letter E of PARES 3939339, is **read in part** (850 of 897 sure words, 94.76 %, on 23 Dec 2026; 76.0 % on 9 Dec; under the 95 % bar; `letter_E2/`). A passage of it was printed in 1885. The sign values added for it (K2d) passed one pre-registered test as a whole on the letter of 30 April 1650, **not fully blind** (thumbnails had been seen before they were frozen); 4 of the 21 signs are validated by the rule, the other 17 stay **proposed, not validated**. An earlier per-sign test failed as first written and was amended after the result was seen. Class: not read (decoded, not read) for the key and the measured letter. Method: key recovered based on adjacent plaintext. No `reading_review` is recorded and none is claimed.

Credit: Archivo Histórico de la Nobleza (Toledo), fondo Osuna, via PARES (« Origen de los datos: Ministerio de Cultura »; images consulted, **none in this folder**; text transcriptions with unit and image numbers only). The decipherments of the time that accompany each letter are the reference. The base cipher K2 is `targets/albornoz1648` (Brice Dudout, merged); this folder only extends it. Transcriptions, K2c and measure: Brice Dudout with Claude agents.

## What this is

K2c is the K2 table (cipher of the Albornoz embassy, 1648-49) plus the K2b additions of `albornoz1648` plus about thirty values and codes read off the alignment of cipher and contemporary decipherment in the Count of Peñaranda's letters of Nov 1649 - Apr 1650. The frozen file `keys/K2c_penaranda1649_FROZEN.tsv` has 150 entries. New relative to K2, K2b and K1 (31): v = b, 22 = y, po = yo, l45-l47 = tra, tre, tri, 551 = qua, fa/fe/fo = cha/che/cho, ya = ya, 76 = le, 77 = a, 81 = mi, 84 = mu, 207 = señor, ran = rey, Vin and 1in = ve (V.E.), sil = su magestad, M = emperador, B = imperio, 170 = paz, fil = francia, Cap = cardenal, alt = archiduque, the sign E = j, 4E = españa, mil = -mente, VS = V.S., 140 = marqués.

**Five values disagree with `albornoz1648`:** 74 = gu (albornoz1648: como, from several glossed frames), 57 = ja (ri), 58 = je (ro), 59 = gi (ru), 26 = fe (qui). They may belong to another hand or year of the same cipher; 74 rests on one aligned word ("seguro"). They are kept as frozen and are not offered as corrections of albornoz1648. In the held-out letter 57 occurs once and 26 once; 74, 58 and 59 do not occur.

## Prior art

- Every letter used has its decipherment of the time in the same unit, so the plaintext is not new.
- Repository (clone 87f0c4ba, 20 Dec 2026): no target on these units. The lead for PARES 3939341 (three Peñaranda letters of Dec 1649) records them as existing decipherments, with K2 as the cipher key; issue #1215 (Brice Dudout, 3 Dec 2026) mentions PARES 3939341, 3939362 and 3993075. Pull requests and issues searched for "Peñaranda Infantado", "Osuna Peñaranda 1649", "K2c", "albornoz1648": nothing on K2c.
- **Letter E is partly in print**: Peñaranda quotes two passages of it (41 words) to Philip IV on 28 Jan 1650, CODOIN 84 (Madrid 1885), p. 470. Volumes 82-84 were searched as OCR on 23 Dec 2026; the full letter was not found in them. Not seen: Lonchay-Cuvelier IV, Séré 2007, editions of the nuncio's and the Venetian dispatches. For the other letters, printed editions were not searched.

## The measure (one, 8 Dec 2026)

- **Freeze.** The key (SHA-256 `5f44e0a095bc4f0d4eed8fefafdb89520fc85e97ec3393fcb54fd67d00893b7d`), the scorer `tools/k2c.py` (`73d0cef29399c44fc05da91ff662cbb5d2ccaba06e80ce8481c04f019fc59de8`) and the rule are in `PREREG-K2c.md` (French working file; SHA-256 `46149efe9fb4df180e6b687d36c8619dfc283234983105166a7dceeb4587820d`), timestamped by DigiCert (RFC 3161) on **8 Dec 2026 at 21:50:43 GMT**, before PARES 3939349 was opened. `openssl ts -verify` against `PREREG-K2c_DigiCertTrustedRootG4.pem` returns OK. So the freeze left the machine before the measure, as in #1014.
- **Portion.** Fixed by the PREREG: the first letter of PARES 3939349 (OSUNA,CT.12,D.1) whose cipher has a decipherment of the time in the same unit: Peñaranda to the Infantado, Brussels, **5 April 1650**, cipher images 02-07 (133 lines, 2080 tokens), decipherment images 08-11. Cipher transcribed and hashed before the plain copy was read; hashes of both transcriptions recorded locally 9 seconds before the measure (`mesure-K2c/HASHES-avant-mesure.txt`, not timestamped).
- **Rule.** Score = LCS of the decoded text with the normalised plain copy, over its length (3214 letters; v/u, i/y/j, h, ç/z folded, doubled letters collapsed; tokens absent from the key decode to nothing). Controls: 200 keys with the letter values permuted (codes kept), seed 20261208. Pass: score >= 0.85 and >= best control + 0.30.
- **Result** (`mesure-K2c/MESURE-K2c.txt`): **0.881**; controls median 0.456, 99th percentile 0.484, **best 0.487**. Criterion met. Content (decipherment): the Duke of Lorraine and the conditions offered for peace with France.
- **What it shows.** K2c as a whole (K2 and K2b included) decodes a letter it was not built on, in the same cipher family, to 0.881 of the plain copy. It does **not** isolate what the extension adds: a baseline with K2 + K2b alone on the same letter was not computed, and the measure is not repeated.
- **Training material** (in sample, not a measure; `training/`): four letters of PARES 3939339 (OSUNA,CT.11,D.4: 13 Nov, Nov, 1 Dec p. 51 and 4 Dec 1649) aligned on their decipherments; replay scores of K2c on them: 0.971, 0.920, 0.947, 0.932. The 3 Dec alignments on PARES 3939341 are not filed.

## Letter E, second reading (23 Dec 2026)

Values K2d, read off the letter of 5 April 1650 and frozen before the letter of 8 May 1650 was opened, plus a second blind transcription of letter E. On the letter of 8 May (transcribed blind) K2c+K2d scores 0.8685, best of 200 permuted keys 0.454, K2c alone 0.8589. The per-sign criterion failed as first written (a recall score favours long values); an amended one, written after that result, is met in sample. Details, corrections (*Su Magestad* had been read *Francia* twice) and the doubt on author and addressee: `letter_E2/reading_E2.md`. K2c and its measure are unchanged.

**Third step, same day.** Five values still lacked two glossed words. The glossed letter of 16 April 1650 was read for them under a rule hashed before: none is attested, and the count does not move. The letter of 30 April 1650 was kept for a test of K2d by another agent (next section). CODOIN 84 names the author (Schwarzenberg), the addressee (the Archduke) and the date (24 Nov 1649).

## Test of K2d on the letter of 30 April 1650 (23 Dec 2026, evening)

**Not fully blind:** the agent that proposed K2d had seen thumbnails of this letter before the values were frozen. The rule (`letter_E2/PREREG-VALIDATION-3004.md`) was run once, by another agent that had not seen the letter, with two new model readers: one copied the cipher by shape (images 25, 26 and top of 29; 45 lines, 722 tokens), the other the decipherment of the time (images 27-28). Neither saw the other's part, and both files were hashed before the measure. Hashes are local, with no outside timestamp.

| key | precision | recall | F |
|---|---|---|---|
| K2c alone | 0.9421 | 0.7911 | 0.8600 |
| K2c + K2d | 0.9412 | 0.8126 | **0.8722** |

- **K2d as a whole: passes.** 200 keys with the K2d signs permuted among themselves, best F 0.8705, 0.8710 and 0.8702 (seeds 20261224, 1, 2); with the codes permuted too, 0.8693, 0.8646 and 0.8676. The margin over the best control is small (0.0012 at the least), because only 8 of the 21 signs occur in the letter.
- **Validated by the rule (4):** figure-eight 8x = e (7 occurrences), looped 3 = p (12), tall v = b (3), pu = yu (2).
- **Not validated (2):** pa = ya (2 occurrences, rank 2), and Y4 = punctuation (14), which decodes to nothing and so cannot beat its own mask.
- **Not tested (15):** 8xa and 8xu occur once; 8xe, 8xi, 8xo, cg, 11, 7, "(", ")", 5, 32, fi, dal and fol do not occur. They stay proposed.
- **Seen after the score, nothing recomputed.** pu = yu rests on one real word, *ayudarse*: its other occurrence is a doubtful token (pu or pa) before the closing words in clear, and it matches the gloss by chance. pa is right once (*ya estan*) and is a paragraph sign the other time. The one 8xu, marked doubtful, stands where the gloss has *haçer*, so it does not support hu.
- **Fixed before the images were opened, in `measure_3004.py`:** no trimming of the gloss, whose closing lines are in clear in the letter (this lowers the recall of every key); and two sets of controls, because the protocol and the header of `K2d_FROZEN.tsv` differ on whether codes are permuted. The script was tried first on the letter of 8 May, already measured: there K2d does not pass this rule (F 0.9014 against 0.9024 for K2c alone).

The count of letter E is unchanged (850 of 897): the rule that fixes it does not use this letter. The portion is now used up. Output: `letter_E2/MESURE-3004.txt`.

## Declared deviations

- Inventorying PARES 3939349 showed pages in clear and decipherment pages as thumbnails before the cipher was transcribed (no continuous reading); the decipherment was not read word by word before the cipher transcription was hashed.
- The digit 4 of this hand resembles 9 in two-digit numbers; read as 4, partly guided by the ranges of the key.
- The decipherment of the time is very cursive: several illegible words were left out of the reference, which was not planned in the PREREG and tends to raise the score.
- Training transcriptions by one agent each, without a blind second reading; ambiguities frozen as chosen (g = y, 4 = s, 551 = qua, el = es, Cap = cardenal).
- Tokens absent from the key (7, 11, si, xo, 206, 64, 56, pa, fi...) decode to nothing in the held-out letter; some key/plain gaps seen afterwards were not corrected: the "Duque" of Lorraine does not decode (code unidentified), "Bautista" decodes as "batorte".
- Model readers only, no human second reader.

## Replay

`python3 -I replay_penaranda1649.py` (standard library) checks the recorded hashes, that the SHA-256 of the PREREG is the imprint inside the timestamp request and reply, re-runs the frozen scorer on the held-out letter with 200 controls and confirms the output is identical to `MESURE-K2c.txt` (0.881, best control 0.487). It replays the measure of 8 Dec 2026; it is not a new one.

## Files

`profile.json`, `NOTES.md`, `keys/K2c_penaranda1649_FROZEN.tsv`, `tools/k2c.py`, `PREREG-K2c.md`, `PREREG-K2c.tsq`, `PREREG-K2c.tsr`, `PREREG-K2c_DigiCertTrustedRootG4.pem` (the public root certificate), `mesure-K2c/` (held-out cipher and plain transcriptions, hashes, result), `training/` (eight transcription files), `letter_E2/` (second reading of 23 Dec 2026: rule, blind transcriptions, values K2d, replay, text), `letter_E/` (first reading, superseded: transcription of letter E, raw decode with the frozen key, post-freeze sign hypotheses, partial reading), `replay_penaranda1649.py`, `SHA256SUMS`. Text only; nothing derived from an image. The reading of letter E is not covered by the measure: it was made after it, with the key unchanged (sha256 5f44e0a0...893b7d), and nothing in it was timestamped.

## Remaining gaps

- K2c values that disagree with `albornoz1648` (74, 57, 58, 59, 26) - blocker: workable; a gloss in another letter would decide whether they are another hand or errors.
- signs left open in `albornoz1648` (underlined A, 124, the cross-11) are not in these letters - blocker: no-key-material.
- letter E of PARES 3939339 (images 63-69) has no decipherment of the time in its file - blocker: workable; read in part at 94.76 % sure words (`letter_E2/reading_E2.md`). The earlier statement that no glossed piece shares its sign forms was wrong: the letter of 5 April 1650 does. Five values remain without two glossed words (5, 8xo, 8xu, pu, ul); the letter of 16 April 1650 did not settle them. The letter of 30 April 1650 is now used (see its section). Lead: a copy enclosed in Peñaranda's letters, which CODOIN 84 prints from Simancas, Estado, leg. 2073; not seen, and nothing has been requested.
- what K2c alone adds over K2 + K2b on the held-out letter is not isolated, and no second reader has checked the transcriptions - blocker: workable; a K2 + K2b baseline on the same letter, or a fresh letter under a new PREREG.

## Escalation

- [x] siblings - the letters of PARES 3939339, 3939341 and 3939349 were inventoried; the Grana letters of 1650 (PARES 3939362) use another numeric key and are not here.
- [x] clear-pages - every letter used has its decipherment of the time; the measure is made against it.
- [x] known-keys - K2 and K2b of `albornoz1648` are the base; K1 of the Rome 1643-45 family is behind them.
- [ ] print - CODOIN 82-84 searched for letter E (one passage printed, vol. 84 p. 470); Lonchay-Cuvelier IV and the Venetian and nunciature dispatches not seen (open avenue).
- [n/a] key-rebuild - the extension is read off aligned pairs, with the base key given.
- [n/a] retry - no second measure on the held-out letter, by the rule of the PREREG.

## Next

A K2 + K2b baseline on a fresh letter of the same series under a new PREREG; a gloss that settles 74, 57, 58, 59 and 26; a second reader of the held-out transcription.

Prepared with Claude agents.

## Another witness: AHN ESTADO,1152 (1 January 2027)

Images 3-8 of AHN ESTADO,1152 (PARES 7326432, Peñaranda to Castel Rodrigo) carry this cipher with a decipherment of the time in the margin (`research/estado1152_penaranda`, Brice Dudout, #5863). The K2c table, unchanged, gives 291 of 328 places on lines 4-23 of image 8 (review count; 294 of 381 on the whole page, where the margin of lines 1-3 is torn). Possible additions, not tested: 177 = para, tin = todo, 19 = m, o = u.

## Another witness: Cárdenas, London, autumn 1650 (1 January 2027, issue #5969, coforfe; note only, no value or count changed)

Letters 1-10 of `targets/cardenas1650` use this key and have a decipherment of the time. Checked in the review in the files of that folder, not on the images: 105 signs have a value in both tables, 100 agree (6, 74, 75, fo, xe differ).

- **8xo = ho:** five places, four words (*hostilidad* twice, *homicidios*, *ahorcados*, *Orcades*), none against. It meets the rule of `letter_E2/REGLE-E3.md`. *hombres* and *ho* would become sure: 852 of 897 (94.98 %).
- **8xu = hu:** three places there (*huviera*, *humillaba*, *hubo*) and one against (*hara*, where the sign may be xa). With *huviessen* of 16 April: four for, one against. The doubtful sign at 26.12 of 30 April (8xu or 8xa, gloss *haçer*) would be a second against, and then the rule is not met (two of six). Both signs need a look at the image: u or a. If they are xa, 855 of 897 (95.3 %).
- **The open values 57, 58, 26 and 74:** 57 = ja (9 places), 58 = je (4) and 26 = fe (6) are the same there. 74 is *como* at 10 places, as in `albornoz1648`, not *gu*. 59 does not occur.
- **177 = para (21 places), 19 = m (14) and tin = todo(s) (9)**, listed above as not tested, have these values there too.
- New word signs: 153 *orden* (4 places), 180 *quanto* (4), 179 *quenta* (1), hac *haviendo* (1), p = x (4, one against).
