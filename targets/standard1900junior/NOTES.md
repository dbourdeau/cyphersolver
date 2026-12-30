# Personal notice to JUNIOR signed K. H. D. in The Standard (London), 25 January 1900 (`standard1900junior`)

Status: read (29 Dec 2026). One notice, 28 cipher words, 126 cipher letters. From the native scan alone, 28 of 28 cipher words (100.0%) and 126 of 126 cipher letters (100.0%) match the recovered key exactly, with 0 slips. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Thursday 25 January 1900 (no. 23,582) | p. 1, col. 2 (*Personal, &c.*) | Roman, 4 lines (`JUNIOR.—...—K. H. D.`) | 28 | 28 (100.0%) | 0 | no |

## How the cipher works

The notice uses a **forward Caesar shift by 1** (`plain -> cipher` advances each letter one step forward in the 26-letter English alphabet: `a -> b`, `b -> c`, ..., `z -> a`; decoding shifts each cipher letter one step backward, `-1` or `+25 mod 26`). Every cipher word is separated by a full stop (`Opuijoh. up. qsfwfou. ...`); the heading `JUNIOR.—` and signature `—K. H. D.` stand in clear text.

A worked line (opening six words, sign by sign):

    O p u i j o h .   u p .   q s f w f o u .   b o e .   z p v s .   g b u i f s .
    N o t h i n g .   t o .   p r e v e n t .   a n d .   y o u r .   f a t h e r .

"Nothing to prevent and your father..."

## What was happening

- **The paper.** *The Standard* (London), Thursday 25 January 1900 (no. 23,582), page 1, column 2 (*Personal, &c.*).
- **The message** (`reading_1900-01-25.md`): "Nothing to prevent and your father will arrange as to certificate but of course the longer your absence the worse for you no one authorized to follow you."
- **Context.** Addressed to `JUNIOR` and signed `K. H. D.`, the message urges a missing or absent son to return home: nothing stands in the way, his father will handle the certificate (likely a medical, military, or marriage/registrar certificate), longer absence will only make matters worse for him, and no one has been authorized to pursue him.
- **Who.** Only the pseudonym `JUNIOR` and initials `K. H. D.` appear; full identities are not known.

## The key

One 26-letter shift rule (`cipher - 1 mod 26`, `key.tsv`), recovered uniquely from the ciphertext alone by `derive_key.py` (`shift_+25`: `-1.8500` vs runner-up `revslide_9` `-6.4699` on the repository's general `en-modern` order-4 LM). Twenty-one distinct cipher letters occur in the 126-letter notice; the remaining five (`k`, `l`, `n`, `r`, `y`) follow directly from the shift rule.

## Slips of the print

None (`slips.tsv` has no error rows). All 28 words and 126 letters decode verbatim without correction (note `bvuipsjafe` yields Oxford-spelled `authorized`).

## Transcription doubts

- `gpmmpx.` (line 4, *follow*) - read: `gpmmpx.`; checked: image (4x zoom), blind second transcription, decode. The left margin of line 4 is lightly inked; between the two `p` glyphs stand six x-height vertical stems in two equal 3-stem groups, with a faint break in the second arch of the first `m` (blind preferred reading `gpmmpx.`).

## Remaining gaps

None. All 28 cipher words (126 letters) decode verbatim with 0 holes.

## Escalation

- [x] siblings: searched English newspapers on Newspapers.com (June 1899-December 1900) for `uif boe` and `Personal uif zpv`; only this 25 January 1900 notice appeared.
- [x] clear-pages: inspected surrounding *Personal, &c.* notices on page 1; none connect to `JUNIOR` or `K. H. D.`.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription from a 2x crop plus 4x zoom of line 4.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* 25 January 1900 and `Opuijoh` returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`409745828`), native full-page dimensions (`3992x5307`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1900 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+25` uniquely from the ciphertext alone on `en-modern` order-4 LM and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1900-01-25.txt` and `validation.tsv` and confirms 28 of 28 words (100.0%) and 126 of 126 letters (100.0%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -1.85002` vs null mean `-7.29086`, sd `0.65392`, `z = 8.32`, `p = 0.0002`).
- `docs/_replay.py standard1900junior --check`: reproduces with 0 unmarked differences (28/28 words, 126/126 units exact).
- `docs/_validate.py standard1900junior`: verdict `pass` on `en-modern` (126 tokens, 21 types, random keys `z = 8.7`, shuffled refit `z = 22.7`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.
