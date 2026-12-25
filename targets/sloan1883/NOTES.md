# sloan1883: A. C. Sloan to a lodge brother, Las Vegas, New Mexico, 28 December 1883 (catalogue 11893)

Status: read in full (6 of 6 enciphered words, 34 of 34 cipher signs; ciphertext-only break).

## Document

- Repository: Huntington Library, William G. Ritch Papers, WGR R6-D233, digitised in the University of New Mexico Digital Collections (`ritchpapers`, item 1953, https://nmdigital.unm.edu/digital/collection/ritchpapers/id/1953; IIIF image `https://nmdigital.unm.edu/iiif/2/ritchpapers:1953/full/full/0/default.jpg`, viewed 24 Dec 2026).
- Sender and date: A. C. Sloan, signed `D D G S` (District Deputy Grand Sire of the Independent Order of Odd Fellows, I.O.O.F.), writing from Las Vegas, New Mexico Territory, on 28 December 1883 — four days before the 1 January 1884 password turnover — to an unnamed lodge brother (`Dear Sir & Bro`, preserved among the papers of William G. Ritch, Secretary of the Territory of New Mexico in Santa Fe).
- Content: One clear English letter introducing two confidential Odd Fellows passwords and their accompanying ritual explanations:
  - `A T P W for 1884.` (Annual Traveling Password): two enciphered words (4 and 5 signs).
  - `Explanation`: one enciphered word (7 signs).
  - `S A P W` (Semi-Annual Password): two enciphered words (3 and 5 signs).
  - `Explanation`: one enciphered word (10 signs).
- Total ciphertext: 34 symbol tokens across 6 word-spaced groups, using 16 distinct geometric/symbolic signs. No decipherment or key is written on the page.

## System

A simple monoalphabetic symbol substitution cipher (16 distinct signs recovered from this letter, 1-to-1 with 16 English letters; word boundaries preserved by whitespace). Although the archival catalogue describes the signs as "Masonic secret code", the sender's title (`D D G S`, District Deputy Grand Sire), the abbreviations `A T P W` (Annual Traveling Password) and `S A P W` (Semi-Annual Password), and the recovered plaintext confirm that this is an Independent Order of Odd Fellows (I.O.O.F.) official password circular.

Two minor handwritten graphic variants occur on the scan and are resolved unambiguously by both shape and cross-word constraints:
- The fourth sign of `cheer` (`O` = `e`) carries a small right-base pen tail from the pen lifting toward the following `SPIRAL`, matching the preceding open oval `O` (`e`).
- The second sign of `fraternity` (`SPIRAL` = `r`) is the same concentric double-circle/spiral used four other times (`cheer`, `our`, `great`, and position 6 of `fraternity`), with slightly heavier ink fill in its center.
- The third sign of `welcome` (`ARCH` = `l`, a wide slanted open-bottom arch) is visually distinct from the narrow upward chevron `CARET` (`o`, in `welcome` pos. 5 and `our` pos. 1).

## Cryptanalysis and Solution

Recovered ciphertext-only with zero cribs and no external key card (`scripts/control.py`):

1. All 34 cipher tokens across the 6 word-spaced groups were transcribed from the full-resolution UNM IIIF scan (`transcription.txt`).
2. An exhaustive backtracking constraint-satisfaction search (CSP) over all 29,657 alphabetic words of the repository English lexicon (`lang/lexicons/en.json.gz`) tested every possible bijective mapping from the 16 signs to `a-z` that decodes all 6 words to valid English words simultaneously.
3. Exactly **one** bijective solution exists across the entire lexicon:
   - `A T P W for 1884`: **`what cheer`**
   - `Explanation`: **`welcome`**
   - `S A P W`: **`our great`**
   - `Explanation`: **`fraternity`**

Historical and semantic consistency provide an independent check on the purely lexical break:
- "What cheer" is the classic English and New England greeting whose standard gloss is literally "welcome" (famously associated with Roger Williams and widely used as a 19th-century Odd Fellows lodge name, e.g., What Cheer Lodge).
- "Our great" paired with the explanation "fraternity" directly names the Odd Fellows brotherhood ("our great fraternity").

## Statistical Controls (`scripts/control.py`)

All tests run offline against `lang/lexicons/en.json.gz` (29,657 words):

1. **Exhaustive zero-crib CSP uniqueness:** 1 exact 6-word bijective English solution on the real ciphertext (`what cheer / welcome / our great / fraternity`).
2. **Shuffled-ciphertext CSP null:** 1,000 random permutations of the 34-token multiset partitioned into the same word lengths `[4, 5, 7, 3, 5, 10]`; **0 of 1,000** admit any 6-word English bijection (`p < 0.001`).
3. **Split-half held-out cross-validation:** The two halves share 5 sign types (`BOX=a`, `CARET=o`, `O=e`, `SPIRAL=r`, `Z=t`).
   - Fixing the 10 signs recovered from Half 1 (`A T P W`: `what cheer` / `welcome`) covers **12 of 18 tokens (66.7%)** of Half 2 (`S A P W`) and constrains Half 2 to **1 unique** lexicon solution: `our great fraternity`.
   - Fixing the 11 signs recovered from Half 2 (`S A P W`: `our great` / `fraternity`) covers **8 of 16 tokens (50.0%)** of Half 1 (`A T P W`) and constrains Half 1 to **1 unique** lexicon solution: `what cheer welcome`.
4. **Random-key control (10,000 random 16-letter bijections on the real ciphertext):**
   - Exact English lexicon word hits: real **6/6**, null mean **0.0656**, sd **0.2492**, max **2**, **`z = +23.81`**, `0/10,000 >= real`.
   - Word-padded character bigram log-probability per step (trained on `lang/lexicons/en.json.gz`): real **-5.3717**, null mean **-8.3731**, sd **0.6917**, max **-6.3231**, **`z = +4.34`**, `0/10,000 >= real`.

## Transcription doubts

- O (fourth sign of *cheer*, with a small pen tail) - read: O; checked: image, decode; it gives the second e of *cheer*
- SPIRAL (second sign of *fraternity*, heavy ink in the centre) - read: SPIRAL; checked: image, decode; it gives r, as in the four other places

## Remaining gaps

- Ten letters of the 26-letter alphabet (`b, d, j, k, p, q, s, v, x, z`) do not occur in these 34 signs; recovering their symbols requires another I.O.O.F. password circular in the same cipher (`blocker: no-key-material`).

## Credits

- **KubaFracek** (with Gemini assistance, 24 December 2026): transcription from the UNM IIIF scan, zero-crib exact-CSP break, decryption, reading, and offline statistical controls.
