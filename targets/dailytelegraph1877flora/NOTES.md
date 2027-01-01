# Six personal notices from George to Flora in The Daily Telegraph (London), February–May 1877 (`dailytelegraph1877flora`)

Status: read in part (29 Dec 2026). Six connected notices, 156 cipher words, 690 cipher letters (23 distinct letters). From the native scans alone, 144 of 156 cipher words (92.3%) and 679 of 690 units (98.4%; 677/691 positional letters = 98.0%) decode verbatim under the recovered Caesar +3 shift; three of the six notices individually meet the read bar (14 February 17/18 = 94.4% under the short-text floor, 5 March 36/37 = 97.3%, and 5 April 27/27 = 100.0%), while all 12 remaining holes are single-character compositor or author slips (including three drop-cap `J` for `I` substitutions in `JORUD` for `IORUD` = *FLORA*). Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notices

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | State | Read before us |
|---|---|---|---:|---:|---:|---|---|
| Friday 2 February 1877 | p. 8, col. 8 (`JORUD GDUOLQJ.—`) | Roman, 3 lines | 27 | 24 (88.9%) | 3 | read in part | no |
| Monday 5 February 1877 | p. 8, col. 8 (`IORUD—`) | Roman, 4 lines | 23 | 20 (87.0%) | 3 | read in part | no |
| Wednesday 14 February 1877 | p. 8, col. 8 (`JORUD.—`) | Roman, 3 lines | 18 | 17 (94.4%) | 1 | read | no |
| Monday 5 March 1877 | p. 8, col. 8 (`IORUD.—`) | Roman, 5 lines | 37 | 36 (97.3%) | 1 | read | no |
| Thursday 5 April 1877 | p. 8, col. 8 (`IORUD.—`) | Roman, 3 lines | 27 | 27 (100.0%) | 0 | read | no |
| Monday 7 May 1877 | p. 8, col. 8 (`JORUD.—`) | Roman, 3 lines | 24 | 20 (83.3%) | 4 | read in part | no |
| **Total** | | | **156** | **144 (92.3%)** | **12** | **read in part** | |

## How the cipher works

All six notices use a **forward Caesar shift by 3** (`a -> d`, `b -> e`, ..., `z -> c`; decoded `-3 mod 26`, `key.tsv`). Word division, capitalization, and punctuation are kept throughout; even the recipient's name (`IORUD` = *FLORA*) and signature (`Jhrujh` / `JHRUJH` = *George*) are enciphered.

A worked opening line (5 April 1877, letter by letter, `-3 mod 26`):

    I O R U D . — K r s h   b r x   d u h   t x l w h   z h o o .
    F L O R A . — H o p e   y o u   a r e   q u i t e   w e l l .

"FLORA.—Hope you are quite well..."

## What was happening

- **The paper.** *The Daily Telegraph* (London), page 8, column 8 (personal / agony column, directly below private inquiry agencies such as Pollaky's and Forrester's), across six issues from 2 February to 7 May 1877.
- **The correspondence** (`reading_*.md`):
  - **2 February 1877:** "[F]LORA DARLING.—Am quit[e] well. Write soon as I long to hear from you. Hope my darling is all r[i]ght. Ever your own loving and true George."
  - **5 February 1877:** "FLORA—Delighted with letter Hope my darl[i]ng is better thanks f[o]r hint about present and advertisement. Write soo[n]. Ever your loving true George."
  - **14 February 1877:** "[F]LORA.—Happy birthday to my darling—hope you like the present write soon—Ever loving and true.—GEORGE."
  - **5 March 1877:** "FLORA.—Delighted to receive both letters. Glad that you are well again. Have been to see a curacy at Ditchli[n]g near Brighton. Glad you liked the scent. Write soon. Am reading hard. Ever your own true.—GEORGE."
  - **5 April 1877:** "FLORA.—Hope you are quite well. Design for lectern very good. Am quite well. Curacy good. Long to see you. Write soon. Ever your own loving.—GEORGE."
  - **7 May 1877:** "[F]LORA.—Received letter. Not gone to [D]itchling. Have had sciat[i]ca. Hope to see you at end of month. Lectern very pretty. [Y]our loving.—GEORGE."
