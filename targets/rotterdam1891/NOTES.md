# The "Aanminnige Bertha!" numeric notice in Rotterdamsch Nieuwsblad (17 November 1891)

Status: read (84 of 85 cipher words exact, 98.8%; 416 of 417 numeric tokens exact, 99.8%); key recovered from ciphertext-only; no earlier reading found.

## Provenance and visual inspection

- Printed in *Rotterdamsch Nieuwsblad* (Rotterdam, publisher A. W. Sijthoff), Tuesday 17 November 1891, page 3, advertisement order number `7793 30`, headed in bold display type **Aanminnige Bertha!** (Koninklijke Bibliotheek / Delpher article `ddd:011001419:mpeg21:a0019`; native page scan `ddd:011001419:mpeg21:p003:image`, `4311x6130` px JP2, `sources.tsv`).
- Transcribed from magnified native-resolution grayscale crops of the KB Delpher scan by two AI passes (the second completely blind, given only the cropped page images with no key or prior text). Both passes agreed on 417 of 417 numeric tokens (100%). No person has yet compared the transcription with the page scan.
- A later standalone personal advertisement in the same newspaper using the same textbook dotted `A=1..Z=26` numeral scheme (five years later, by unrelated correspondents with em-dash word dividers) is packaged separately in `../rotterdam1896/`.

## How the cipher works

Each letter of the 26-letter alphabet is replaced by its alphabetical rank (`1 = a`, `2 = b`, ..., `26 = z`), separated by periods (`.`), with spaces separating words and hyphens (`-`) marking line wraps. The Dutch digraph *ij* is encoded as single number `25` (*y*) in all three occurrences (`tyd`, `werkelykheid`, `pryken`), while *i* (`9`) and *j* (`10`) are encoded separately elsewhere (`blaadjes`, `ontplooien`). The full table is in `key.tsv`.

Worked example (line 1 of the cipher, after the cleartext heading *Aanminnige Bertha!*):

| Cipher group | Tokens | Plain letters | Dutch word |
|---|---|---|---|
| `23,5.12.4.18.1.` | `23 5 12 4 18 1` | `w e l d r a` | *Weldra* ("Soon") |
| `20,15.18.19.3.8.5.14.` | `20 15 18 19 3 8 5 14` | `t o r s c h e n` | *torschen* ("bear") |
| `21,23.5` | `21 23 5` | `u w e` | *uwe* ("your") |

The compositor occasionally picked a comma (`,`) instead of a period (`.`) as an intra-word separator (`23,5`, `20,15`, `21,23`, `11,15`, `19,20`, `5,13`, `7.5,11`), once set an internal hyphen (`11-1`), left six intra-word periods un-inked (`20 25.4.`, `11,15.21.4 5.`, `5.18.4.5.18 22 5.14.`, `4 5.`, `8.1 18.5.`, `8.5.18 11.5.14.20.`), and introduced three word-boundary glitches (`knophaar` run together, `groots te` split by a space, and `blaadje / s` wrapped across lines 10–11 without a trailing hyphen). Only one numeral pair in the entire 417-token notice is corrupted: `2.12.9.20.5.14.2.12.1.1.4.10.5.19.` (`blitenblaadjes`) on line 22, where `12` was transposed for `21` in `buiten` (*[buitenblaadjes]*, "outer petals"). Even if the three spacing/wrap quirks were counted alongside that single digit transposition, 82 of 85 words (96.5%) remain exact.

## What was happening

Founded in 1878 by the Leiden publisher A. W. Sijthoff, the *Rotterdamsch Nieuwsblad* quickly became Rotterdam's most widely read daily newspaper, carrying dense classified and personal columns where readers placed coded messages (including the earlier 1879–1880 modified-ROT13 correspondence in `../wolhouden1879/` and the 1896 notice in `../rotterdam1896/`).

On Tuesday 17 November 1891, an anonymous admirer addressed "Gracious Bertha!" (*Aanminnige Bertha!*) in a 27-line numeric prose poem marking her approaching "thousand weeks" (*duizend weken* — roughly 19 years and 2 months of age, a late-nineteenth-century milestone greeting). The message compares her youth to a rosebud reaching its fullest growth (*haar grootste wasdom*), warns that the cold breath of reality (*de koude adem der werkelijkheid*) will too soon assail the petals, and wishes that her high spirits ennobled into courage for life (*uwe overmoed geadeld tot levensmoed*) will keep the flower blooming even if a chill touch makes the outer petals curl — for if the heart is sound, one recognizes the character of the rose. Neither Bertha nor the sender is identified.

## Cryptanalysis and verification

