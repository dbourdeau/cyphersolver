# Personal notice headed FEB. 23, 1887.— in The Standard (London), 24 January 1891 (`standard1891feb23`)

Status: read (29 Dec 2026). One six-line notice, 58 cipher words, 216 cipher letters (23 distinct letters). From the native 24 January 1891 scan alone, 57 of 58 cipher words (98.3%) and 215 of 216 cipher units (99.5%) match the recovered ROT13 key verbatim; the sole difference is one single-letter slip (`zoffrq` -> `m[i]ssed`) carried identically in the archived earlier printing of 21 January 1891. Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Saturday 24 January 1891 | p. 1, col. 2 (personal column, headed `FEB. 23, 1887.—`) | Roman, 6 lines | 58 | 57 (98.3%) | 1 | no |

An archived earlier printing of the identical notice appeared in *The Standard* on Wednesday 21 January 1891 (p. 1, col. 2, Newspapers.com image `409743701`, listed in `sources.tsv`). Because both issues print the exact same text, only the 24 January 1891 printing is counted in `validation.tsv` and word totals to avoid double-counting.

## How the cipher works

The notice uses **ROT13** (the reciprocal 13-letter Caesar shift: `a <-> n`, `b <-> o`, ..., `m <-> z`, `key.tsv`). Word division, capitalization, and punctuation are kept throughout; the heading `FEB. 23, 1887.` and dates `5, 1888.` and `1888` stand in clear text.

A worked opening line (letter by letter, ROT13):

    Q r n e r f g ,   y n f g   y r g g r e   e r p r v i r q   s e b z
    D e a r e s t ,   l a s t   l e t t e r   r e c e i v e d   f r o m

"Dearest, last letter received from..."

## What was happening

- **The paper.** *The Standard* (London), Saturday 24 January 1891, page 1, column 2 (personal column), preceded by an identical printing on Wednesday 21 January 1891.
- **The message** (`reading_1891-01-24.md`): "FEB. 23, 1887.—Dearest, last letter received from you dated july 5, 1888. Only had 1888 Xmas wire since. Sent Xmas cards and M. wrote a year ago. Live in same town as M. now, she will give my new address. Well. Love you always. You are too good to me. When can i see or write to you ? Send photos, m[i]ssed them sadly."
- **Context.** A personal-column appeal trying to re-establish contact after more than two years of silence since July 1888, identifying the correspondence by an anniversary date (`FEB. 23, 1887.`), pointing the recipient to intermediary "M." in the same town for a forwarding address, and asking for photographs.

## The key

One 26-letter ROT13 involution (`key.tsv`), recovered directly from the ciphertext alone by `derive_key.py`, which exhaustively evaluates all 25 non-trivial Caesar shifts and 26 reversed-alphabet slides on `en-modern` order-4 LM (`shift_+13` scores `-2.4546` vs runner-up `revslide_9` `-6.4662`).

## Slips of the print

One single-letter slip (`slips.tsv`):
- `zoffrq` (line 6, *m[i]ssed*): `o` set for `v` (plain `i`), yielding `mbssed`. The same spelling appears in the 21 January 1891 printing, indicating an error in the submitted manuscript copy.

## Transcription doubts

- `Fraq` (line 5, *Send*) - read: `Fraq`; checked: image (6x zoom), blind second transcription, collateral 21 January printing, decode. The first transcription initially read `Eraq` because the bottom serif of `F` was lightly inked, while the blind second transcription independently read `Fraq`; 6x zoom on both 24 January and 21 January confirms a clear uppercase `F` (`{F, E}` checked), decoding verbatim to *Send*.
- `zoffrq` (line 6, *m[i]ssed*) - read: `zoffrq`; checked: image (6x zoom), blind second transcription, collateral 21 January printing, decode. Char 2 is a closed oval `o` on both printings (`{o, v}` checked) and is preserved verbatim as a slip.

## Remaining gaps

- One single-letter slip (`zoffrq` -> `m[i]ssed`, `slips.tsv`) - blocker: needs-physical-access. The original handwritten advertisement copy submitted to *The Standard* does not survive.

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (1887-1892) for `FEB. 23, 1887`, `qrnerfg`, and `erprvirq`; archived the 24 January printing as primary witness and the 21 January printing as collateral witness in `sources.tsv`.
- [x] clear-pages: checked the surrounding personal-column notices on p. 1, col. 2 of both archived issues; none share the `FEB. 23, 1887.` heading or this correspondence.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription plus 6x zooms of disputed letters.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com follow-up issues, and the web for *The Standard* January 1891, `FEB. 23, 1887`, `Qrnerfg`, and `Kznf jver` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URLs (`409744118` primary witness, `409743701` collateral earlier printing), native full-page dimensions, and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1891 newspaper text is out of copyright; no licensed scan images are committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 25 Caesar shifts and 26 reversed slides on `en-modern` order-4 LM, uniquely recovering `shift_+13` (`-2.4546` vs `-6.4662`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1891-01-24.txt` and `validation.tsv` and confirms 57 of 58 cipher words (98.3%) and 215 of 216 cipher units (99.5%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.45462` vs null mean `-7.57864`, sd `0.57599`, `z = 8.90`, `p = 0.0002`).
- `docs/_replay.py standard1891feb23 --check`: reproduces with 0 unmarked differences (57/58 words, 215/216 units exact).
- `docs/_validate.py standard1891feb23`: verdict `pass` on `en-modern` (216 tokens, 23 types, random keys `z = 9.0`, shuffled refit `z = 13.7`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scans yet.
