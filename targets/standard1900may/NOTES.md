# Personal notice signed May (1m4d) in The Standard (London), 10 November 1900 (`standard1900may`)

Status: read in part (29 Dec 2026). One notice, 65 cipher words, 252 cipher characters (24 distinct printed symbols: 23 genuine cipher symbols plus 1 single-occurrence slip `c`). Counting the worn `f` in the first `fy` (narrowed by the image to `{f, i, t}`, settled by the key established across 22 other occurrences of `f`), 58 of 65 cipher words (89.2%) and 245 of 252 units (97.2%) match the recovered key exactly; from the image alone without that worn glyph, 57 of 65 words (87.7%) match. All 7 remaining words have single-character compositor or author slips preserved verbatim as holes. Key state: recovered from the ciphertext alone. No earlier reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notice

| Issue | Place | Type | Cipher words | Exact | Image-only exact | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Saturday 10 November 1900 (no. 23,830) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman + digits `1–5`, 6 lines (`1m4d.—...—3fx.`) | 65 | 58 (89.2%) | 57 (87.7%) | 7 | no |

## How the cipher works

The notice uses a custom **alphanumeric monoalphabetic substitution** (`key.tsv`) that replaces the first four letters of the alphabet with the recipient's own name (`a -> f`, `b -> r`, `c -> e`, `d -> d` = `FRED`), replaces five frequent consonants/vowels with Arabic digits (`f -> 1`, `h -> 2`, `m -> 3`, `i -> 4`, `g -> 5`), and assigns single letters to the remaining attested plaintext letters (`e -> i`, `k -> k`, `l -> h`, `n -> a`, `o -> b`, `p -> g`, `q -> o`, `r -> m`, `s -> y`, `t -> s`, `u -> l`, `v -> w`, `w -> t`, `y -> x`). Plain `j`, `x`, and `z` do not occur. Word division, capitalization, and punctuation are preserved; `(6)` and `&` stand in clear text.

A worked opening line (sign by sign):

    F d d m i y y   3 m y   5 m t a s   Y 2 4 m h i x   m d
    A d d r e s s   M r s   G r w n t   S h i r l e y   r d

"Address Mrs Gr[a]nt, (6) Shirley rd..."

## What was happening

- **The paper.** *The Standard* (London), Saturday 10 November 1900 (no. 23,830), page 1, column 2, under the printed heading `PERSONAL, &c.`, directly beneath another enciphered personal notice (`HXZO. and NBTUFST. CSJTUPM.`).
- **The message** (`reading_1900-11-10.md`): "Fr[e]d.—Address Mrs Gr[a]nt, (6) Shirley rd, Vicarage Lane strat[f]ord, E. Post—offi[c]e no good, will make other inquiries sa[f]e here at present. I want a letter badly your love is my one comfort. Come up as soon as possi[b]le. They want me to decide about the child & I must see you first. I am trying to be [b]rave, but I want you so badly.—May."
- **Place.** Shirley Road off Vicarage Lane in Stratford, East London (`E.`), is a genuine contemporary London street address, providing outside confirmation of the deciphered proper names.

## The key

Twenty-three genuine alphanumeric substitutions (`key.tsv`, plus the single-occurrence slip symbol `c` mapped to unused `x` by the annealer), recovered directly from the ciphertext alone by `derive_key.py` using simulated annealing on the repository's general `en-modern` order-4 LM (spaced, 20 restarts, 5,000 steps each; total log-probability `-651.3303`). No cribs or word lists are used.

## Slips of the print

Seven words carry single-character compositor or manuscript-reading slips (`slips.tsv`), all characteristic of Victorian handwritten copy (`1`/`l`, `2`/`r`, `f`/`t`, `c`/`e`):

1. `1m4d` -> `Frid` (`Fr[e]d`): `4` (plain `i`) set for `i` (plain `e`).
2. `5mtas` -> `Grwnt` (`Gr[a]nt`): `t` (plain `w`) set for `f` (plain `a`).
3. `ysmfslbmd` -> `stratuord` (`strat[f]ord`): lowercase `l` (plain `u`) set for digit `1` (plain `f`).
4. `b114ci` -> `offixe` (`offi[c]e`): `c` (otherwise absent from the ciphertext) set for `e` (plain `c`).
5. `yfli` -> `saue` (`sa[f]e`): lowercase `l` (plain `u`) set for digit `1` (plain `f`).
6. `gbyy42hi` -> `possihle` (`possi[b]le`): digit `2` (plain `h`) set for handwritten `r` (plain `b`).
7. `2mfwi` -> `hrave` (`[b]rave`): digit `2` (plain `h`) set for handwritten `r` (plain `b`).

## Transcription doubts

- `fy` (line 4, first occurrence in `Eb3i lg fy ybba fy`, *as*) - read: `fy`; checked: image (4x zoom), blind second transcription, decode. The middle stem of `f` is broken/under-inked, leaving the top right-curving hook and bottom serif (`{f, i, t}` allowed by the image); the key established across 22 other occurrences of `f` selects `f` (*as*). Both the main count (`58/65 = 89.2%`) and image-alone count (`57/65 = 87.7%`) are reported.
- `ysmfslbmd` vs `b114ci` and `eb31bms` (lines 2 and 4, `l` vs `1`) - read: `l` in `ysmfslbmd` and `yfli`, `1` in `1m4d`, `b114ci`, `eb31bms`, `14mys`; checked: image (4x zoom), blind second transcription, decode. Digit `1` is visibly shorter than `b`/`d`/`l` with an angled top-left beak, whereas `l` in `ysmfslbmd` and `yfli` matches the full ascender height of `b` and `d`.
- `2mfwi` (line 6, *[b]rave*) - read: `2mfwi` (single word); checked: image (4x zoom), blind second transcription, decode. Slight kerning gap after the overhanging `f` is narrower than normal word spaces on the same line.

## Remaining gaps

- Seven single-character print or author slips listed in `slips.tsv` - blocker: needs-physical-access. The original handwritten advertisement copy submitted to *The Standard* does not survive.
- Three plaintext letters (`j`, `x`, `z`) do not occur in the notice - blocker: no-key-material. Settling their cipher values would require locating another notice in this same key.

## Escalation

- [x] siblings: searched Newspapers.com (1899–1901) for `1m4d` and checked surrounding issues of *The Standard*; no sibling notice in this key was returned.
- [x] clear-pages: checked the surrounding `PERSONAL, &c.` notices on the same page; the notice two items above (`HXZO...`) uses a separate Caesar +1 key and is packaged in `standard1900oct`.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription from a 2x crop plus 4x zooms.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* 10 November 1900, `Fddmiyy`, `Y24mhix`, and `Shirley Rd Vicarage Lane Stratford` returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`409766972`), native full-page dimensions (`3575x4914`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1900 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers all 23 genuine cipher symbols from ciphertext alone on `en-modern` order-4 LM (spaced) and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1900-11-10.txt` and `validation.tsv` and confirms 58 of 65 words (89.2%) and 245 of 252 positional letters (97.2%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.46517` vs null mean `-7.93279`, sd `0.57050`, `z = 9.58`, `p = 0.0002`).
- `docs/_replay.py standard1900may --check`: reproduces with 0 unmarked differences (58/65 words, 245/252 units exact).
- `docs/_validate.py standard1900may`: verdict `pass` on `en-modern` (252 tokens, 24 types, random keys `z = 9.5`, shuffled refit `z = 12.5`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.
