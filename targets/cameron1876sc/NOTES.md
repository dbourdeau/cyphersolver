# cameron1876sc: Secretary of War J. D. Cameron to Gov. D. H. Chamberlain, Washington, 25 November 1876 (NARA RG 107, M473 roll 94, frame 0753)

Status: read. This line is for Cameron's telegram of 25 November 1876, for which no earlier reading was found; the five later telegrams in the same key, which are in the two addition folders, were already deciphered and printed in 1879 (see the last section). 25 November: 19 of 20 cipher words (95.0%) decoded mechanically with zero smoothing after settling two blind-listed letterforms `{O, C}` and `{E, F}`; 17 of 20 words, 85.0%, and 93 of 95 letters, 97.9%, from the blind reader's first-choice shapes alone; 1 single-letter clerk omission `YSA.` -> `WEL.` -> `[well]` counted as 1 hole.

## The document

National Archives and Records Administration (US), Record Group 107, Microfilm Publication M473 (*Telegrams Collected by the Office of the Secretary of War (Bound), 1861-1882*), roll 94 (Volume 198, p. 153), NAID 294644848, frame 0753 (`2592x3216 px`). Public domain scan retrieved from `catalog.archives.gov`; linked with SHA-256 checksum and pixel dimensions in `sources.tsv` and not included here.

The telegram is written on a Western Union Telegraph Company blank headed `Washington Nov 25 1876` (time annotation `12-55`), addressed `To Gov. D. H. Chamberlain / Columbia South Carolina`. The entire message body and signature (`20` words, `95` letters) are written in crisp hand-printed block capitals, with one blank ruled line separating the third line of body text from the centered, larger signature word `KCBS.`. No period decipherment or interlinear gloss appears on the page or on the adjacent ledger pages (frames 0752 and 0754). Two days later, on 27 November 1876 (Vol. 198, p. 155, clear text), Secretary of War J. D. Cameron wired Col. H. M. Black at Columbia, `"Send cipher dispatch to Governor Chamberlain"`, confirming the Secretary of War's office sent this cipher dispatch.

## How the cipher works

The message uses a simple monoalphabetic substitution on the 26-letter English alphabet with word divisions and sentence punctuation preserved (`key.tsv`). Twenty-one distinct cipher letters occur across the 95 cipher letters; five alphabet letters (`I, J, M, Q, W`) do not appear in the message and are left unassigned in `key.tsv`.

Worked first line (`UZNSU CURSUSR VC ECAZBTLP HSXVSURPH.`):
- `U -> R`, `Z -> U`, `N -> G`, `S -> E`, `U -> R` gives `RUGER`
- `C -> O`, `U -> R`, `R -> D`, `S -> E`, `U -> R`, `S -> E`, `R -> D` gives `ORDERED`
- `V -> T`, `C -> O` gives `TO`
- `E -> C`, `C -> O`, `A -> L`, `Z -> U`, `B -> M`, `T -> B`, `L -> I`, `P -> A` gives `COLUMBIA`
- `H -> Y`, `S -> E`, `X -> S`, `V -> T`, `S -> E`, `U -> R`, `R -> D`, `P -> A`, `H -> Y` gives `YESTERDAY.`

The key was recovered from the ciphertext alone without any external key table or printed clear text. `python3 derive_key.py --check` recovers 20 of 21 cipher letters blind under the repository's `en-modern` character 4-gram model (`spaces=True`), leaving only the proper-noun singleton `n -> g` in `UZNSU = RUGER` (settled historically by Gen. Thomas H. Ruger's deployment). `python3 decode.py --check` applies `key.tsv` mechanically to `transcription.txt` and reproduces `decryption.txt`. `python3 control.py` scores the key under `lang/lm.py` (`en-modern`, order 4, `spaces=True`): `-1.8828` nats/char, beating `25/25` Caesar shifts (max `-7.1424`) and `1,000/1,000` random monoalphabetic permutations (mean `-8.9852 ± 0.7440`, max `-6.6274`, `z = 9.55`). A related telegram sent twelve days later by J. D. Cameron to Gen. C. C. Augur in New Orleans uses a different monoalphabetic key (`cameron1876la`).

