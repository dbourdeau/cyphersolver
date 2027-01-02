# dockray1876: Florida Republican cipher telegrams (Tallahassee to Jacksonville, 20-21 November 1876)

Status: already solved (Prof. Edward S. Holden deciphered all three telegrams in 1879 and the House printed cipher, key and readings; see Prior art). Our own reading is a later, independent one, made from the cipher text alone without knowledge of Holden: 19 of 19 cipher words (100.0%) and 94 of 94 cipher letters (100.0%) decoded mechanically with no smoothing and no holes; 16 of 19 cipher words, 84.2%, and 91 of 94 cipher letters, 96.8%, from the blind second reader's first-choice shapes alone before settling three faint single-letter strokes from their blind allowed-shape sets under the separately established key. All three texts meet the repository read bar.

## The documents

Library of Congress, Manuscript Division, James A. Garfield Papers, Series 17 (Miscellany, 1849-1881), Subseries 17K (*Telegrams, Dispatches and Codebook, 1876-1879; Election of 1876; Telegraph Dispatches*), `mss219560408`, pp. 60, 71, and 72 (public-domain IIIF scans retrieved from `tile.loc.gov`; linked with SHA-256 checksums and pixel dimensions in `sources.tsv` and not included here). Other pages checked in the volume yielded nothing further ready to read in this key.

All three items are original Western Union Telegraph Company sending blanks written in Tallahassee on 20-21 November 1876 and addressed to Jacksonville Republican leaders, mixing monoalphabetic cipher words (dash-separated on pp. 71 and 72) with four unenciphered codewords or personal names (`Vermont`, `Timothy`, `Cooper`, `John`):

1. **`brown-1876-11-20-higgins` (p. 60):** Headed `Tallahassee Nov 20 1876`, addressed `To Edwin Higgins, Jax`, signed `Brown`, marked `Collect 64` (3 cipher words, 17 cipher letters, plus clear-text codeword `Vermont`).
2. **`dockray-1876-11-21-bisbee` (p. 71):** Headed `Tallahassee Nov 21 1876`, addressed `To H. Bisbee Jr., Jacksonville`, signed `F. A. Dockray`, marked `52 Paid 166+176` and `charge M. Martin` at lower left (9 cipher words, 51 cipher letters, plus clear-text codeword `Timothy`).
3. **`brown-1876-11-21-higgins` (p. 72):** Headed `Tallahassee Nov 21 1876`, addressed `To Edwin Higgins, Jacksonville Fla`, signed `Brown`, marked `Collect 91` (7 cipher words, 26 cipher letters, plus clear-text codewords/names `Vermont`, `Timothy`, `Cooper`, `John`).

No period decipherment, key sheet, or interlinear gloss appears on any of the three manuscript blanks.

## How the cipher works

All three telegrams use a single monoalphabetic substitution on the 26-letter English alphabet with word divisions preserved and proper-name codewords left in clear text (`key.tsv`, 22 of 26 pairs attested). The recovered table has a regular four-block split-alphabet structure (splitting the 26-letter alphabet into blocks of 7, 6, 6, and 7 letters and permuting the blocks):

- Plaintext `a..g` (7) -> ciphertext `n..t` (`+13`)
- Plaintext `h..m` (6) -> ciphertext `a..f` (`-7`)
- Plaintext `n..s` (6) -> ciphertext `u..z` (`+7`)
- Plaintext `t..z` (7) -> ciphertext `g..m` (`-13`)

Decryption maps ciphertext `a..f -> h..m`, `g..m -> t..z`, `n..t -> a..g`, and `u..z -> n..s`. Every one of the 22 attested ciphertext letters across the 94 enciphered letters obeys this exact rule with zero exceptions; four pairs (`k -> x`, `m -> z`, `s -> f`, `x -> q`) do not occur in these three telegrams.

Worked line (`dockray-1876-11-21-bisbee`, p. 71, line 1: `Timothy - znlz - anir - ovga -`):
- `Timothy` appears in clear text (codeword)
- `z -> s`, `n -> a`, `l -> y`, `z -> s` gives `says`
- `a -> h`, `n -> a`, `i -> v`, `r -> e` gives `have`
- `o -> b`, `v -> o`, `g -> t`, `a -> h` gives `both`

