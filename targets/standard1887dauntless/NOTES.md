# Personal notice headed DAUNTLESS.—B. S. T. in The Standard (London), 24 September 1887 (`standard1887dauntless`)

Status: read (29 Dec 2026). One nine-line notice, 92 cipher words, 358 cipher letters (22 distinct letters). From the native 24 September 1887 scan alone, 90 of 92 cipher words (97.8%) and 356 of 358 cipher units (99.4%) match the recovered ROT13 key verbatim; the only two differences are single-letter slips (`Nar` -> `A[r]e`, `nag` -> `an[d]`) that appear identically in the archived earlier printing of 3 September 1887. Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Saturday 24 September 1887 | p. 1, col. 2 (personal column, headed `DAUNTLESS.—B. S. T.`) | Roman, 9 lines | 92 | 90 (97.8%) | 2 | no |

An archived earlier printing of the identical notice appeared in *The Standard* on Saturday 3 September 1887 (p. 1, col. 2, Newspapers.com image `409697176`, listed in `sources.tsv`). Because the two printings carry the same text, only the cleaner 24 September 1887 printing is counted in `validation.tsv` and word totals to avoid double-counting. The 3 September printing carried three additional compositor slips (`genjvat` for `qenjvat`, `Zuff` for `Zvff`, and `eubgb` for `cubgb`) that were corrected in the 24 September setting.

## How the cipher works

The notice uses **ROT13** (the reciprocal 13-letter Caesar shift: `a <-> n`, `b <-> o`, ..., `m <-> z`, `key.tsv`). Word division, capitalization, and punctuation are kept throughout; the heading `DAUNTLESS.—B. S. T.` and the three numerals `3`, `4`, and `8` stand in clear text.

A worked opening line (letter by letter, ROT13):

    Q v q   l b h   f r r   n a f j r e   {3}   g v z r f   v a   F g n a q n e q
    D i d   y o u   s e e   a n s w e r   {3}   t i m e s   i n   S t a n d a r d

"Did you see answer 3 times in Standard..."

## What was happening

- **The paper.** *The Standard* (London), Saturday 24 September 1887, page 1, column 2 (personal column), preceded by its earlier printing on Saturday 3 September 1887.
- **The message** (`reading_1887-09-24.md`): "DAUNTLESS.—B. S. T. Did you see answer 3 times in Standard and get birthday drawing at R? Heard nothing. A[r]e you well? L. is mute, cannot ask there. If not me write to my friends. I watch Standard. Not gone to L. moved close to Mrs P. same address 4 instead of 8. Heard from G. at C. who has it Trust my love and tell me if you change can only see you beautiful whatever comes. Darling, you know me. Your goodness is ever with me an[d] my hearts blessing is always with you. Miss promised photo."
- **Context.** A private Victorian personal-column message checking whether earlier replies in *The Standard* and a birthday drawing left at "R" had been received, giving an updated street or house number ("same address 4 instead of 8" near "Mrs P.") because intermediary "L." is silent, and asking for a promised photograph.

## The key

One 26-letter ROT13 involution (`key.tsv`), recovered directly from the ciphertext alone by `derive_key.py`, which exhaustively evaluates all 25 non-trivial Caesar shifts and 26 reversed-alphabet slides on the repository's general `en-modern` order-4 LM (`shift_+13` scores `-2.0781` vs runner-up `revslide_9` `-7.1668`).

## Slips of the print

Two single-letter slips (`slips.tsv`):
- `Nar` (line 3, *A[r]e*): `a` set for `e` (plain `r`), yielding `Ane`.
- `nag` (line 8, *an[d]*): `g` (plain `t`) set for `q` (plain `d`), yielding `ant`.

Both slips appear identically in the earlier 3 September 1887 printing, pointing to errors in the advertiser's original manuscript copy rather than a one-day compositor error.

## Transcription doubts

- `qenjvat` (line 2, *drawing*), `Zvff` (line 8, *Miss*), and `cubgb.` (line 9, *photo*) - read: `qenjvat`, `Zvff`, `cubgb.`; checked: image (6x zoom), blind second transcription, collateral 3 September printing, decode. On the 24 September scan all three letters (`q`, `v`, `c`) are crisp and exact (100% agreement between both blind passes), whereas the earlier 3 September printing had `genjvat`, `Zuff`, and `eubgb`.
- `Nar` (line 3, *A[r]e*) and `nag` (line 8, *an[d]*) - read: `Nar`, `nag`; checked: image (6x zoom), blind second transcription, collateral 3 September printing, decode. Both `a` and `g` are unmistakable in type on both dates and are kept verbatim as slips.

## Remaining gaps

- Two single-letter slips (`Nar` -> `A[r]e` and `nag` -> `an[d]`, `slips.tsv`) - blocker: needs-physical-access. The original handwritten advertisement copy submitted to *The Standard* does not survive.

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (1886-1889) for `dauntless`, `fgnaqneq`, and `qneyvat`; archived the cleaner 24 September printing as primary witness and the 3 September printing as collateral witness in `sources.tsv`.
- [x] clear-pages: checked the surrounding personal-column notices on p. 1, col. 2 of both archived issues; none share the `DAUNTLESS` heading or this correspondence.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription plus 6x zooms of disputed letters.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com follow-up issues, and the web for *The Standard* 1887, `DAUNTLESS`, `B. S. T.`, `Fgnaqneq`, and `birthday drawing at R` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URLs (`425365604` primary witness, `409697176` collateral earlier printing), native full-page dimensions, and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1887 newspaper text is out of copyright; no licensed scan images are committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 25 Caesar shifts and 26 reversed slides on `en-modern` order-4 LM, uniquely recovering `shift_+13` (`-2.0781` vs `-7.1668`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1887-09-24.txt` and `validation.tsv` and confirms 90 of 92 cipher words (97.8%) and 356 of 358 cipher units (99.4%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.07812` vs null mean `-7.25338`, sd `0.49704`, `z = 10.41`, `p = 0.0002`).
- `docs/_replay.py standard1887dauntless --check`: reproduces with 0 unmarked differences (90/92 words, 356/358 units exact).
- `docs/_validate.py standard1887dauntless`: verdict `pass` on `en-modern` (358 tokens, 22 types, random keys `z = 10.9`, shuffled refit `z = 20.4`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scans yet.
