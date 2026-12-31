# delagardie1632: Jakob De la Gardie to Gustav II Adolf, Stockholm, 26 March 1632 (catalogue #2567)

Status: read (from the contemporary decipherment of its duplicate, the 14 March 1632 copy; short-text floor: 30 of 32 cipher words sure, `read_share = 0.9375`, 2 holes in < 40 cipher words; 100% of all four pages of the despatch inspected and accounted for).

## Document & Provenance

- **Archive & shelfmark:** Riksarkivet (Stockholm), *Skrivelser till konungen*, `SE/RA/1133/1133.07/8` (Jakob De la Gardie, band 1627–1632), image series `R0000783`, images `197R–199L` (printed folios `195r–196v`).
- **Date & correspondents:** Field Marshal Jakob De la Gardie (Stockholm) to King Gustav II Adolf, 26 March 1632 (*Af Stocholm den 26 Martij Ao 1632*).
- **Image URLs & conditions of use:** Publicly served via Riksarkivet IIIF under Public Domain Mark (`CC0` / Public Domain):
  - `https://lbiiif.riksarkivet.se/arkis!R0000783_00197/full/max/0/default.jpg` (right page = fol. 195r, opening + Run 1)
  - `https://lbiiif.riksarkivet.se/arkis!R0000783_00198/full/max/0/default.jpg` (left page = fol. 195v clear; right page = fol. 196r, Runs 2–5)
  - `https://lbiiif.riksarkivet.se/arkis!R0000783_00199/full/max/0/default.jpg` (left page = fol. 196v, clear closing and signature)
  - Glossed sibling despatch of 14 March 1632 in the same volume: `R0000783_00195` (right page), `R0000783_00196` (right page), `R0000783_00197` (left page). No images are committed to git.
