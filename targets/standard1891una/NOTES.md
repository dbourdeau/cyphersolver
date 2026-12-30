# Personal notice signed UNA in The Standard (London), 10 February 1891 (`standard1891una`)

Status: read (29 Dec 2026). One notice, 29 cipher words, 96 cipher letters. From the native scan alone, 29 of 29 cipher words (100.0%) and 96 of 96 cipher letters (100.0%) match the recovered key exactly, with 0 slips. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Tuesday 10 February 1891 (no. 20,778) | p. 1, col. 2 (personal column) | Roman, 3 lines (`5.—...—UNA.`) | 29 | 29 (100.0%) | 0 | no |

## How the cipher works

The notice uses a **forward Caesar shift by 1** (`plain -> cipher` advances each letter one step forward in the 26-letter English alphabet: `a -> b`, `b -> c`, ..., `z -> a`; decoding shifts each cipher letter one step backward, `-1` or `+25 mod 26`). Word division, sentence capitalization, and punctuation are preserved; the numbered drop-cap prefix `5.—` and signature `—UNA.` stand in clear text.

A worked line (opening seven words, sign by sign):

    X i f o   z p v   i b w f   t f f o   u i j t   t f o e   n f
    W h e n   y o u   h a v e   s e e n   t h i s   s e n d   m e

"When you have seen this send me..."

## What was happening

- **The paper.** *The Standard* (London) carried one of late-Victorian Britain's busiest front-page personal ("agony") columns alongside *The Times*. This notice appears on page 1, column 2 of Tuesday 10 February 1891 (no. 20,778), headed with the drop numeral `5.` and signed `UNA.`.
- **The message** (`reading_1891-02-10.md`): "When you have seen this send me a letter to let me know, then i will at once send a letter to the usual place to wait for you."
- **Likely the same writers.** The notices headed `14.` and signed `26.` of 1889 (`../standard1889fourteen/`, the same shift of 1) and those from `5.` to `UNA` of July 1890 (`../standard1890una/`, a shift of 2) share the letters left at an aunt's town and the phrase "after seeing this, then shall know you have seen". This is an inference from the wording, not proved.
- **Who.** Signed `UNA.`; the sender's and recipient's full identities are not known.

## The key

One 26-letter shift rule (`cipher - 1 mod 26`, `key.tsv`), recovered uniquely from the ciphertext alone by `derive_key.py` (`shift_+25`: `-1.8057` vs runner-up `revslide_23` `-6.6559` on the repository's general `en-modern` order-4 LM). Twenty distinct cipher letters occur in the 96-letter notice; the remaining six (`a`, `c`, `h`, `k`, `r`, `y`) follow directly from the shift rule.

## Slips of the print

None (`slips.tsv` has no error rows). All 29 words and 96 letters decode verbatim without correction.

## Transcription doubts

- `xbju` (line 3, *wait*) - read: `xbju`; checked: image (2x zoom), blind second transcription, decode. The lower-right curve of `b` is lightly inked, but the ascender and upper bowl confirm `b`.
- `j` (line 2, *i*) - read: `j`; checked: image (2x zoom), blind second transcription, decode. Lightly inked with a faint leftward descender tail below the baseline.

## Remaining gaps

None. All 29 cipher words (96 letters) decode verbatim with 0 holes.

## Escalation

- [x] siblings: searched English newspapers on Newspapers.com (1890-1892) for `UNA zpv` and `uif zpv`; no other notice from this correspondent was returned.
- [x] clear-pages: checked the surrounding personal-column notices on the same page; none connect to `UNA.`.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription from a 2x crop.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* 10 February 1891 and `Xifo zpv ibwf` returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`409746070`), native full-page dimensions (`3827x4575`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1891 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+25` uniquely from the ciphertext alone on `en-modern` order-4 LM and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1891-02-10.txt` and `validation.tsv` and confirms 29 of 29 words (100.0%) and 96 of 96 letters (100.0%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -1.80569` vs null mean `-7.0494`, sd `0.72233`, `z = 7.26`, `p = 0.0002`).
- `docs/_replay.py standard1891una --check`: reproduces with 0 unmarked differences (29/29 words, 96/96 units exact).
- `docs/_validate.py standard1891una`: verdict `pass` on `en-modern` (96 tokens, 20 types, random keys `z = 7.0`, shuffled refit `z = 9.4`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.
