# Personal notice from D to C in The New York Herald, 15 September 1874 (`nyherald1874dc`)

Status: read (29 Dec 2026). One four-line notice, 28 cipher words, 107 cipher letters (21 distinct letters). From the native scan alone, 27 of 28 cipher words (96.4%) and 106 of 107 cipher units (99.1%) match the recovered ROT13 key verbatim; the sole letter error is `SNC` -> `FA[R]` (`C` set for `E`), while `jrrxfzl` fuses *weeks* and *my* without a space but decodes verbatim letter for letter (`weeksmy`). Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Tuesday 15 September 1874 | p. 1, col. 1 (`PERSONAL.`, headed `Q GB P.—`) | Roman, 4 lines | 28 | 27 (96.4%) | 1 | no |

## How the cipher works

The notice uses **ROT13** (the reciprocal 13-letter Caesar shift: `a <-> n`, `b <-> o`, ..., `m <-> z`, `key.tsv`). Word division (apart from one omitted space in `jrrxfzl` = *weeks my*), capitalization, and punctuation (including telegraph-style periods between words) are kept; the numerals `7` and `8` stand in clear text. Even the heading (`Q GB P.—` = *D TO C.—*) and closing initial (`Q.` = *D.*) are enciphered.

A worked opening line (letter by letter, ROT13):

    Q   G B   P . — N .   T E R N G .   F H P P R F F .   F B .   S N C . — G E V N Y
    D   T O   C . — A .   G R E A T .   S U C C E S S .   S O .   F A P . — T R I A L

"D TO C.—A. GREAT. SUCCESS. SO. FA[R].—TRIAL..."

## What was happening

- **The paper.** *The New York Herald* (New York), Tuesday 15 September 1874, page 1, column 1 (`PERSONAL.` column).
- **The message** (`reading_1874-09-15.md`): "D TO C.—A. GREAT. SUCCESS. SO. FA[R].—TRIAL about 7 or 8 october—four weeks[ ]my. lawyer. says. allie. may. go away to england. now. See LETTER. Ever yours. D." (In `reading_1874-09-15.md`, `weeksmy` is kept as one token to stay aligned word for word with the fused print token `jrrxfzl`.)
- **Context.** A crisp legal-status update placed in the *New York Herald* personal column in September 1874: a pending trial is expected around 7 or 8 October (four weeks from mid-September), and the sender's lawyer has cleared "Allie" to travel to England immediately.

## The key

One 26-letter ROT13 involution (`key.tsv`), recovered directly from the ciphertext alone by `derive_key.py`, which exhaustively evaluates all 25 non-trivial Caesar shifts and 26 reversed-alphabet slides on `en-modern` order-4 LM (`shift_+13` scores `-2.2948` vs runner-up `revslide_9` `-6.4856`).

## Slips of the print

One single-letter slip (`slips.tsv`) plus one omitted word space:
- `SNC` (line 1, *FA[R]*): uppercase `C` set for `E` (plain `R`), yielding `FAP`.
- `jrrxfzl` (line 2, *weeks my*): missing word space fusing `jrrxf` (*weeks*) and `zl` (*my*); every letter decodes verbatim (`weeksmy`).

## Transcription doubts

- `SNC.` (line 1, *FA[R]*) - read: `SNC.`; checked: image (6x zoom), blind second transcription, decode. Char 3 is an open-right uppercase `C` with no central horizontal bar (`{C, E}` checked), preserved verbatim as a compositor slip.
- `sbhe` (line 2, *four*), `ynjlre.` (line 2, *lawyer*), `fnlf.` (line 2, *says*), and `ratynaq.` (line 3, *england*) - read: `sbhe`, `ynjlre.`, `fnlf.`, `ratynaq.`; checked: image (6x zoom), blind second transcription, decode. Minor ink lightness on `e`/`c` in `sbhe`, `l`/`i` in `ynjlre`, `f`/`t` in `fnlf`, and `a`/`n` in `ratynaq` resolves cleanly on 6x zoom (`{e, c}`, `{l, i}`, `{f, t}`, `{a, n}` checked), confirming all four words exact.

## Remaining gaps

- One single-letter compositor slip (`SNC` -> `FA[R]`, `slips.tsv`) and one fused space (`jrrxfzl`) - blocker: needs-physical-access. The original handwritten advertisement copy submitted to *The New York Herald* does not survive.

## Escalation

- [x] siblings: searched Newspapers.com *The New York Herald* (1873-1876) for `Q GB P`, `yrggre`, `rire lbhef`, and `ratynaq`; no other notice from this correspondence was returned.
- [x] clear-pages: checked the surrounding `PERSONAL.` notices on p. 1, col. 1 of the 15 September 1874 issue; none share this heading or cipher.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription plus 6x zooms of disputed letters.

## Prior art

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com follow-up issues, and the web for *The New York Herald* 15 September 1874, `Q GB P`, `FHPPRFF`, and `allie may go away to england` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`1377367766`), native full-page dimensions (`2812x3903`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1874 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 25 Caesar shifts and 26 reversed slides on `en-modern` order-4 LM, uniquely recovering `shift_+13` (`-2.2948` vs `-6.4856`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1874-09-15.txt` and `validation.tsv` and confirms 27 of 28 cipher words (96.4%) and 106 of 107 cipher units (99.1%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.29482` vs null mean `-7.21879`, sd `0.59558`, `z = 8.27`, `p = 0.0002`).
- `docs/_replay.py nyherald1874dc --check`: reproduces with 0 unmarked differences (27/28 words, 106/107 units exact).
- `docs/_validate.py nyherald1874dc`: verdict `pass` on `en-modern` (107 tokens, 21 types, random keys `z = 7.9`, shuffled refit `z = 6.3`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.