- **Non-circular key recovery (`derive_key.py --check`):** Exhaustive scoring of 104 alphabetical numeric encodings (all 26 circular shifts of standard forward, reversed, 25-letter `I=J`, and 25-letter no-`Q` alphabets) under the repository's general `nl-modern` order-4 character language model automatically selects `fwd26_shift_00` (`A=1..Z=26`, `-2.16929 nats/char`), beating the runner-up `noq25_shift_00` (`-4.01637`) by `+1.84708 nats/char`.
- **Mechanical replay (`decode.py --check`, `docs/_replay.py --check`):** Confirms 84 of 85 cipher words exact (98.8%; 416 of 417 numeric tokens = 99.8%), 1 marked emendation (`[buitenblaadjes]`), and 0 unmarked silent differences.
- **Statistical validation (`docs/_validate.py`, `control.py`):** `docs/_validate.py rotterdam1891` returns `verdict: pass` on `nl-modern` (`417` tokens, `24` types, reading `-2.169`, polyphony `0.0`; Null 1 random keys `-7.135 +/- 0.521`, `z = +9.5`, `p = 0.005`; Null 2 shuffled refit `-4.415 +/- 0.072`, max `-4.324`, `z = +31.4`). The 5,000-trial random permutation control (`control.py`) yields `obs = -2.16929` vs null `-7.57747 +/- 0.60890` (`z = +8.88`, `p = 0.0`).

## Transcription doubts

- `L01` `20,15` and `L05` `13.`: baseline punctuation mark slightly curved/low (allowed shapes: `,` or `.`, does not affect numeric tokens) - read: `,` and `.` respectively (numerals `20`, `15` = *to* in *torschen*; `13` = *m* in *wasdom*); checked: image, decode, second blind AI transcription.
- `L10` `11.5.12.25`: the `2` of `12` is heavily inked in its upper curve so it partially closes, while retaining the flat horizontal base of `2` (allowed shapes: `2`, remotely `8` or `3`) - read: `12` (`l`, giving *werkelykheid*); checked: image, decode, second blind AI transcription.
- `L13` `5.18.4.5.18 22 5.14. ;` and `4.1.1.18.-`: several intra-word dots are faint or un-inked (`18 22 5`), and the tiny dot after `14` sits close to the foot of `4` - read: `5, 18, 4, 5, 18, 22, 5, 14` (*erderven*) and `4, 1, 1, 18` (*daar*); checked: image, decode, second blind AI transcription.
- `L22` `2.12.9.20.5.14.2.12.1.1.4.10.5.19.`: clearly printed `12` (not `21`) on the native scan (`blitenblaadjes`), confirming a compositor digit-transposition slip - read: `12` literally in `transcription.txt`, emended in brackets as `[buitenblaadjes]` in `reading.md`; checked: image, decode, second blind AI transcription.

## Remaining gaps

- **Line 22 `[buitenblaadjes]` (1 word, printed `2.12.9.20.5.14.2.12.1.1.4.10.5.19.` = `blitenblaadjes`)** (blocker: `needs-physical-access`). The 1891 letterpress clearly prints `12` for `21`; only the manuscript advertisement copy (not preserved) could confirm whether the digit transposition originated with the writer or the typesetter.
- **Identities of "Bertha" and the anonymous sender** (blocker: `no-key-material`). The notice carries only the first name *Bertha* and the newspaper's internal receipt number `7793 30`.

## Escalation

- [x] siblings: searched *Rotterdamsch Nieuwsblad* (1888–1897) in KB Delpher for `"Bertha"`, `"Aanminnige"`, and dotted `A=1..Z=26` numeric advertisements; no other Bertha cipher notice appeared (other Oct–Nov 1891 Bertha hits are theatre notices for Oskar Wijkander's play *Bertha Malm*). The only other dotted `A=1..Z=26` personal advertisement located in *Rotterdamsch Nieuwsblad* in that decade is an unrelated 10-word notice five years later (`../rotterdam1896/`).
- [n/a] clear-pages: standalone newspaper classified advertisement; no clear manuscript or editorial draft is known.
- [n/a] known-keys: zero-free-parameter alphabetical rank mapping (`A=1..Z=26`, `25=y=ij`).
- [x] print: searched *Rotterdamsch Nieuwsblad* (Nov 1891 – Mar 1892), all KB Delpher newspapers (1891–1893), this repository, and the open web on 29 December 2026; no earlier reading or reprint found.
- [n/a] key-rebuild: fixed alphabetical rule recovered automatically by `derive_key.py`.
- [x] retry: checked every numeral against magnified native scan crops in two blind AI passes; the sole corrupted word (`blitenblaadjes`) is marked in `[ ]`.

## Prior art

No earlier reading found in this repository (`targets/`, `catalogue.json`, open pull requests), KB Delpher (1891–1893), or open web searches on 29 December 2026.

## Provenance and licence

Transcription, key, scripts, reading, translation, and notes by Andrew Beling (`ajbeling`), with AI agents, released under CC BY 4.0. Source scan from Koninklijke Bibliotheek (Delpher, open access; image not committed to this repository).