## What was happening

On Saturday, 25 November 1876, the contested presidential and gubernatorial election in South Carolina reached a constitutional crisis. Both Republican incumbent Governor Daniel H. Chamberlain and Democratic challenger Wade Hampton III claimed victory after the 7 November vote, and South Carolina's electoral votes were among the three disputed Southern states deciding the Rutherford B. Hayes vs. Samuel J. Tilden presidential election.

On that exact day, 25 November 1876, the South Carolina Supreme Court held the Republican State Board of Canvassers in contempt for issuing certificates that excluded Edgefield and Laurens counties, fining each board member $1,500 and committing them to the Richland County jail. Meanwhile, Brig. Gen. Thomas H. Ruger (commanding the Department of the South) had just been ordered to Columbia (`"Ruger ordered to Columbia yesterday"`), where federal troops under his command secured the South Carolina State House before the Legislature convened on 28 November (corroborated by President Grant's public order of 26 November 1876 to Secretary Cameron printed in Walter Allen, *Governor Chamberlain's Administration in South Carolina*, 1888).

Secretary Cameron's secret wire reassures Chamberlain (`"Stand firm, all will be [well]"`) and asks immediately for news of the Supreme Court's proceedings (`"Report action of court today"`), signed with the code word `HOME.` (`KCBS.`). The `"Colonel Cook"` reported to be in Washington (`"Colonel Cook here."`) has not yet been identified from printed sources.

## Transcription doubts

Two separate visual transcriptions were made from an enlarged grayscale crop of frame 0753; the second reader worked blind, without knowledge of the key or context, and listed every letterform allowed by the ink (`work/readers.tsv`). Image-only count from blind first-choice shapes alone: 17 of 20 words (85.0%) and 93 of 95 letters (97.9%). Settling the two blind-listed shapes under the key established by the other 18 words raises the mechanical exact count to 19 of 20 words (95.0%), with W14 (`YSA.`) counted as 1 clerk-omission hole.

- Line 1, W03 (`VC`, pos 2) - read: `C` (`TO`); blind reader preferred `O` (`VO`) with `{O, C}` as visual alternatives, noting a heavy ink spot on the right side and a tiny gap at top-right; key established by the other 18 words gives `TO` vs `TF`; checked: image, decode, transcription
- Line 3, W15 (`USFCUV`, pos 3) - read: `F` (`REPORT`); blind reader preferred `E` (`USECUV`) with `{E, F}` as visual alternatives, noting that the printed ruled line runs directly along the base of the stem (whereas `E` in adjacent `PEVLCD` has an inked bottom bar with upward serif); the key established by the other 18 words fixes `e -> c` (ruling out `RECORT`), leaving `F` (`RE_ORT` -> `REPORT`, with singleton `f -> p`); checked: image, decode, transcription
- Line 2, W11 (`PAA`) and W12 (`YLAA`) - read: `A` (`ALL`, `WILL`); blind reader preferred `A` with `{A, R}` on the rounded-arch `A` strokes; preferred shapes match the key; checked: image, decode, transcription
- Line 1, W05 (`HSXVSURPH.`) and Line 2, W10 (`OLUB,`) - read: `X` (`YESTERDAY.`) and `O` (`FIRM,`); blind reader preferred `X` (`{X, K}`) and `O` (`{O, U, C}`); preferred shapes match the key; checked: image, decode, transcription

## Remaining gaps

