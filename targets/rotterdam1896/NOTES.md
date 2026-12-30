# The em-dash numeric personal notice in Rotterdamsch Nieuwsblad (30 November 1896)

Status: read (9 of 10 cipher words exact, 90.0%, short-text floor; 32 of 33 numeric tokens exact, 97.0%); key recovered from ciphertext-only; no earlier reading found.

## Provenance and visual inspection

- Printed in *Rotterdamsch Nieuwsblad* (Rotterdam), No. 5741, Monday 30 November 1896, page 3, set between two horizontal rules below an *Erwtensoep* notice (`Oostmolenstraat No. 11`) and above a mandolin-lesson advertisement (`WAANDERS`) (Koninklijke Bibliotheek / Delpher article `ddd:010177931:mpeg21:a0131`; native page scan `ddd:010177931:mpeg21:p015:image`, `4253x6086` px JP2, `sources.tsv`).
- Transcribed from a magnified native-resolution grayscale crop of the KB Delpher scan by two AI passes (the second completely blind, given only the cropped page image with no key or prior text). Both passes agreed on 33 of 33 numeric tokens (100%), correcting heavily garbled KB OCR (which had mangled the opening two words and the final numeral). No person has yet compared the transcription with the page scan.
- An earlier, much longer dotted `A=1..Z=26` personal advertisement in the same newspaper (five years earlier, by unrelated correspondents using space word division and `25=y=ij`) is packaged separately in `../rotterdam1891/`.

## How the cipher works

Each letter is replaced by its standard alphabetical rank (`1 = a`, `2 = b`, ..., `26 = z`), with periods (`.`) separating letters inside a word and long em-dashes (`—`) separating words (`word_division: "separator symbol"`). The full table is in `key.tsv`.

Worked example (line 2 of the cipher, after the wrapped `20` completing *komt*):

| Cipher group | Tokens | Plain letters | Dutch word |
|---|---|---|---|
| `8.5.20` | `8 5 20` | `h e t` | *het* ("it") |
| `4.1.20` | `4 1 20` | `d a t` | *dat* ("that") |
| `9.11` | `9 11` | `i k` | *ik* ("I") |

Only one digit in all 33 numeric tokens fails to yield Dutch directly: the second word is printed `3.15.5` (`coe`) where `8.15.5` (*[hoe]*, "how") is required — a classic compositor misreading of a handwritten `8` as `3`. The closing verb `8.15.15.18.20` decodes verbatim as `hoort` (*dat ik niets van u hoort*, a characteristic colloquial Rotterdam first-person singular `-t` ending, or a minor writer's inflectional slip for standard Dutch *hoor*); following repository convention, the reading prints the key's exact output (`hoort`) and explains the idiom in `translation.md`.

## What was happening

In late-nineteenth-century Rotterdam, the classified pages of *Rotterdamsch Nieuwsblad* served as a discreet public message board for private personal notices (alongside earlier coded columns such as `../wolhouden1879/` and `../rotterdam1891/`). On Monday 30 November 1896, an anonymous correspondent signing with a large centered oval display character (`O` or `0`) placed this brief four-line numeric appeal asking "Grit" (*Grietje* / *Margaretha*): *"Grit, [how] is it that I hear nothing from you."* Neither correspondent is identified.

## Cryptanalysis and verification

- **Non-circular key recovery (`derive_key.py --check`):** Exhaustive scoring of 104 alphabetical numeric encodings (all 26 circular shifts of forward, reversed, 25-letter `I=J`, and 25-letter no-`Q` alphabets) on the repository's general `nl-modern` order-4 character language model automatically selects `fwd26_shift_00` (`A=1..Z=26`, `-2.16876 nats/char`), beating runner-up `noq25_shift_00` (`-5.10020`) by `+2.93144 nats/char`.
- **Mechanical replay (`decode.py --check`, `docs/_replay.py --check`):** Confirms 9 of 10 cipher words exact (90.0%, short-text floor; 32 of 33 numeric tokens = 97.0%), 1 marked single-digit slip (`[hoe]`), and 0 unmarked silent differences.
- **Statistical control (`control.py`):** A 5,000-trial random permutation control (`control.py`) on `nl-modern` yields `obs = -2.16876` vs null `-7.58693 +/- 0.79699` (`z = +6.80`, `p = 0.0`). Because the notice has 33 numeric tokens (below `docs/_validate.py`'s 40-token / 80-letter monoalphabetic-refit floor), `docs/_validate.py` is recorded as `not applicable` (just as on other short fixed-rule newspaper notices such as `../nieuws1880/` and `../batavia1916/`).

## Transcription doubts

- `L01` `18` and `3.15.5`: in `18`, the `8` is lightly inked on its upper-left curve with both loops closed (allowed shapes: `8`, remotely `3`); in `3.15.5`, the initial `3` is clearly printed `3` (not `8`), while the top bars of the two `5`s are lightly inked - read: `18` (`r` in *Grit*) and `3.15.5` literally in `transcription.txt`, emended in brackets as `[hoe]` in `reading.md`; checked: image, decode, second blind AI transcription.
- `L05` `0` (large centered narrow oval display glyph below the text): visually indistinguishable between uppercase `O` and digit `0` (allowed shapes: `O` or `0`) - read: cleartext signature `{0}` in `transcription.txt` and noted as `O` (or `0`) outside the cipher decode in `reading.md`; checked: image, decode, second blind AI transcription.

## Remaining gaps

- **Line 1 word 2 `[hoe]` (1 word, printed `3.15.5` = `coe`)** (blocker: `needs-physical-access`). The 1896 newspaper clearly prints `3.15.5`; only the original handwritten advertisement copy (not preserved) could confirm whether the `8` -> `3` error occurred in handwriting or typesetting.
- **Identities of "Grit" and signer `O`/`0`** (blocker: `no-key-material`). No surname or address accompanies the notice.

## Escalation

- [x] siblings: searched *Rotterdamsch Nieuwsblad* (October 1896 – January 1897, and broader 1888–1897) in KB Delpher for numeric `A=1..Z=26` advertisements; no reply or second notice in the 1896 exchange was found. The only other dotted `A=1..Z=26` personal advertisement located in *Rotterdamsch Nieuwsblad* in that decade is the unrelated 1891 notice (`../rotterdam1891/`).
- [n/a] clear-pages: standalone newspaper classified advertisement; no clear manuscript or draft exists.
- [n/a] known-keys: zero-free-parameter alphabetical rank mapping (`A=1..Z=26`).
- [x] print: searched *Rotterdamsch Nieuwsblad* (Nov 1896 – Jan 1897), this repository, and the open web on 29 December 2026; no earlier reading or reprint found.
- [n/a] key-rebuild: fixed alphabetical rule recovered automatically by `derive_key.py`.
- [x] retry: verified every digit against a magnified native scan crop in two blind AI passes; the sole corrupted word (`3.15.5` -> `[hoe]`) is marked in `[ ]`.

## Prior art

No earlier reading found in this repository (`targets/`, `catalogue.json`, open pull requests), KB Delpher (1896–1897), or open web searches on 29 December 2026.

## Provenance and licence

Transcription, key, scripts, reading, translation, and notes by Andrew Beling (`ajbeling`), with AI agents, released under CC BY 4.0. Source scan from Koninklijke Bibliotheek (Delpher, open access; image not committed to this repository).
