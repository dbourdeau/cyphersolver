# Three connected personal notices in The Standard (London), October–November 1900 (`standard1900oct`)

Status: read in part (29 Dec 2026). Three connected notices (20 October, 24 October, and 10 November 1900), 78 cipher words, 321 cipher letters (24 distinct symbols), interleaved with clear-text English words. From the native scans alone, 72 of 78 cipher words (92.3%) and 317 of 321 positional letters (98.8%; 318 of 321 = 99.1% in `docs/_replay.py`) match the recovered key verbatim; 10 November is 11 of 11 (100.0%) and 24 October is 36 of 37 (97.3%). Key state: recovered from the ciphertext alone. No earlier reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notices

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Saturday 20 October 1900 (no. 23,812) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 6 lines (`ZPVS...`) | 30 | 25 (83.3%) | 5 | no |
| Wednesday 24 October 1900 (no. 23,815) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 6 lines (`ALRIGHT...`) | 37 | 36 (97.3%) | 1 | no |
| Saturday 10 November 1900 (no. 23,830) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 4 lines (`HXZO...`) | 11 | 11 (100.0%) | 0 | no |
| **Total** | | **3 connected notices** | **78** | **72 (92.3%)** | **6** | **no** |

## How the cipher works

All three notices use a **forward Caesar shift by 1** (`plain -> cipher` advances one step: `a -> b`, ..., `z -> a`; decoding shifts `-1` or `+25 mod 26`), applied selectively to sensitive words, names, and phrases while leaving connecting English words and abbreviations (`yr`, `perfly`, `wks`, `Tks`, `ag.`, `ey.`) in clear text (wrapped in `{...}` in `transcription_*.txt`).

A worked line (opening of 20 October 1900):

    Z P V S   q m b o   o p   h p p e   z f u
    Y O U R   p l a n   n o   g o o d   y e t

"YOUR plan no good yet..."

## What was happening

- **The exchange.** These three `PERSONAL, &c.` notices in London's *The Standard* form a single back-and-forth exchange over three weeks in autumn 1900:
  - **20 October 1900** (`reading_1900-10-20.md`): Advises against leaving except through "judicial separation", urges "try and put up with it darling", praises "photo and code", and ends "Bette[r] write letter again here soon same as last. tw[i]g?"
  - **24 October 1900** (`reading_1900-10-24.md`): Direct answer beginning "ALRIGHT dear old boy will try stick it for yr sake, only promise me then to write a l. once in 10 days and let me also!", promising to write to `Pa` (`Qb`) for Saturday and counting "5 wks since our last kiss".
  - **10 November 1900** (`reading_1900-11-10.md`): Follow-up naming the Bristol solicitors **Gwyn and Masters** (`HXZO. and NBTUFST. CSJTUPM.`), cautioning "don't mention MY. NAME.", advising "get enough to. LIVE. on. dare not WRITE. BE. calm", asking to hear again at `PA.` (`QB.`), and adding "keep. boy. if possible for a bit."

## The key

One 26-letter shift rule (`cipher - 1 mod 26`, `key.tsv`), recovered uniquely from the pooled ciphertext words alone by `derive_key.py` (`shift_+25`: `-2.4915` vs runner-up `revslide_23` `-6.5838` on `en-modern` order-4 LM).

## Slips of the print

Six word-level holes across two notices (`slips.tsv`):
- **20 October 1900 (5 holes):** spurious space splitting `great` into `h sfbu` (`[g]` `[reat]`); `mfbvf` -> `leaue` (`lea[v]e`, `v` set for `w`); `Cfuuft` -> `bettes` (`Bette[r]`, `t` set for `s`); `uxih` -> `twhg` (`tw[i]g`, `i` set for `j`).
- **24 October 1900 (1 hole):** `uf` -> `te` (`t[o]`, `f` set for `p`).
- **10 November 1900 (0 holes):** all 11 cipher words decode verbatim.

## Transcription doubts

- `Cfuuft` (20 October 1900, line 5, *Bette[r]*) - read: `Cfuuft`; checked: image (4x zoom), blind second transcription, decode. The final glyph is unmistakably a crossed `t`, not `s`, so it is preserved verbatim as a compositor slip (`bettes` -> `Bette[r]`).
- `mfbvf` and `tfqbsbujpo` (20 October 1900, lines 1–2, *lea[v]e*, *separation*) - read: `mfbvf`, `tfqbsbujpo`; checked: image (4x zoom), blind second transcription, decode. The `f` stems are lightly inked (`{f, t, l}` allowed) and the descender of `q` is faint (`{q, o}`), with top-right `f` hooks visible and key-consistent across the series.
- `bhbjo` (20 October 1900, line 5, *again*) - read: `bhbjo`; checked: image (2x zoom), blind second transcription, decode. The ascender of the second `b` is faint (`{b, o}` allowed by the image), with a vertical trace above the left bowl matching `b` (*a*).
- `!` in `r u ? ! long` (24 October 1900, line 6, clear text) - read: `!`; checked: image (2x zoom), blind second transcription, decode. Narrow tapered mark matching `!` in `bmtp!` on line 3 (`{!, I}` allowed); lies inside a clear-text span and does not affect any cipher token.

## Remaining gaps

- Five holes on 20 October and one slip on 24 October (`slips.tsv`) - blocker: needs-physical-access. They reflect original print or manuscript slips; the original manuscript copies submitted to *The Standard* do not survive.

## Escalation

- [x] siblings: searched Newspapers.com (1900–1901) for `xsjuf` and `ebsmjoh`; all three returned *Standard* notices from this exchange are included in this folder.
- [x] clear-pages: checked the surrounding `PERSONAL, &c.` notices on all three pages; on 10 November 1900 a separate alphanumeric cipher (`1m4d.—...—3fx.`) appears two items below and is packaged in its own folder (`standard1900may`).
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription of all three notices from 2x crops plus 4x zooms.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* October–November 1900, `ZPVS qmbo`, and `HXZO NBTUFST CSJTUPM` returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URLs (`409766782`, `409766816`, `409766972`), native full-page dimensions, and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1900 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+25` uniquely from the pooled ciphertext alone on `en-modern` order-4 LM and reproduces `key.tsv`.
- `decode.py --check`: reproduces all three `decryption_*.txt` files and `validation.tsv` and confirms 72 of 78 cipher words (92.3%) and 317 of 321 positional letters (98.8%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.49151` vs null mean `-7.68194`, sd `0.59944`, `z = 8.66`, `p = 0.0002`).
- `docs/_replay.py standard1900oct --check`: reproduces with 0 unmarked differences (75/78 words, 318/321 units exact).
- `docs/_validate.py standard1900oct`: verdict `pass` on `en-modern` (321 tokens, 24 types, random keys `z = 8.7`, shuffled refit `z = 37.4`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scans yet.