- **Single-letter clerk omission in W14 (`YSA.` -> `WEL.` -> `[well]`)** (blocker: needs-physical-access). Both readers confirm the ink clearly reads `YSA.` with no second `A` (`L`). Counted honestly as 1 hole (`19/20 = 95.0%` exact words). Chamberlain's received copy at Columbia (if preserved in South Carolina state archives or Chamberlain papers) would confirm whether the omission occurred in Washington or in copying.
- **Identification of `Colonel Cook` (`ECACDSA ECCG`) and signature `HOME.` (`KCBS.`)** (blocker: needs-physical-access). The cipher letters are crisp on frame 0753 and `G` is a singleton in `ECCG` (`K` is the only unused plaintext letter forming an English surname after `COO_`). Contemporary Chamberlain or Cameron correspondence in manuscript archives would be needed to identify Colonel Cook's mission in Washington and confirm who used the signature `HOME.`.
- **Five unattested alphabet letters (`I, J, M, Q, W`)** (blocker: too-short). These five cipher letters do not appear in the 95-letter message, so their plaintext assignments cannot be determined from this telegram alone.

## Prior art

For this telegram of 25 November 1876, no earlier reading or printed clear text was found. Checked the full OCR text of Walter Allen, *Governor Chamberlain's Administration in South Carolina: A Chapter of Reconstruction in the Southern States* (New York, 1888; Internet Archive `governorchamberl00alle`, which prints President Grant's 26 November 1876 order to Cameron but omits this 25 November cipher telegram), Internet Archive full-text search of *South Carolina in 1876* (44th Congress, 2nd Session, `southcarolinain101phil` and `southcarolinain102phil`, 0 hits), and web searches for the cipher groups and decoded phrases. Not checked: manuscript Chamberlain papers.

Added 1 January 2027, two printed volumes that could have had it:

- **Holden's report of 1879** (House Misc. Doc. No. 31, 45th Congress, 3rd session, part 4; Google Books `eq6KsqQxR20C`). It deciphers the five Chamberlain telegrams of 1 and 5 December (nos. 264-268), but this one is not among the telegrams in its Addendum D. A search of the volume for `stand firm` gives one hit, in testimony on another matter.
- **House Executive Document No. 30, 44th Congress, 2nd session** (*Use of the Army in Certain of the Southern States*, 1877; Google Books `pZwFAAAAQAAJ`). Its section on Ruger's return to Columbia (pp. 31-33) prints General Sherman's cipher telegram to Ruger of 24 November, "The Secretary of War wants you to return to Columbia as soon as possible", and Ruger's reply of 25 November, but not Cameron's telegram. A search of the volume finds it nowhere else. Sherman's order agrees with "Ruger ordered to Columbia yesterday".

Both searches rest on machine-read text, except for the pages named, which were viewed.

## Provenance and licence

Contributed by Andrew Beling, with AI agents, 29 December 2026, CC BY 4.0. No person has collated the transcription against the archival scan yet.

## 31 Dec 2026: Four 1 December 1876 Chamberlain telegrams from the Garfield Papers (Andrew Beling, with AI agents)

Folder [`addition_2026-12-31/`](addition_2026-12-31/README.md). Method: **read with known key** (`targets/cameron1876sc/key.tsv`), extending the table from 21 to 24 of 26 pairs (`i -> v`, `w -> q`, `m -> j` newly attested; only `Col B {j, q} <-> Col A {x, z}` remain unattested), showing from p. 76 that the key card was a two-column lookup sheet enciphered in reverse (`Col B -> Col A`) at 11:15 A.M., and noting that the opening seven plain-to-cipher assignments (`a..g -> p, t, e, r, s, o, n`) derive from Senator J. J. Patterson's surname (`PATTERSON`, dropping `a` and the repeated `t`).

