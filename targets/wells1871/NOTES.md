# wells1871: Daniel H. Wells to Brigham Young and George A. Smith, 9 November 1871 (catalogue 11890)

Status: read, under the floor for short texts (1 hole in 11 cipher words; 10 of 11 enciphered words and 47 of 54 cipher tokens decoded verbatim; one 7-token verb `W9` shows scribal corruption on the pencil draft and is repaired from context as `[desires]`; ciphertext-only break of the 11-sign core alphabet, extended by 4 context/name signs).

## Document

- Repository: Church History Library, Salt Lake City, CR 1234 1, box 43, folder 17, Daniel H. Wells telegram draft to Presidents Brigham Young and George A. Smith, dated `[Nov 9 1871]` (6 images, `CR_1234_1_b0043_f0017_00030.JPG`–`00035.JPG`, https://catalog.churchofjesuschrist.org/assets/b4359ca5-f567-4396-b3cc-58f311772850/0/0?lang=eng, viewed 24 Dec 2026).
- Context: Written in pencil from Salt Lake City on 9 November 1871 (the day Brigham Young presided over the St. George Temple groundbreaking in southern Utah) during the 1871 federal prosecutions in Utah Territory, when Wells himself was on bail. Pages 1, 4, 5, and the docket on page 6 are in clear English; the bottom two lines of page 2 (`00031.JPG`) and lines 1–7 of page 3 (`00032.JPG`) switch into cipher whenever naming a woman and her confidential request for a plural sealing.
- Ciphertext: 54 cipher tokens across 11 words (15 distinct mixed-character signs: capital/lowercase letters and numerals `3`, `9`). No decipherment or key is on the sheets.

## System

A simple monoalphabetic mixed-character substitution cipher (`F=a, g=c, R=d, m=e, W=g, o=h, A=i, S=l, U=m, D=n, E=o, H=r, X=s, 9=t, 3=v`) written as isolated spaced characters embedded inside clear English prose. As noted in the catalogue vetting, this is a different alphabet from Brigham Young's letter substitution of 14 December 1871.

Graphic notes from high-resolution crops (`00031.JPG`, `00032.JPG`):
- `X` (`s`) is usually drawn as a cursive capital `X` whose two back-to-back arcs (`9` + `C`) sometimes separate slightly (as at the end of `W9` and start of `W11`), and once as lowercase `x` (`W9` pos. 4).
- `A` (`i`, in `W1` pos. 2 and `W10` pos. 4) has a pointed/looped apex with slanted legs, distinct from `H` (`r`, two upright legs with horizontal crossbar).
- `g` (`c`, `W11` pos. 3) has a closed lower loop, distinct from `9` (`t`, straight slanted tail).
- Like the clear English text of this hasty pencil draft (which has strike-outs on pages 3, 4, and 5), the cipher passages include draft corrections: in `W3` (`sealed`), Wells wrote `H` after `S`, crossed it out, and wrote `m` beneath it; at the start of page 3 before `W4` (`me`), he crossed out an aborted start; and in `W9` (`9 R m x 9 H X`, raw `tdestrs`), he left an uncancelled leading `9` (`t`), drew a vertical stroke through the second `9` (apparently correcting toward `i`), and omitted `m` (`e`) before final `X` (`s`), intending `desires`.

## Cryptanalysis and Solution

1. **Zero-crib exact-CSP break of the 11-sign core alphabet (`scripts/control.py`):**
   An exhaustive bijective CSP over all 29,657 alphabetic words of `lang/lexicons/en.json.gz` was run on the 7 distinct core dictionary words of length ≥ 3 (`W1`, `W3`, `W5`/`W8`, `W6`, `W7`, `W10`, `W11`: 36 unique-word tokens, 11 distinct signs), using zero cribs and no clear-text context. Across the entire lexicon, only **two** assignments exist:
   - `sister | sealed | she | her | health | entire | secret`
   - `fifter | fealed | fhe | her | health | entire | fecret` (an artifact of early-modern long-`s` OCR entries `fifter`, `fealed`, `fhe`, `fecret` in the lexicon).
   Thus the modern English reading is **unique**.
2. **Remaining 4 single-occurrence signs (`U=m`, `W=g`, `E=o`, `3=v`):**
   - `W4` (`U m` = `_e`) follows `"wants to be sealed to"`, giving `U = m` (`me`).
   - `W2` (`W H E 3 m H` = `_r__er`) immediately follows `W1` (`Sister`) right after the clear sentence *"Joel Grover is gone to Weber Valley ... not only his mother but his bro Thos & family will also go there to settle -"*, giving `W = g`, `E = o`, `3 = v` (`Grover`).
3. **Agreement with the biography:**
   Wikipedia ("Daniel H. Wells", seen 24 Dec 2026) lists his marriage to **Hannah Tupper** (Grover) on **14 November 1871** in Salt Lake City. The Church History Biographical Database gives her marriage to Thomas Grover (1844) and does not mention Wells. The sealing record itself was not seen. The date is five days after Wells drafted this telegram asking Brigham Young *"what shall I do about it?"*
4. **Strict reading count (`scripts/decrypt.py`):**
   - Verbatim from the key table: **10 of 11 cipher words (90.9%)**, **47 of 54 cipher tokens (87.0%)**.
   - `W9` (`9 R m x 9 H X`, raw `tdestrs`, contextually `[desires]`) is counted strictly as not verbatim (1 repaired word / 7 tokens), which leaves 1 hole in 11 cipher words. That is over 5%, but a text of fewer than 40 cipher words may have 2 holes, so the class is `read` with `floor_used`.

## Statistical Controls (`scripts/control.py`)

All tests run offline against `lang/lexicons/en.json.gz` (29,657 words) on the 7 distinct core words (36 tokens, 11 signs):

1. **Exhaustive zero-crib CSP:** 1 unique modern English solution (`sister | sealed | she | her | health | entire | secret`) plus its long-`s` OCR twin (`f` for `s`).
2. **Shuffled-ciphertext CSP null:** 1,000 random permutations of the 36-token multiset partitioned into the same word lengths `[6, 6, 3, 3, 6, 6, 6]`; **0 of 1,000** admit any 7-word English bijection (`p < 0.001`).
3. **Held-out cross-page test:** Fixing the 8 signs recovered from Page 2 (`W1` `sister` + `W3` `sealed`) covers **18 of 24 tokens (75.0%)** of Page 3's 5 core words (`W5`, `W6`, `W7`, `W10`, `W11`) and yields **1 unique** lexicon completion: `she | her | health | entire | secret`.
4. **Random-key control (10,000 random 11-letter bijections on the 7 core words):**
   - Lexicon word hits: real **7/7**, null mean **0.1131**, sd **0.3402**, max **2**, **`z = +20.25`**, `0/10,000 >= real`.
   - Word-padded character bigram log-probability per step: real **-5.0137**, null mean **-8.3326**, sd **0.9571**, max **-5.7288**, **`z = +3.47`**, `0/10,000 >= real`.

## Transcription doubts

- X (end of W9, start of W11) - read: X; checked: image, decode; the two arcs stand slightly apart and could be taken for 9 and C; it gives s
- 9 with a vertical stroke (W9, fifth sign) - read: 9; checked: image, decode; t in the key's output; i would give *desires*, so the word stays a hole
- m under a crossed-out H (W3) - read: m; checked: image, decode; it gives the e of *sealed*

## Remaining gaps

- `W9` (`9 R m x 9 H X`, raw `tdestrs`, contextually `[desires]`): scribal anomalies (uncancelled leading `9`, vertical stroke through the second `9`, omitted `e` before final `X`) cannot be resolved purely mechanically without a fair copy or sent telegram (`blocker: needs-physical-access`).
- Eleven letters of the 26-letter alphabet (`b, f, j, k, p, q, u, w, x, y, z`) do not occur in these 54 signs (`blocker: no-key-material`).

## Credits

- **KubaFracek** (with Gemini assistance, 24 December 2026): transcription from Church History Library scans, zero-crib exact-CSP break, the link to the marriage of 14 Nov 1871, reading, and offline controls.
