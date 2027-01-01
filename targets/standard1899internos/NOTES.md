# Four personal notices headed INTER NOS in The Standard (London), February 1899 – June 1900 (`standard1899internos`)

Status: read in part (30 Dec 2026). Four connected notices (1 February 1899, 4 September 1899, 6 September 1899, and 11 June 1900), 165 cipher words, 671 cipher letters (24 distinct symbols). Overall, 158 of 165 cipher words (95.8%; 160 of 165 = 97.0% in `docs/_replay.py`, where the split-space tokens `late`/`ly` match verbatim) and 666 of 671 cipher letters (99.3%) match the recovered key verbatim, with 7 word-level holes (5 compositor letter slips and 1 spurious word space splitting `lately` into `zohs zm`, recorded in `slips.tsv`; the author's own spelling `coressponding` on 1 February 1899 is enciphered faithfully letter-for-letter). The three later notices each pass the repository's 95% read bar (`97.6%`, `97.4%`, and `95.7%`), while 1 February 1899 sits at 35 of 38 words (`92.1%`, 3 compositor slips, exceeding the 2-hole short-text floor), so the series is classified `read in part` with external blocker `needs-physical-access`. Excluding the two soft-ink `j/i` glyphs on 6 September 1899 where the image allows two shapes and the shift +14 key established from the rest of the notices settles one (`vojs` and `sjsb`), 156 of 165 cipher words (94.5%) and 664 of 671 letters (99.0%) are unambiguous from the image alone. Key state: recovered from the ciphertext alone. No earlier reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notices

| Issue | Place | Type | Cipher words | Exact (key-settled) | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Wednesday 1 February 1899 (no. 23,275) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 4 lines (`INTER NOS.—`) | 38 | 35 (92.1%) | 35 (92.1%) | 3 | no |
| Monday 4 September 1899 (no. 23,459) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 5 lines (`INTER NOS.—`) | 41 | 40 (97.6%) | 40 (97.6%) | 1 | no |
| Wednesday 6 September 1899 (no. 23,461) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 4 lines (`INTER NOS.—`) | 39 | 38 (97.4%) | 36 (92.3%) | 1 | no |
| Monday 11 June 1900 (no. 23,699) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 5 lines (`INTER NOS.—`) | 47 | 45 (95.7%) | 45 (95.7%) | 2 | no |
| **Total** | | **4 connected notices** | **165** | **158 (95.8%)** | **156 (94.5%)** | **7** | **no** |

## How the cipher works

All four notices use a **forward Caesar shift by 14** (`plain -> cipher` advances fourteen steps in the 26-letter alphabet: `a -> o`, `b -> p`, ..., `l -> z`, `m -> a`, ..., `z -> n`; decoding shifts `-14` or `+12 mod 26`). Word division, hyphens, parentheses, and punctuation are kept (the correspondent typically capitalizes only the opening letter of a notice or occasional sentence and omits subject pronouns in telegraphic style); only the Latin heading `INTER NOS.—` ("between us") and the four calendar figures (`22`, `8`, `21`, `23.`) on 4 September 1899 stand in clear text (wrapped in `{...}` in `transcription_*.txt`).

A worked line (11 June 1900, line 1, letter by letter):

    A i g h   g s b r   m c i   z s h h s f   o b r   t c f k o f r
    M u s t   s e n d   y o u   l e t t e r   a n d   f o r w a r d

"Must send you letter and forward..."

## What was happening

- **A clandestine Victorian correspondence.** Spanning sixteen months in the front-page `PERSONAL, &c.` column of *The Standard* under the discreet Latin heading `INTER NOS.—`:
  - **1 February 1899** (`reading_1899-02-01.md`): *"You were right. she does not intend to give me up but gives me lecture: guessed from yours we were coressponding will keep lette[r]. they go to town shortly. received pin (l[o]vely) money etc. going to dan[c]e friday."* (The writer spelled *corresponding* as *coressponding* before enciphering every letter faithfully.)
  - **4 September 1899** (`reading_1899-09-04.md`): *"Sorry you did not understand message. hope the meeting will not be till after 22 as i am to play in tournament w[h]ich begins 8 and drags on till 21 when there is a dance. We were at che-pstow and tintern last monday. 23."* (A visit to Chepstow and Tintern Abbey in the Wye Valley, plus a two-week September tournament.)
  - **6 September 1899** (`reading_1899-09-06.md`): Two days later, following up on the same tournament: *"Most awf[u]lly sorry but is quite impossible as i have to play mon-tues-and-wed-so i cant even come up for the day-as it is impossible to get out of playing now. Will write by mon."*
  - **11 June 1900** (`reading_1900-06-11.md`): A domestic crisis: *"Must send you letter and forward anonymous one m recd. this morning presumably from. servant saying we had been seen travelling about [late] [ly] in the country occupying same bedroom etc. m and f dont believe it but there is devil of row. think it is eliza."*

## The key

One 26-letter shift rule (`cipher + 12 mod 26`, `key.tsv`), recovered uniquely from the pooled ciphertext letters alone by `derive_key.py` (`shift_+12`: `-2.2404` vs runner-up `revslide_10` `-7.0776` on `en-modern` order-4 LM). Twenty-four of the 26 cipher letters occur across the four notices; only `l` (plain `x`) and `x` (plain `j`) are unattested, and both follow directly from the shift rule.

## Slips of the print

Seven word-level holes across the four notices (`slips.tsv`):
- **1 February 1899 (3 holes):** `zshhst` -> `lettef` (*lette[r]*, compositor set `t` for `f`); `zejszm` -> `lqvely` (*l[o]vely*, compositor set `e` for `c`); `robos` -> `danae` (*dan[c]e*, compositor set `o` for `q`). (The author's spelling `coressponding` for *corresponding* in `qcfsggdcbrwbu` is enciphered faithfully letter-for-letter and preserved verbatim.)
- **4 September 1899 (1 hole):** `kuwqv` -> `wgich` (*w[h]ich*, `u` set for `v`).
- **6 September 1899 (1 hole):** `oktgzzm` -> `awfslly` (*awf[u]lly*, `g` set for `i`).
- **11 June 1900 (2 holes from 1 split space):** `zohs zm` -> `late ly` (*[late] [ly]*, spurious space inside *lately*).

## Transcription doubts

- `zshhst.` (1 February 1899, line 3, *lette[r]*) - read: `zshhst.`; checked: image (4x pixel zoom), blind second transcription, decode. Pass 1 initially read `zshhsf.`, but the completely blind second reader read `zshhst.`; 4x pixel zoom confirms a shorter pointed `t` with crossbar and no right-curving `f` hook, so `zshhst` is preserved verbatim as a genuine compositor slip.
- `(zejszm)` (1 February 1899, line 4, *l[o]vely*) - read: `(zejszm)`; checked: image (4x pixel zoom), blind second transcription, decode. Pass 1 initially read `(zcjszm)`, while the completely blind second reader read `(zejszm)`; 4x pixel comparison against `c` on the same line (`acbsm`, `ucwbu`, `hc`, `hckb`, `gvcfhzm`) and lowercase `e` in the adjacent notice below confirms a crisp printed lowercase `e` with closed upper eye and crossbar, so `(zejszm)` is preserved verbatim as a third compositor slip on 1 February 1899 (`e` for `c`).
- `robos` (1 February 1899, line 4, *dan[c]e*) - read: `robos`; checked: image (4x pixel zoom), blind second transcription, decode. Both passes agreed verbatim; 4x pixel zoom confirms a closed oval `o` matching the first `o` in `robos`, recorded as a compositor slip (`o` for `q`).
- `vojs` and `sjsb` (6 September 1899, lines 2-3, *have*, *even*) - read: `vojs`, `sjsb`; checked: image (4x pixel zoom), blind second transcription, decode. In the lighter print of 6 September, the descender of `j` is faint or clipped (`{j, i}` allowed by the image; Pass 1 read `j`, blind Pass 2 read `i`); each is settled uniquely to `j` (*v*) by the shift +14 key established from the rest of the notices.
- 4 September 1899 (all 164 cipher letters) and 11 June 1900 (all 203 cipher letters) - read: verbatim as in `transcription_1899-09-04.txt` and `transcription_1900-06-11.txt`; checked: image (2x crops), blind second transcription, decode. Pass 1 and completely blind Pass 2 agreed 100.0% across all 367 cipher letters of these two notices (including `kuwqv`, `qvs-dghck`, `cbs a`, `tfca.`, and `zohs zm`).

## Remaining gaps

- Five compositor letter slips (three on 1 February 1899, one on 4 September 1899, one on 6 September 1899) and one split space on 11 June 1900 (`slips.tsv`) - blocker: needs-physical-access. The handwritten advertisement copies submitted to *The Standard* do not survive; the three slips on 1 February 1899 leave that 38-word notice at 35/38 (92.1%), below the 95% bar and the 2-hole short-text floor.
- Two cipher letters (`l` = plain `x`, `x` = plain `j`) do not occur in these four notices - blocker: no-key-material. Both follow directly from the uniform shift rule (`+12 mod 26`).

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (1898-1901) for `"INTER NOS"`, `zshhsf`, `acbsm`, and `gcffm`; collected all four `INTER NOS` cipher notices.
- [x] clear-pages: checked surrounding personal-column notices on p. 1, col. 2 of all four dates; none share this key or sender.
- [x] known-keys: not needed; key recovered uniquely from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, and the web on 29-30 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by completely blind second transcriptions of all four notices (`work/readers.tsv`: 667/671 = 99.4% raw letter agreement, including 100.0% on both 4 September 1899 and 11 June 1900) plus 4x pixel zoom of every discrepancy.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29-30 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com follow-up issues, and the web for *The Standard* 1 February 1899, 4-6 September 1899, and 11 June 1900, `INTER NOS`, `obcbmacig`, `hfojszzwbu`, and `psrfcca` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the Newspapers.com image URLs (`409555303`, `1008278145`, `1008278337`, `409762811`), native full-page dimensions, and SHA-256 checksums of all four locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1899-1900 newspaper text is out of copyright; no licensed scan images are committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+12` uniquely from ciphertext alone (`-2.2404` vs runner-up `revslide_10` `-7.0776` on `en-modern` order-4 LM).
- `decode.py --check`: reproduces all four `decryption_*.txt` files and `validation.tsv` and confirms 158 of 165 cipher words (95.8%) and 666 of 671 units (99.3%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.24039` vs null mean `-7.90779`, sd `0.58231`, max `-5.66208`, `z = 9.73`, `p = 0.0002`).
- `docs/_replay.py standard1899internos --check`: reproduces with 0 unmarked differences (160/165 words = 97.0%, 666/671 units = 99.3% exact; 5 marked letter slips, 0 unmarked).
- `docs/_validate.py standard1899internos`: verdict `pass` on `en-modern` (671 tokens, 24 types, score `-2.240`, random keys `z = 10.1`, shuffled refit `z = 37.2`, annealer power `-2.240`).

## Credit

Andrew Beling, with AI agents, 30 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription of all four notices, 4x pixel inspection, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.