- **Four Western Union sending blanks (Library of Congress, James A. Garfield Papers, Subseries 17K, `mss219560409`, pp. 73, 75, 76, 77; p. 74 is a duplicate microfilm exposure of p. 73):** **53 of 56 cipher words (94.6%)** and **276 of 279 cipher letters (98.9%)** decoded mechanically with zero smoothing (`52/56 = 92.9%` from the blind second reader's first-choice shapes alone; `addition_2026-12-31/decode.py --check`, `derive_key.py --check` 24/24 blind, `control.py` joint `-1.9200`, `z = 14.50`, `0/1000`):
  - `chamberlain-1876-12-01-cameron` (p. 73, forward, to Sec. of War J. D. Cameron): **24/25 (96.0%, 1 hole)** (`ocvu -> fotr -> [four]` clerk slip in ink). Prior reading: Holden 1879 (see 1 Jan 2027 below); quoted without its last three words in the *Bellefonte Centre Democrat*, 27 Feb 1879, p. 4.
  - `chamberlain-1876-12-01-patterson-1` (p. 75, forward, to Sen. J. J. Patterson): **11/11 (100.0%, 0 holes)**; newly attests `w -> q` (`wzleg = quick`). Prior reading: Holden 1879 (see 1 Jan 2027 below).
  - `chamberlain-1876-12-01-patterson-2` (p. 76, **inverse** `11.15 A.M.`, to Sen. J. J. Patterson): **13/15 (86.7%, 2 holes, `read` by short-text floor)** (`yrddn -> hurrd -> [Hurry]` and `qclk -> weag -> [weak]` clerk slips in ink; overlap-obscured `lgsvfre` pos 6 `{r, v}` settled as `r` under the inverse key); newly attests `m -> j` (`efjc = some`, `bvjvn = timid`), confirms `i -> v` (7x across 6 words) and `w -> q` (`qclk`), and corroborates all three singletons (`n -> g` 4x, `f -> p` 1x, `g -> k` 3x). Prior reading: Holden 1879 (see 1 Jan 2027 below).
  - `chamberlain-1876-12-01-patterson-3` (p. 77, forward, to Sen. J. J. Patterson): **5/5 (100.0%, 0 holes)**. Prior reading: Holden 1879 (see 1 Jan 2027 below).
- **Remaining gaps (31 Dec 2026):** Three single-letter clerk scribal slips in the ink (`ocvu` on p. 73; `yrddn` and `qclk` on p. 76; blocker: `needs-physical-access`, received War Department / Patterson copies needed); two unattested alphabet pairs (`Col B {j, q} <-> Col A {x, z}`, blocker: `too-short`); no person has checked the LOC scans yet (`needs-human-review`).

## 1 Jan 2027: a fifth Chamberlain telegram, 5 December 1876, and a correction on prior art (Andrew Beling, with AI agents)

Folder [`addition_2027-01-01/`](addition_2027-01-01/README.md). Method: **read with known key** (`addition_2026-12-31/key.tsv`, forward).

- `chamberlain-1876-12-05-patterson` (Library of Congress, Garfield Papers, `mss219560409`, p. 93): **19/19 words, 76/76 letters (100.0%, 0 holes)**, the same from the blind reader's first choices alone. *Ruger is playing the fool. See despatch to Don. Have orders sent tonight. We are doing all we can.* The key of 25 November alone gives 18 of 19; `i -> v` from the 1 December telegrams gives `have`. The operator's `76 Paid` equals the letter count, as on the four telegrams of 1 December.
- **Correction:** our earlier statement that no prior reading of pp. 75, 76 and 77 was found was wrong. All five Chamberlain telegrams were deciphered in February 1879 by Prof. Edward S. Holden for the Potter Committee and printed with their keys (House Misc. Doc. No. 31, 45th Congress, 3rd session, part 4, pp. 330, 367-368, nos. 264-268). Our readings are independent but not the first. New against Holden: p. 76 uses the same table backwards, its last two sentences are corrected, and plain `j` is added. A word-by-word comparison is in the folder's README. Cameron's telegram of 25 November is not among the telegrams in Holden's Addendum D; see Prior art above.
- **Count for the whole target (6 telegrams):** 91 of 95 cipher words (95.8%) and 447 of 450 ink letters (99.3%); from first-choice shapes alone 88 of 95 words (92.6%) and 444 of 450 letters (98.7%).
