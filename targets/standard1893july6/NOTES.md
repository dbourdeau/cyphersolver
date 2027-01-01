# Enciphered Royal Wedding Day personal notice in The Standard (London), 6 July 1893 (`standard1893july6`)

Status: read in part (29 Dec 2026). One notice, 34 cipher words, 145 cipher letters. From the native scan alone, 31 of 34 cipher words (91.2%) — and 142 of 145 cipher letters (97.9%) — match the recovered key exactly; the remaining 3 words each carry a single clear typesetting slip recorded in `slips.tsv`. Key state: recovered from the ciphertext alone. No earlier reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Thursday 6 July 1893 (no. 21,530) | p. 1, col. 2 (*Personal, &c.*) | Roman, 4 lines (`JULY 6.—`) | 34 | 31 (91.2%) | 3 | no |

## How the cipher works

The notice uses a **backward Caesar shift by 1** (`plain -> cipher` shifts each letter one step backward in the 26-letter English alphabet: `a -> z`, `b -> a`, ..., `z -> y`; decoding shifts each cipher letter one step forward, `+1 mod 26`). Word division, apostrophes (`h'c` = *i'd*, `qnrdq'` = *rose[s]'*), hyphens, and exclamation marks are kept; the heading `JULY 6.—` stands in clear text.

A worked line (opening eight words, sign by sign):

    V g z s   z   e n b t r   n e   b q h f g s   q z x r - n e   s g n t f g s r
    W h a t   a   f o c u s   o f  [b]r i g h t   r a y s - o f   t h o u g h t s

"What a focus of [b]right rays-of thoughts..."

## What was happening

- **The date and paper.** Thursday 6 July 1893 was the Royal Wedding Day in London of Prince George, Duke of York (the future King George V) and Princess Victoria Mary of Teck at the Chapel Royal, St. James's Palace. The notice stands in the front-page *Personal, &c.* column of *The Standard* (no. 21,530, p. 1, col. 2) under the clear heading `JULY 6.—`.
- **The message** (`reading_1893-07-06.md`): "What a focus of bright rays-of thoughts and feelings in convergency! Still in the vasty confluence i'd drop and softly blend my little rill of love-the roses' scent be ever with you!!!"
- **Who.** Unsigned; the poetic imagery of a vast confluence of thoughts and feelings on July 6th evokes the nationwide celebration of the Royal Wedding while sending a private wish to an unnamed recipient.

## The key

One 26-letter shift rule (`cipher + 1 mod 26`, `key.tsv`), recovered uniquely from the ciphertext alone by `derive_key.py` (`shift_+1`: `-2.3414` vs runner-up `revslide_21` `-6.9434` on the repository's general `en-modern` order-4 LM). Twenty-one distinct cipher letters occur in the 145-letter notice; the remaining five (`i`, `j`, `p`, `w`, `y`) follow directly from the shift rule.

## Slips of the print

Three single-letter slips are recorded in `slips.tsv` and marked with `[ ]` in `reading_1893-07-06.md`:

- `bqhfgs` -> `[b]right` (line 1): `b` left unshifted in place of `a` (plain `b`, which is shifted correctly to `a` in `akdmc` = *blend* and `ad` = *be*).
- `bumektdmbd` -> `c[o]nfluence` (line 3): turned sort `u` set upside-down in place of `n` (plain `o`; compare `bnmudqfdmbx` = *convergency* on the line directly above).
- `qnrdq'` -> `rose[s]'` (line 4): `q` set in place of `r` (plain `s`).

## Transcription doubts

- `bumektdmbd` (line 3) - read: `bumektdmbd`; checked: image (4x zoom), blind second transcription, decode. Direct side-by-side comparison with `bnmudqfdmbx` (line 2) and `knud` (line 4) confirms the second letter is an open-topped `u` (a turned sort for `n`), recorded in `slips.tsv` as a hole.

## Remaining gaps

- `bqhfgs` (`[b]right`), `bumektdmbd` (`c[o]nfluence`), `qnrdq'` (`rose[s]'`): 3 words, blocker: needs-physical-access. All three are clear single-letter print or copy slips on the native scan; only the original manuscript notice submitted to *The Standard* (not known to survive) could show the sender's handwritten letters.

## Escalation

- [x] siblings: searched English newspapers on Newspapers.com (1893) for `zmc sgd` and (1850-1910) for `sgd xnt`; no other notice from this correspondent was found.
- [x] clear-pages: inspected surrounding *Personal, &c.* notices on page 1; none connect to `JULY 6.`.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription from a 2x crop plus 4x pixel comparison of `bumektdmbd`.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* 6 July 1893 and `Vgzs z enbtr` returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`409687924`), native full-page dimensions (`3596x4833`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1893 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+1` uniquely from the ciphertext alone on `en-modern` order-4 LM and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1893-07-06.txt` and `validation.tsv` and confirms 31 of 34 words (91.2%) and 142 of 145 letters (97.9%) exact, with all 3 slips matched in `slips.tsv`.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.34139` vs null mean `-7.08991`, sd `0.52002`, `z = 9.13`, `p = 0.0002`).
- `docs/_replay.py standard1893july6 --check`: reproduces with 0 unmarked differences (31/34 words, 142/145 units exact).
- `docs/_validate.py standard1893july6`: verdict `pass` on `en-modern` (145 tokens, 21 types, random keys `z = 8.9`, shuffled refit `z = 28.2`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.
