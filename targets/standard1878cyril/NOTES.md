# Personal notice addressed to Cyril Brown in The Standard (London), 29 April 1878 (`standard1878cyril`)

Status: read (29 Dec 2026; short-text floor: 34 cipher words < 40, 2 holes <= 2). One notice, 34 cipher words, 141 cipher letters. From the native scan alone, 32 of 34 cipher words (94.1%) and 138 of 141 units (97.9%) match the recovered key verbatim, with 2 slips (`eppp` and `Dibsmif`) preserved as holes. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Monday 29 April 1878 (no. 16,775) | p. 1, col. 2 (personal column, no section heading printed) | Roman, 4 lines (`CYRIL BROWN.—...Thursday, 25th April.`) | 34 | 32 (94.1%) | 2 | no |

## How the cipher works

The notice uses a **forward Caesar shift by 1** (`a -> b`, `b -> c`, ..., `z -> a`; decoding shifts `-1` or `+25 mod 26`). Word division, capitalization, and punctuation are kept; the heading `CYRIL BROWN.—` and closing date `Thursday, 25th April.` stand in clear text.

A worked opening line:

    U i b o l t   g p s   m f u u f s ,   e p o u   g m j s u
    T h a n k s   f o r   l e t t e r ,   d o n t   f l i r t

"Thanks for letter, dont flirt..."

## What was happening

- **The paper.** *The Standard* (London), Monday 29 April 1878 (no. 16,775), page 1, column 2 (personal column; no section banner is printed at the top of column 2). Immediately above this enciphered notice sits a plain-text `CYRIL BROWN.—` notice ("Did you see Sp. T. to-day (Saturday). Never laughed so much in my life... Give me another heading, and write immediately possible.").
- **The message** (`reading_1878-04-29.md`): "Thanks for letter, dont flirt too much. Went nowhere Easter, not care to unless to you. If any idea when coming up [do] write. So goody nothing to tell you. Charl[i]e loving and true. Thursday, 25th April." (Note: `hppez` decodes literally to `goody`, kept verbatim without forced emendation.)

## The key

One 26-letter shift rule (`cipher - 1 mod 26`, `key.tsv`), recovered uniquely from the ciphertext alone by `derive_key.py` (`shift_+25`: `-2.1732` vs runner-up `revslide_23` `-6.8732` on `en-modern` order-4 LM). Twenty-one distinct cipher letters occur in the notice.

## Slips of the print

Two slips (`slips.tsv`):
1. `eppp` -> `dooo` (`[do]`): three clear `p` sorts after `e`, either emphatic *dooo* or a dittography for `ep` (*do*).
2. `Dibsmif` -> `Charlhe` (`Charl[i]e`): compositor set `i` (plain `h`) for `j` (plain `i`).

## Transcription doubts

- `Dibsmif` (line 4, *Charl[i]e*) - read: `Dibsmif`; checked: image (4x zoom), blind second transcription, decode. The 6th glyph has a dot and no descender below the baseline (`{i, l}` allowed by the image, not `j`), so it is transcribed verbatim as `i` and counted as a slip (`Charlhe` -> `Charl[i]e`).
- `eppp` (line 3, *[do]*) - read: `eppp`; checked: image (4x zoom), blind second transcription, decode. The first glyph is curved x-height `e` (`{e, c}` allowed), followed by three clear descendered `p`s (`eppp`).
- `nvdi.` (line 2, *much*) - read: `nvdi.`; checked: image (4x zoom), blind second transcription, decode. The 2nd glyph shows a sharp V base matching `v` in `vomftt` and `usvf.` (`{v, u, y}` checked).
- `opxifsf` (line 2, *nowhere*) - read: `opxifsf`; checked: image (4x zoom), blind second transcription, decode. The 5th glyph has a thick top hook (`{f, t}` allowed by the low-contrast print), matching `f` (*e*).

## Remaining gaps

- Two slips (`eppp` and `Dibsmif`, `slips.tsv`) - blocker: needs-physical-access. They cannot be removed because the original manuscript copy submitted to *The Standard* does not survive.

## Escalation

- [x] siblings: searched Newspapers.com (1878) for `"CYRIL BROWN"`; the 14 May 1878 hit in *The Standard* is a plain-text list of personal-column headings mentioning `Cyril Brown`, not another cipher notice.
- [x] clear-pages: checked the plain-text `CYRIL BROWN.—` notice printed directly above this one on 29 April 1878; it asks for a new heading.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription from a 2x crop plus 4x zoom.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* 29 April 1878 and `CYRIL BROWN Uibolt gps mfuufs` returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`409581810`), native full-page dimensions (`3992x5126`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1878 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+25` uniquely from the ciphertext alone on `en-modern` order-4 LM and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1878-04-29.txt` and `validation.tsv` and confirms 32 of 34 words (94.1%) and 138 of 139 positional letters (99.3%; 138/141 = 97.9% in `_replay.py`) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.17316` vs null mean `-7.17036`, sd `0.57503`, `z = 8.69`, `p = 0.0002`).
- `docs/_replay.py standard1878cyril --check`: reproduces with 0 unmarked differences (32/34 words, 138/141 units exact).
- `docs/_validate.py standard1878cyril`: verdict `pass` on `en-modern` (141 tokens, 21 types, random keys `z = 8.4`, shuffled refit `z = 14.5`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.
