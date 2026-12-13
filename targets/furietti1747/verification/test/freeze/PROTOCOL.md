# Frozen test plan: does the DECODE key R8371 fit the cipher letters R8374, R8376 and R8380 (BL Add MS 20681)?

Written 11 Dec 2026 by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project, before any letter
was decoded with the real key. Local only.

## Material
- Key: DECODE record 8371 ("Add-MS-20681_1", British Library Add MS 20681, 1745-1747), one photograph of a large
  folded key sheet (img38724). Read twice: reading A (this agent, `keyA/key_A.tsv`) and reading B (a blind helper agent,
  Claude Opus 5.5, `blind_helper/key_B.tsv`). Every visible code number agreed; the differences (spelling of abbreviations,
  Tuttavia 5056, the three month numbers, the codes whose last digit is in the binding fold) were settled on the image
  into `key_settled.tsv`. Codes with a hidden last digit are `unread` and not used; 15 codes whose last digit both
  readers saw only as a trace are `probable`.
- Letters: DECODE records 8374, 8376 and 8380 (Rome, 1 Aug 1747), same volume. Reading B exists (blind helper); reading A
  will be made after this freeze and the two settled on the image, without decoding. The settled files are measured.

## Exposure before the freeze (stated honestly)
- This agent looked at small previews of all nine letters of the volume and read about one line of R8380 at reading size
  while checking the cipher signs; it saw the clear words in R8380 (e.g. "creatura", "conviene", "credo"). It did not
  decode any letter with the key. The helper's letter transcriptions were used only for the null calibration below,
  with shuffled keys (`calibrate.py`, output `calibration.txt`).

## Fixed decoding rules (`decode.py`)
- The cross- or H-shaped sign of the letters is the digit 4 (the key's nulls and punctuation are 4-groups).
- Within a cipher run (clear words and page breaks end a run): `4d4` = punctuation (434 colon, 494 full stop,
  404 new chapter, others as the header); `4` and `44` alone = nulls; `5` opens a 4-digit code word; all other digits
  are read in pairs through the decipher strip at the foot of the key. Struck signs are dropped; for a doubtful sign the
  first reading is used. Unknown groups are left as `<group>`.
- Where the key gives one number to two words (5086 Qualche and Bisogno), the first entry in sheet order wins.

## Measurement (`measure.py`, run once on the settled transcriptions of the three letters pooled)
- Decode with the settled key. Split the decoded cipher text at punctuation, clear words and unread groups; letters only,
  j=i, v=u. Coverage = share of decoded letters covered by non-overlapping words of at least 4 letters from the fixed
  Italian list `lex_italian.txt` (7,207 words, built 28 Nov 2026 for the Carpi test), maximised by dynamic programming.
- Null: 1,000 keys made by shuffling the plaintext values among the two-digit groups and, separately, among the code
  words (seeds 1-1000).
- **Pass mark, fixed now:** coverage at least 0.45 AND above all 1,000 shuffled keys. Calibration (minimum word length 4):
  shuffled keys on the helper's transcriptions mean 0.19, 99th percentile 0.27, max 0.27 (200 keys); a positive control
  (an Italian passage written for the purpose, enciphered with this key) 0.66-0.68. The bar 0.45 lies between.
- Secondary, reported but not part of the pass mark: coverage per letter; and whether the decoded text reads as Italian
  sentences that join the clear words of R8380. Fluent nonsense counts as a miss.
- A pass says the key fits these letters. It does not by itself give a strict read share: words will be counted
  afterwards by hand, cipher words only, holes as holes.