`python3 decode.py --check` applies `key.tsv` mechanically to `transcription.txt` and reproduces `decryption.txt` (19 cipher words, 94 cipher letters). `python3 derive_key.py --check` recovers all 22 attested pairs blind from `transcription.txt` alone under `en-modern` (`order=4`, `spaces=True`, LM score `-1.5683` nats/char, 22/22 agreement with `key.tsv`). `python3 control.py` tests `key.tsv` against 25 non-trivial Caesar shifts (beats `25/25`, max `-5.3969`) and 1,000 random bijections under `en-modern` (mean `-9.0251 +/- 0.6877`, max `-6.6220`, `z = 10.84`, `0/1000` beats). Statistical validation (`docs/_validate.py`) on the 94 cipher tokens (`validation.tsv`, 22 types, 0.0 polyphony) passes (`-1.999` vs random keys `-7.352`, `z = 8.6`; shuffled refit `-3.672`, `z = 21.2`).

## What was happening

In late November 1876, Florida's four electoral votes were among the three Southern returns deciding the disputed presidential election between Republican Rutherford B. Hayes and Democrat Samuel J. Tilden, while control of Florida's state government and 2nd Congressional District hung on the same county returns. The State Canvassing Board was preparing to meet in Tallahassee amid competing legal challenges before the Florida Supreme Court (*State ex rel. Drew v. McLin*).

The correspondents and figures named in these three Tallahassee-to-Jacksonville dispatches were central Republican operatives in Duval County and Tallahassee:
- **Edwin Higgins** (recipient of pp. 60 and 72) was Clerk of the Circuit and County Courts for Duval County (Jacksonville) and a member of the Duval County Canvassing Board.
- **Horatio Bisbee Jr.** (recipient of p. 71) was the Republican candidate for Congress in Florida's 2nd District and former U.S. Attorney for the Northern District of Florida.
- **Frederick A. Dockray** (sender of p. 71, charging the message to Florida State Penitentiary Warden Malachi Martin, `charge M. Martin`) was an active Florida Republican political agent in Tallahassee.
- **Almon R. Meek** (`Frrd -> Meek` on p. 72) was Chief Supervisor of Elections for the Northern District of Florida and a former Florida Attorney General, based in Jacksonville.

On 20 November, `Brown` wired Higgins that `"Vermont will return tonight"` (p. 60). The next day, 21 November, Dockray urgently instructed Bisbee in Jacksonville: `"Timothy says have both Judges Supreme Court come immediately. Answer."` (p. 71) — summoning the two Jacksonville-based Republican Florida Supreme Court justices (Chief Justice Edwin M. Randall and Associate Justice Robert B. Van Valkenburgh) to Tallahassee as mandamus litigation over the State Canvassing Board opened. The same day, `Brown` wired Higgins: `"Tell Vermont that Timothy says send Cooper with Meek to John."` (p. 72). The Western Union blanks were later subpoenaed by Congress and preserved in Rep. James A. Garfield's 1876 election papers (Subseries 17K).

## Transcription doubts

Two separate visual transcriptions were made from 1-bit black-and-white horizontal line strips of the full-resolution LOC scans; the second reader worked blind, without knowledge of the key, dates, or correspondents, and recorded every letterform allowed by the ink (`work/readers.tsv`). On pp. 60 and 71, both readers agreed 100% on every cipher word and every cipher letter (12 of 12 words, 68 of 68 letters). On p. 72, where parts of the cursive ink are faint along the printed rules, the blind reader's first-choice shapes matched 4 of 7 cipher words (`gang`, `zruq`, `jbga`, `gv`) and listed the settled letterform inside the ink-allowed shape set for the remaining 3 single-letter spots, giving an image-only blind first-choice count of 16 of 19 cipher words (84.2%) and 91 of 94 cipher letters (96.8%), rising to 19 of 19 cipher words (100.0%) and 94 of 94 cipher letters (100.0%) once those three faint strokes are settled under the separately established key from pp. 60 and 71.