- **100% page-by-page coverage:**
  - `197R` (fol. 195r): opening in clear Swedish, plus **Runs R1a–R1c** (lines 10–11, unglossed; previously unnoted in catalogue #2567).
  - `198L` (fol. 195v): entirely clear Swedish (court-martial of Major Johan Hindersson and judicial business of the *Krigzrätten*, the court-martial); zero cipher.
  - `198R` (fol. 196r): clear Swedish with **Runs R2–R5** (all unglossed).
  - `199L` (fol. 196v): entirely clear Swedish closing formula, date (`26 Martij Ao 1632`), and signature (`Jacobus de la Gardie`); zero cipher (correcting the catalogue note that Run 5 continued onto `199L`).

## Cipher System & Key Recovery

- **System:** Homophonic two-digit letter substitution (`16–83`), a null block (`84–99`), single-digit and two-letter function/shorthand signs (`0`, `dg`, `ll`, `Ll`, `rr`, `tt`), and a 3-to-4-digit nomenclator (`164–3959`), separated by dots.
- **Shared letter alphabet:** All 20 two-digit letter codes and 8 null codes attested in this letter match the 1632–1633 Swedish chancery cipher already documented in `targets/oxenstierna1633/key.tsv` and `targets/grubbe1632/dudout/key.tsv`.
- **Glossed sibling discovery & German-alphabetical nomenclator:** Immediately preceding this letter in the same volume (`R0000783` images `195R–197L`) is De la Gardie's earlier despatch of **14 March 1632**, which contains the identical paragraphs with contemporary interlinear glosses above Runs R1, R2, R3, and R5, and writes the Run R4 word in clear Swedish (*Dünkirkarna*). Aligning the glosses proves that the 4-digit nomenclator is strictly alphabetical in **German** (even taking German inflectional endings `26` = `-e` and `26.80` = `-en`):
  - `164` *acht* (`åtta`), `229` *an*, `1103` *ein* (`ett`), `1420` *Freundschaft* (`wänskap`), `2106` *König in Dänemark* (`Konungen i Danmark`), `2473` *Nachbar* (`Nabo` + `-en` = `Naboor`), `2837` *Protection*, `3185` *sich* (`sigh`), `3328` *tausend* (`tusend`), `3388` *tractiren* (`tractera`, scribal lookup slip for `1103` *ein*), `3506` *verlassen* (`at förlåta`), `3927` *zu Fuß* (`till foot`), `3930½` *zu Pferd / zu Roß* (`till häst`), `3959` *zwanzig* (`tiugu`).
- **Cipher markup & measured counts:** `reading_1632-03-26.md` marks cipher words in `*italics*` (`cipher_markup: "*"`). `decode.py` reproduces `decryption_1632-03-26.txt` byte-for-byte from `key.tsv` and `transcription_1632-03-26.txt`: **7 runs, 62 cipher tokens, 49 distinct tokens, 0 unused key rows**. Over cipher words only: **32 cipher words, 30 sure, 2 holes (`read_share = 0.9375`, `floor_used: true`)**.

## Historical Content

Writing from Stockholm in March 1632 (during Gustav II Adolf's German campaign), Field Marshal Jakob De la Gardie reports the exact home-defence muster returns (`1,028` cavalry and `1,626` infantry under colonels, captains, and cavalry captains). He then warns the King of tidings from Germany that Christian IV of Denmark has taken the city of Stade under his protection and that Sweden cannot rely much on Danish friendship. Consequently, the Count Palatine (John Casimir) and the Council of the Realm have provisioned Älvsborg and Gothenburg with troops and ammunition against any threat (specifically against *Dünkirkarna* — the Dunkirk privateers — in the 14 March sibling), while keeping the remaining home forces at readiness in the hope that Sweden's neighbours will undertake no mischief.

## Transcription doubts

- 16 (198R l. 8, first token of line, in `17.82.72.47.92:26.16.2837`) - read: 16 (`s`, completing `Stades`); checked: image, decode; the catalogue sweep note read `26`, but both `198R` l. 8 and glossed sibling `196R` l. 14 show `16`, matching the contemporary gloss `Stades`.
- Ll (198R l. 9, in `3185.Ll.26.1420`) - read: `Ll` (`hans` / German `sein`, distinct from lowercase `ll` = `intet` at the start of Run 3); checked: image, decode; both `198R` and glossed `196R` draw a taller, flourished double-loop capital form before `26.1420` (`hans wänskap`).
- 2473 (198R ll. 16-17, in `tt.26.24. / 73.26:80.86.`) - read: `2473` (`Nabo` / German `Nachbar`); checked: image, decode; on `198R` the clerk wrapped the 4-digit code across the right margin as `24.` / `73.`, whereas sibling `197L` l. 1 writes `tt.26.2473.26.80.86.` unbroken on one line with the gloss `wåre Naboor`.
- 3388 (197R l. 11, in `3388.3328.D.C.XXVI.3927`) - read: `3388` (`tractera`, counted as a hole); checked: image, decode; the digits `3388` are clear on both `197R` and `195R`, and the contemporary decipherer on `195R` literally wrote `tractera` above `3388` before glossing the figure as `1626`, proving a scribal code-lookup slip for `1103` (`ett`).
- 43.93.33.2090 (198R l. 11) - read: `43.93.33.2090` (`ky [2090]`, counted as a hole); checked: image, decode; the digits are clear on `198R`, but `2090` is unglossed (`196R` writes clear `Dünkirkarna` in the identical sentence).

## Check by Jacob Houtrouw (issue #3821, 25 Dec 2026)

- Blind copy: 62 of 62 numbers the same.
- **3930½ is one code number.** The ½ stands inside the group in both letters, the gloss of the 14 March copy has "till häst" and no half, and `oxenstierna1633` has code numbers of the same kind (119 1/2 *Men*, 2170 1/2 *Landgrefwen*, 2278 1/2 *Lubeck*). So the strength is 1,028 horse, not 1,028 1/2.
- Five places in the clear text of scan 198 corrected on 31 December 2026, after the image was opened in review
  (`https://lbiiif.riksarkivet.se/arkis!R0000783_00198/full/max/0/default.jpg`; it needs the header `Referer: https://sok.riksarkivet.se/`):
  *försöria* (was *försee*), *bewära* (was *beställa*), *Will doch förhoppas* (was *och till des förhoppes*), *orådh* (was
  *ondt*), and on the left page *Krigzrätten* (was *Rijgrätten*). *doch*, *försöria*, *bewära* and *orådh* are clear. *Will* begins with a
  long flourish and could be taken for *till*; the sense decides. None of these words is in cipher; the count stays 30 of 32.

## Remaining gaps

- `43.93.33.2090` (Run 4, `198R` l. 11): blocker `open-codes`. Code `2090` is unglossed in `R0000783`; the parallel 14 March letter (`196R`) writes *Dünkirkarna* in clear Swedish, and `2090` sits in the `K` range just before `2106` (*König in Dänemark*, e.g. German *Kirchen* in *Dü-kirchen* or a `K`-word), so it stays a hole (`[2090]`) until attested in a key sheet or gloss. Superseded in review (see Escalation, key-rebuild): the German alphabetical order puts 2090 between 1420 (Freundschaft) and 2106 (König), so it is not *Dünkirchen*. Spelling: the contributor writes *Dünkirkarna*; the 14 March copy reads *Dynkirkarne* on the image (196R).
- `3388` (Run 1b, `197R` l. 11): blocker `open-codes`. Literally decodes to *tractera* (German *tractiren*, as glossed on `195R`), a scribal code-lookup error for `1103` (*ett*) before `3328.D.C.XXVI` (`1626`); counted as a hole.

## Escalation

- [x] siblings: the despatch of 14 March 1632 in the same volume (R0000783 images 195R-197L) opened; it carries the same text with the cipher glossed (see Review).
- [x] clear-pages: 198L and 199L checked: clear Swedish, no cipher and no decipherment.
- [x] known-keys: the 1632-1633 Swedish chancery letter alphabet (oxenstierna1633, grubbe1632) fits all 20 letter codes and 8 nulls.
- [n/a] print: the catalogue's vetting searched HSH Kronologiskt register (no De la Gardie letter of March 1632); AOSB and Styffe not opened; the text is known from the glossed copy, so print would add nothing to the reading.
- [x] key-rebuild: the German alphabetical order of the nomenclator brackets 2090 between 1420 (Freundschaft) and 2106 (König): a word from F to Kö, so not *Dünkirchen* as a whole; no value is supplied. Jacob Houtrouw (issue #3821) proposes *Kirche(n)*: in oxenstierna1633 the list has 2086 *Kindt* and 2103 the Queen, and *Kirche* falls between them, so 43.93.33.2090 may be *Dy-kirche(n)* with 43 (k) written for d. An inference; the hole stays.
- [n/a] retry: both holes are fixed by the text itself (3388 the clerk's lookup slip, glossed as written; 2090 unglossed, the copy writing the word in clear), so nothing is left to retry.

## Review (maintainer round 23, 8 Dec 2026)

- From PR #1489 by minimumnz (contributor model: Gemini). The Riksarkivet IIIF scans were fetched and looked at in
  review (images 195-199). **The letter of 26 March repeats the despatch of 14 March word for word**: fol. 196r
  (image 198R) has the same clear sentences and the same cipher groups as fol. 194r (image 196R), from
  `0.2106.3185.229 ...` to `99.89.92` and `för 43.93.33.2090. må wara försekrat` (where the 14 March copy writes
  *för Dynkirkarne* in clear), and fol. 195r (197R) repeats the troop figures of fol. 193r (195R),
  `3388.3328.D.C.XXVI.3927` and `1103.3328.164.rr.3959.3930 1/2`, in the other order. The 14 March copy carries a
  contemporary interlinear decipherment of every cipher run (seen: *tractera 1626 till foot*, *ett tusend otta och
  tiugu till häst* on 195R; *att Konungen i Danmark sigh antager*, *Stades protection*, *intet mycket hafwer sigh hans
  wänskap till at förlåta* on 196R).
- So the text of this letter was deciphered in 1632, on its duplicate. The outcome method is changed from "key
  recovered based on adjacent plaintext" to **read from existing decipherment**: every value used comes from the
  gloss on the copy or from the chancery alphabet already in the repository; `first_break` is false and
  `prior_solution` records the glossed copy. What the work adds: the transcription of the 26 March copy, the finding
  that it is a duplicate, Run 1 on 197R (not in the catalogue note), the German alphabetical order of the
  nomenclator (14 values from *acht* 164 to *zwanzig* 3959, monotone in German and not in Swedish: *åtta* is 164).
- Holes recounted: 2 in 32 cipher words, within the short-text floor (2 holes allowed under 40 words): read. The
  reading wrote *wåre Naboor* from the gloss where the key gives *Nabo e n*; changed to *Naboen*, with the
  convention stated in the reading's header.
- Image check: the doubts `16` (198R l. 8), `Ll` (198R l. 9) and the line break in `24.` / `73.` were looked at on
  the reduced scan of 198R and agree with the transcription; `3388` on 195R and 197R is clear.

## Credit (round 37, 10 Dec 2026)

- **Andrew Beling** (issue #1420, opened 7 Dec 2026, 06:54 UTC, with AI agents) first reported the glossed parallel:
  the two runs of 20 and 23 groups on image 198 stand unchanged, with a contemporary interlinear gloss, in the
  despatch of 14 March on image 196; the Dunkirkers are written there in clear; *Naboer* is glossed on image 197; and
  the two recruiting sequences of 195R recur in reversed order on 197R. The November catalogue note had named the
  glossed neighbouring letter but said the glossed rows were "not this row". The parallel passages were checked on
  the IIIF images in round 20 and round 37 (`research/vetting_2026-12-07_ajbeling_issues_1418_1420/`).
- **minimumnz** (PR #1489, 8 Dec 2026, with Gemini) did the work that followed: the transcription of all four pages,
  the decode from the chancery alphabet and the glosses, the German alphabetical order of the nomenclator, the reading
  and the translation. Whether the PR used issue #1420 is not recorded.
- Round 37 also aligned the gloss on 196R with both rows group by group (`alignment_image196.tsv` in the research
  folder): every one of the 20 and 23 groups has a value from `key.tsv`, correcting the round-20 remark that no
  individual number had one.

## Transcription doubts (review)

- 2090 (198R l. 11) - read: 2090; checked: image, decode, transcription (the 14 March copy, 196R, writes the sentence with *Dynkirkarne* in clear); the digits are clear, the code is not in the gloss.