- **Context.** George is evidently a prospective or newly appointed Church of England curate studying ("reading hard") and inspecting a curacy at Ditchling near Brighton (East Sussex), while Flora has designed a church lectern for him and celebrates her birthday on 14 February (Valentine's Day).

## The key

One 26-letter Caesar shift (`cipher -> (cipher - 3) mod 26`, `key.tsv`), recovered directly from the pooled ciphertext by `derive_key.py`, which exhaustively evaluates all 25 non-trivial Caesar shifts and 26 reversed-alphabet slides on `en-modern` order-4 LM (`shift_+23` scores `-2.2789` vs runner-up `revslide_11` `-6.6241`).

## Slips of the print

Twelve single-character compositor or manuscript-reading slips across five notices (`slips.tsv`):
- **Three drop-cap `J` for `I` slips (`JORUD` -> `GLORA` for *FLORA*):** 2 Feb, 14 Feb, and 7 May 1877 (capital `I` and `J` are frequently confused in Victorian handwriting; the other three issues print `IORUD` cleanly).
- **2 Feb 1877:** `txlwp` -> `quitm` (*quit[e]*, `p` for `h`); `uijkw` -> `rfght` (*r[i]ght*, `i` for `l`).
- **5 Feb 1877:** `gduoqj` -> `darlng` (*darl[i]ng*, omitted `l`); `inu` -> `fkr` (*f[o]r*, `n` for `r`); `vrrk` -> `sooh` (*soo[n]*, `k` for `q`).
- **5 Mar 1877:** `Glwfkolgj` -> `Ditchlidg` (*Ditchli[n]g*, `g` for `q`).
- **7 May 1877:** `Qlwfkolqj` -> `Nitchling` (*[D]itchling*, `Q` for `G`); `vfldwifd` -> `sciatfca` (*sciat[i]ca*, `i` for `l`); `Vrxu` -> `Sour` (*[Y]our*, `V` for `B`).

## Transcription doubts

- `uijkw.` (1877-02-02, line 3, *r[i]ght*) - read: `uijkw.`; checked: image (4.5x zoom), blind second transcription, decode. Char 2 is clearly a short dotted `i` (not `l`), so it is kept verbatim as a print slip (`rfght`).
- `Glwfkolgj` (1877-03-05, line 3, *Ditchli[n]g*) - read: `Glwfkolgj`; checked: image (4.5x zoom), blind second transcription, decode. Char 8 has the closed two-story lower loop of `g` (contrasting with open-tail `q` in `qhdu` immediately beside it), confirming the print slip `Ditchlidg`.
- `Qlwfkolqj.` and `vfldwifd.` (1877-05-07, line 2, *[D]itchling*, *sciat[i]ca*) - read: `Qlwfkolqj.`, `vfldwifd.`; checked: image (4x zoom), blind second transcription, decode. Initial `Q` has a clear bottom-right tail (`{Q, G}` checked), and char 6 of `vfldwifd` is a short dotted `i` (not `l`), both preserved verbatim as print slips.
- `brxu` (1877-02-05, line 3, *your*) - read: `brxu`; checked: image (2x zoom), blind second transcription, decode. A dark ink blot sits to the left of `b`, overlapping its left edge, but all four letters `brxu` are intact.

## Remaining gaps

- Twelve single-character print or author slips listed in `slips.tsv` - blocker: needs-physical-access. The original handwritten advertisement copy submitted to *The Daily Telegraph* does not survive.

## Escalation

- [x] siblings: searched Newspapers.com *The Daily Telegraph* (1875–1879) for `ohwwhu`, `zulwh`, `jhrujh`, `iorud`, and `orylqj`; all six returned notices are included here.
- [x] clear-pages: checked the surrounding personal-column notices on p. 8, col. 8 of each issue; the separate alphanumeric `Z. Z.` notice on 7 May 1877 uses a distinct custom key and is packaged in `dailytelegraph1877zz`.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription of all six notices plus 4x–4.5x zooms.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Daily Telegraph* 1877, `IORUD`, `JORUD`, and `Ditchling` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URLs (`811822421`, `811822511`, `811823002`, `811823693`, `811824663`, `811825522`), native full-page dimensions, and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1877 newspaper text is out of copyright; no licensed scan images are committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 25 shifts and 26 reversed slides on `en-modern` order-4 LM, uniquely recovering `shift_+23` (`-2.2789` vs `-6.6241`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces all six `decryption_*.txt` files and `validation.tsv` and confirms 144 of 156 cipher words (92.3%) and 677 of 691 positional letters (98.0%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.27891` vs null mean `-7.72789`, sd `0.62544`, `z = 8.71`, `p = 0.0002`).
- `docs/_replay.py dailytelegraph1877flora --check`: reproduces with 0 unmarked differences (144/156 words, 679/690 units exact).
- `docs/_validate.py dailytelegraph1877flora`: verdict `pass` on `en-modern` (690 tokens, 23 types, random keys `z = 8.9`, shuffled refit `z = 50.8`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scans yet.