- `e` in `gree` (p. 72, L1.W01, pos 4) - read: `e` (`tell`); checked: image, decode, transcription; Pass 1 read `gree` while the blind reader read `grec-` noting pos 4 `{c, e, i, r}` because the faint final loop opens slightly at the right; the key established on pp. 60 and 71 (`e -> l` 3x, `c -> j` in `Chqtrz`) settles pos 4 as `e` (`tell` vs `telj`, `telv`, `tele`)
- `l` in `znlz` (p. 72, L2.W05, pos 3) - read: `l` (`says`); checked: image, decode, transcription; Pass 1 read `znlz` while the blind reader read `zniz-` noting pos 3 faint/broken in 1-bit threshold `{i, l, e, c, r, o}`; the key established on p. 71 (where the exact same word `znlz = says` is crisp and agreed blind) settles pos 3 as `l` (`says` vs `savs`)
- `r` in `Frrd` (p. 72, L3.W09, pos 2) - read: `r` (`Meek`); checked: image, decode, transcription; Pass 1 read `Frrd` while the blind reader read `Fird-` noting pos 2 `{i, r}` due to an ink speck above the slant line; the key established on pp. 60 and 71 (`r -> e` 9x, `i -> v` in `anir = have`) settles pos 2 as `r` (`Meek` — Almon R. Meek, Chief Supervisor of Elections in Jacksonville — vs `Mvek`)
- `Vermont` (p. 60, L1.W01, clear text) - read: `Vermont` (clear-text codeword, not counted in cipher denominator); checked: image, decode, transcription; the blind reader read `Vermut` noting five minims along the ruled line `{m+u, m+n, compressed m+o+n}`, and the same clear-text codeword appears plainly as `Vermont` on p. 72 (`L1.W02`)

## Remaining gaps

- **Four unattested alphabet pairs (`k -> x`, `m -> z`, `s -> f`, `x -> q`)** - blocker: too-short; none of these four pairs occurs across the 94 cipher letters of pp. 60, 71, and 72 (22 of 26 pairs attested, all conforming to the four-block split-alphabet rule); another original Tallahassee sending blank in the same key containing plaintext `f`, `q`, `x`, or `z` is needed to attest them directly.
- **Identity of clear-text codewords (`Vermont`, `Timothy`, `Cooper`, `John`, and signature `Brown`)** - blocker: needs-physical-access; these proper names were transmitted unenciphered as cover names or personal references and are not deciphered by the substitution table; contemporary Florida Republican correspondence or Potter Committee testimony is needed to identify the individuals behind `Vermont`, `Timothy`, and `Brown` with certainty.

## Prior art

**Corrected 1 January 2027: these telegrams were read before, in 1879.** Our earlier statement that no prior reading was found was wrong. Prof. Edward S. Holden, U.S. Navy, deciphered all three from the cipher text for the Potter Committee. His report of 21 February 1879 prints them with their key and readings (House Misc. Doc. No. 31, 45th Congress, 3rd session, part 4: Key A, pp. 329-330; telegrams nos. 274, 275 and 276, p. 369; Google Books `eq6KsqQxR20C`). He says that he obtained the key from two messages of sixteen cipher words in twenty minutes. His Key A gives all 26 letters, four of them marked as doubtful (`f`, `g`, `q`, `x`), and has the same four blocks as ours.

Our key was recovered from the cipher text alone, without knowledge of this print. It is an independent second solution, not the first (`first_break: false`). The print was missed because we had searched only Reid's *The Cipher Dispatches* (New-York Tribune Extra No. 44, January 1879), which does not have these telegrams, this repository and the web, and had not opened the committee volume.

Holden's readings against ours, word by word:

| Page | Holden's no. | Holden prints | Ours | Which the image supports |
|---|---|---|---|---|
| p. 60 | 276 | `to-night` | `tonight` | The same word, `gvubtag`; spelling only. |
| p. 71 | 274 | no difference | | |
| p. 72 | 275 | `mee(k?)` | `Meek` | Ours. The last letter of `Frrd` is a clear `d`, and `d = k` follows from the block rule, which Holden's own Key A also gives. He only marks the letter as doubtful. |

All other words are the same.

## Provenance and licence

Contributed by Andrew Beling, with AI agents, 31 December 2026, CC BY 4.0. Transcriptions, ciphertext-only key recovery, and controls were performed by AI agents (using `decode.py`, `derive_key.py`, `control.py`, `docs/_replay.py`, and `docs/_validate.py`). No person has compared the transcriptions against the Library of Congress scans yet.
