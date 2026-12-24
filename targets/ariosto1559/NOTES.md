# Ercole II to Claudio Ariosto, 23 April 1559, and Ariosto from Milan, 15 July 1559

April is read in part. [July](#claudio-ariosto-milan-15-july-1559-catalogue-1566-c-1-only) is decoded, not read.

## April edition (catalogue 2159)

Status: read in part (Brice Dudout, 5 Nov 2026; 357 of 402 cipher words = 88.8% without restorations; key validated by our protocol, M5 0.605 against 0.155 on a held-out set, one measurement).

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents. Catalogue entry 2159, from WAINUT's Estense
leads (PR #242). No DECODE record, nothing at Cryptiana (Tomokiyo), no edition found.

## Document

Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Lettera E, Este (d'), Ercole II d'Este, duca di Ferrara,
cc. 39-41 (IIIF manifest 8d50f9af-95d8-405e-a3a4-f66933e69af1). Ercole II to his secretary Claudio Ariosto, Ferrara,
23 April 1559, with a postscript ("Post.", cc. 40-41). Runs of cipher are set in clear Italian on 39r, 39v, 40r, 40v and
41r: about 1,840 cipher tokens (signs and raised marks), 77 cipher lines.

The Estense images are CC BY-NC-SA. **No image, crop or thumbnail is included here**: the scans were used for research only.

## System and key (`key.tsv`)

- Consonant signs of Greek and Latin shape (alpha = n, omega = c, lambda = s, theta = d, kappa = b, upsilon = t, sigma = r,
  pi = m, tau = h, chi = p, phi = g, the double loop = f...), and a few figures used as signs (8 = l, 1 = l, 3 = a).
- A small raised digit gives the vowel that follows the sign: 2 o, 3 i, 4 e, 5 a, 6 a, 7 e, 8 i, 9 o, 1 u.
- A raised ring doubles the consonant; a dot is a null; "&" = *qu*.
- Code numbers under a bar: {23} fits *Sua Maestà Catolica* (Philip II) at both places and is restored; {22}, {24} and
  {25}{27} occur once each and are not resolved.
- It is not key_1559 (Bentivoglio, `targets/ercole1559`) and not francescoeste1546, bresegno1548 or alfonso1576: each was
  applied once to the training lines before any learning, and none reads the letter.

`key.tsv` gives the frozen, measured value of each token and the value used for the reading. They differ in one place:
the double loop D was *n* in the measured key and is *f* in the reading (see below).

## Validation (`validation.txt`)

Protocol, measuring script and blind transcription were frozen by SHA-256 before any key work. The held-out set H
(40v:08-14, 40vB and 41r: 405 tokens, 22.1%) was excluded in code from learning. The key was learned by annealing on the
other lines, frozen, and measured **once**: M5 (share of decoded letters covered by Italian words of 5+ letters) = **0.605**
on H, against **0.155** for the best of 200 permuted keys (gap 0.451). Our thresholds, fixed in advance: >= 0.60 and
>= 0.30 above the best control. **Validated by our protocol.** There is no contemporary decipherment, so there is no
character score.

After the measurement the reading showed D = *f*, not *n* (15+ places: *satisfare, far, prefata, fosse, favore, figliolo,
Farnesi*...). That change is outside the test; the test held with the wrong value.

## Transcription

Two blind passes by AI agents (the second blind to the first and to the key): 87.7% of tokens identical, 89.3% of signs
and 95.5% of raised marks on aligned places. A blind shape sheet (pre-registered and hashed before it was built; shape
thumbnails only, no values or words shown) was answered by Brice Dudout on the 9 places where the passes differ and the
word depends on it: all 6 d/D places are the double loop D (*f*), all 3 Q/y places are Q. As fixed in advance, those
9 words moved from probable to certain. `transcription.txt` is the first pass with those 9 signs settled; the measured
copy differs only there (listed in its header).

No human palaeographer has checked the transcription. The lines most garbled in both passes are 39r:07-08, 39r:19-21,
40r:12-16 and 40v:02-04, 12-13.

## Reading (`reading.md`, `translation.md`)

Daniel's rule, words written in cipher only, counted by script:

| words | certain | probable | restored | unresolved | certain + probable | with restored |
|---|---|---|---|---|---|---|
| 402 | 262 | 95 | 6 | 39 | 357 = 88.8% | 363 = 90.3% |

Under 95%: **read in part** (`reading_review` grade B: one AI reader, Brice Dudout answered the shape sheet only).
One of the 262, *satisfare* (39r:05), begins with a *t* sign in both passes; it is kept certain as pre-registered and
flagged. A second shape sheet cannot reach 95%: most of the 39 unresolved words read the same in both passes.

**Content.** A countess claims arrears of *censi* (rents) owed by the duke. He refuses those that fell due "at the time of
the rebellion of her consort" ("a causa della sua ribellione non s'ha da haver nulla") and offers to pay the future ones to
her rather than to her husband, who had "false complaints" made against the duke at the court of Philip II. She thinks of
suing her husband for his ill-treatment of her and of their son; a count, her son-in-law, intercedes; a favourite of the
husband, Iacomo, is to have 4,000 ducats; "this peace" (Cateau-Cambrésis, April 1559) lessens the husband's credit. The
duke asks for news of the rivalry between [..] and "don Cesare" and "il marchese", and of their *academie*.

**Not identified**: the countess, her husband and the count. "Don Cesare" may be Cesare Gonzaga, count of Guastalla, and
the unresolved "dastalla" of 41r:01 may be *Guastalla*; "il marchese" may be the marquis of Pescara. These are hypotheses,
not counted and not checked. Four web searches found nothing decisive.

## Tests reported on 5 November 2026

- **Ariosto c. 1** failed both external tests. See the July section below and the original record in [validation.txt](validation.txt).
- **Catalogue 2160** (Ercole II to "secretario domino Claudio", 8 Jan 1547, cc. 16-17): 8 cipher lines transcribed blind
  (455 tokens); another table (Latin-shaped bases, varied accents, bars and crosses as raised marks). The neighbouring
  public keys and our 2159 key were applied once each to its training lines (M5 <= 0.025, all under their controls);
  annealing did not converge. No key was frozen, so no measurement was made on its held-out lines. **Not solved**, and no
  file for it is included.

## Claudio Ariosto, Milan, 15 July 1559 (catalogue 1566, c. 1 only)

**Decoded, not read.** The method is “read with known key”. The [Estense images](https://edl-jarvis.cultura.gov.it/meta/iiif/f3fe3e9c-fffd-4baf-87d9-d5e2d4160635/manifest)
show one cipher passage on Campori A, Ariosto, Claudio, c. 1r. The recipient is unnamed.
The verso has no visible decipherment. The May letter in the same catalogue entry belongs to
[ercole1559](../ercole1559/) and uses a different system.

> … et per quanto **ha detto il S[ignor] Alesandro Gon[z]aga all[l?]'ambassator di Manto[u]a m[i?] dice che** la cap[itulatione] della pace non si intende haver luogo col Re futuro, il che non voglia Iddio.

The proposed wording suggests a conversation with the ambassador of Mantua. The clause about the peace
and the next king is in clear. Who is speaking at *dice* remains uncertain.
See the [tentative Italian](july_reading.md) and [English gloss](july_translation.md).

Brice Dudout (Europe chiffrée) found the July item and recovered the [April key](key.tsv)
([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). His [two July tests](validation.txt)
failed his stated thresholds. WAINUT’s [first look](../ercole1559/transcription_c1_1559-07-15_FIRSTLOOK.txt)
gave M5 0.189 against a best control of 0.294. Dudout’s own copy gave 0.271 against 0.204.
Those results stand. The [new transcription](july_transcription.txt) places raised marks
individually and distinguishes theta from 8. Both published value columns give the same
[mechanical output](july_decryption.txt) for July. No value in the key has been changed.

Craig Vander Galien directed the AI-assisted July transcription and proposed reading.
OpenAI Codex checked the images, compared the readings and prepared the replay and notes.
These reviews were internal. The proposed sentence was known during the final shape check.
There was no blind July test or human palaeographic review. No July word has been checked independently of that sentence.

## Transcription doubts

The positions count signs and raised marks separately. See the native crops of the
[first line](https://edl-jarvis.cultura.gov.it/images/iiif/db/107b5235-ccea-418a-80ab-53b137e56a9d/1930,2150,630,166/full/0/default.jpg),
[middle left](https://edl-jarvis.cultura.gov.it/images/iiif/db/107b5235-ccea-418a-80ab-53b137e56a9d/430,2316,1180,208/full/0/default.jpg),
[middle right](https://edl-jarvis.cultura.gov.it/images/iiif/db/107b5235-ccea-418a-80ab-53b137e56a9d/1570,2305,1000,208/full/0/default.jpg)
and [last line](https://edl-jarvis.cultura.gov.it/images/iiif/db/107b5235-ccea-418a-80ab-53b137e56a9d/435,2525,500,185/full/0/default.jpg).

- Theta and raised marks (1r:1, 3–6) - read: q ^4 u ^0. Checked: image, decode, transcription. The narrow crossed oval differs from the two lobes of 8. A ring above the pointed v doubles t, giving *detto*.
- Final stroke (1r:1, 10) - read: i? and a high slash. Checked: image, decode, transcription. WAINUT gives one final sign. Taking the slash as a separate ^1 gives *su*. The proposed title expands only the s and remains uncertain.
- Crossed ink and peaks (1r:2, before 11 and at 14–16) - read: cancellation before y, then l ^5 a after 8 ^4. Checked: image, decode, transcription. WAINUT also distinguishes lambda and alpha. The first peak has a raised 5 and the second is bare. The name has one s.
- Square (1r:2, 23) - read: B. Checked: image, decode, transcription. The key gives *Goneaga*. A proposed z also turns *seneamostrar* into *senza mostrar* at 40r:22. At 39v:06 z alone does not recover *apparenza*. The square remains e in the decryption.
- Ring and figures (1r:2, 28–31) - read: 8 ^0 1 3. Checked: image, decode, transcription. WAINUT also saw separate baseline figures. The ring doubles l and 1 adds another l. All three survive in the reading, the third marked.
- Pointed and rounded bases (1r:2, 46–49) - read: u ^9 u ^5. Checked: image, decode, transcription. WAINUT writes v then u. The first is pointed and the second is round, without the long stem of Q. The table maps both to t, giving *Mantota*. Reading u for the second is a proposal.
- Last pi (1r:2, 50–53) - read: p ^5 q ^3 (re-inspection of the Estense scan confirmed ^5 = a, giving *ma*). Checked: image, decode, transcription. WAINUT has 3 above pi. The stroke resembles the 5 immediately to its left, unlike the 3 above theta to its right. This gives *ma dice*. Only the alternative 3 gives *mi dice*.

## Reproduction and extent

Run from the repository root.

```
python targets/ariosto1559/replay.py
python docs/_replay.py ariosto1559 --check
python docs/_validate.py ariosto1559 --pairs targets/ariosto1559/july_validation.tsv
python docs/_validate.py ariosto1559
```

The script verifies the source hashes with CRLF normalised to LF. It checks every line of both mechanical decryptions against the table’s
`value_reading` column and writes the pairs without the clear words. Unvalued signs and
unexpanded codes remain gaps. The generic TSV reader in `_reading_verdict.py` guesses the shape column
when it sees this older header. The replay uses the named value column directly
and compares the July reading only. It finds four
changed words. The possible extra l matches the output literally but still counts as a
fifth doubtful word, leaving **7 of 12** unmarked in the draft. The July sample is too short for the
statistical test. The complete same-key target passes, dominated by April. This cannot
validate July separately.

The November edition’s 357 of 402 includes probable words. For the current strict
word count, `word_counts()` uses the April list’s bare words, joins split words and
counts the six occurrences of codes separately as holes of at least one word each.
It withholds *satisfare* as flagged above, and *se* (39r:08), *consorte* (39r:14),
*ch’ella* (40r:11 and 40vB:02) and *i* (40v:04) where the mechanical text differs.
The edition with Brice Dudout’s April key gives **257 of 408** cipher words for April (256 before 24 December 2026, +4 confirmed words `39r:09 suo`, `40r:20 ribellione`, `40v:01 commissione`, `40v:06 pagaremo`, -3 withdrawals `39v:04 [?ela]`, `40r:01 [?et]`, `40v:01 [?scorso]`). The revised edition of 24 December 2026
(`review_april.md`, last section below) gives **345 of 408**, the figure in `profile.json`. The original review predates both changes.

## Remaining gaps

- 39 unresolved cipher words (39r:07-08, 39r:19-21, 40r:12-16, 40v:02-04, 40v:12-13) - blocker: illegible; read the same in both blind passes, a third human reading at full resolution or a clear minute is needed.
- Code numbers {22}, {24}, {25}{27} - blocker: open-codes; one place each, no defensible value ({23} restored by sense).
- Identity of the countess, her husband and the count - blocker: needs-physical-access; Archivio di Stato di Modena not searched.
- July c. 1r, stroke after i - blocker: illegible. The image does not settle the abbreviation (the mark above final pi was confirmed as `^5` on 24 Dec 2026).
- July c. 1r, square, third l and rounded u - blocker: too-short. Each occurs once in this setting. A contemporary table or a clear copy could decide.
- Catalogue 2160 - blocker: too-short; about 180 training signs in another table, no key frozen.

## Escalation

- [x] siblings: Campori E cc. 50-51 (ercole1559), Ariosto c. 1 and Ercole II cc. 16-17 (2160) opened and compared. The revised c. 1 transcription supports the April table. The other two use different tables.
- [x] clear-pages: the clear parts of cc. 39-41 are the letter itself, not a decipherment; no decipherment leaf in the file.
- [x] known-keys: ercole1559, francescoeste1546, bresegno1548, alfonso1576 applied once each before learning; none fits.
- [x] print: four web searches, DECODE and Cryptiana (Tomokiyo), and a fifth search on 5 Nov 2026 (edition of Ercole II's letters to Claudio Ariosto, 1559): no edition, calendar or study of this letter found; the likely printed source would be the Modena Cancelleria series (Carteggio ambasciatori, Venezia), not searched in print.
- [x] key-rebuild: D = f found by reading after the measurement and confirmed by the blind shape sheet; codes studied (`{23}`).
- [x] retry: every word retried with the reading key on both blind passes and regraded after the shape sheet.

For July, both sides of the leaf were checked. The May gloss belongs to another system.
The April square and the two readings of the last pi were tested without refitting the key.
See [the search record](PRIOR_ART.md) for print, other copies and the limits of access.

## Prior work

Catalogue 2159 and 2160 were open when checked through the GitHub API (origin/main e2315f8a, 5 Nov 2026): no target, PR or
issue for cc. 39-41 or cc. 16-17. No edition or study of this letter found. We have not searched the Archivio di Stato di
Modena (Cancelleria, Ambasciatori; Ariosto's 1559 correspondence), where a clear minute could exist. If one prints this
letter, we will credit it.

Site write-up: `docs/ariosto1559.html` (5 Nov 2026). Portraits: sender from an engraved portrait of Ercole II (Rijksmuseum, via Commons); no portrait of Claudio Ariosto the secretary was found (no Wikipedia article, Wikidata item or Commons file or category, searched 5 Nov 2026). No DECODE record exists, so there is no DECODE edit to queue.

## Credits

For July, Dudout supplied the original lead and key, WAINUT the first transcription,
and Craig Vander Galien the revised transcription and proposed reading.

April credits follow.

- `dudout`: transcription, key, validation, reading.
- `lccompany` (WAINUT): pointer (lead 2159 from the Estense sweep, PR #242); their public transcription of c. 1 was used for
  the external test above, which failed.
- `bourdeau`: pointer (catalogue entry 2159, vetting).

Verification credit:

- `kubafracek` (Jakub Frąckiewicz): second transcription of `campori-a-1` (21 Dec 2026) and spot check of `campori-e-39-41` `39v:06` and `40r:22`, AI-assisted with Gemini Helium High (orchestrated by Gemini Neon).

## Independent blind verification (21 Dec 2026)

Jakub Frąckiewicz (`kubafracek`, with Gemini Helium High orchestrated by Gemini Neon; no human palaeographer) transcribed `campori-a-1` (`c. 1r`, IIIF manifest `f3fe3e9c-fffd-4baf-87d9-d5e2d4160635`) from native 1:1 Estense crops before opening `key.tsv` or any target reading/transcription file; this blind order rests on our own record, since the SHA-256 hash was first published together with the result. The frozen file ([`blind_transcription_kubafracek_20261221.txt`](blind_transcription_kubafracek_20261221.txt), SHA-256 `5b0d0d9b0d2277e40ba424975fabf1791d710b0cf4b6087b47249e16197c98d3`, left unchanged) matches `july_transcription.txt` at **52/58 (89.66%)** aligned base positions (**52/60 = 86.67%** raw marks, counting the `o+ε` split of the ligated `e` glyph and the high trailing slash `^/` at `1r:1`). All **6** mismatches are three adjacent left-shifts of raised digits on `1r:2` after `ambassat` (positions 41–44 and 46–47: raised `3`, `6`, `9` placed over `σ`, `θ`, `α` instead of `θ`, `π`, `ν`). Applying `key.tsv` unchanged reproduces `1r:1` (`hadettoils`) and `1r:3` (`che`) exactly, but on `1r:2` yields `alesandrogoneagaalllambassatoridamnottamadice` instead of `alesandrogoneagaalllambassatordimantotamadice` (**9/12** draft words unchanged). On the Estense scan, those three marks stand where `july_transcription.txt` places them, so the 6-position shift is a transcription slip in the frozen blind pass. Checkable with [`compare_blind_kubafracek.py`](compare_blind_kubafracek.py). The blind pass independently flagged the left-margin cancellation, `8 ^0 1 3` (`alll`), pointed `ν` vs rounded `υ` in `Manto[u]a`, `p ^5?` matching `f ^5` rather than `q ^3`, and the high slash after `i`.

A post-freeze native spot check of `campori-e-39-41` `39v:06` and `40r:22` notes **two clear cases** and **one possible case** for `B = z` across both letters: `40r:22` (`senza mostrar`, exact) and `1r:2` (`Gonzaga`, exact) are clear, while `39v:06` is possible because `B = z` yields `apparesza` (with apparent `s ^7` rather than `transcription.txt`'s `t ^7`, and `l` still standing before `B ^6`). Neither `key.tsv` nor any `SHA256SUMS.txt` file was modified; `campori-a-1` remains **decoded, not read** and `campori-e-39-41` remains **read in part**. Full report: [`verification_kubafracek.md`](verification_kubafracek.md).

## Files

`transcription.txt` (blind transcription, reading copy), `decryption.txt` (mechanical decryption, no correction),
`key.tsv` (CC BY 4.0), `validation.txt`, `reading.md`, `translation.md`, `profile.json`.

The files prefixed `july_` cover c. 1. See also `PRIOR_ART.md`, `replay.py`, `replay.json`, `replay.tsv`, `validation.tsv` and `SHA256SUMS.txt`.

## Scan re-inspection and review updates (24 Dec 2026)

- Re-inspection of Estense Digital Library crops without changing `key.tsv` (Brice Dudout's April key remains untouched) confirmed five sign readings: April `39r:09` `l ^1 e` (*suo*), `40r:20` `8 ^0` (*ribellione*), `40v:01` `p ^0` (*commissione*), `40v:06` `f ^5` (*pagaremo*), and July `1r:2` `p ^5` (*ma*, updating `july_reading.md` to 8 of 12 draft words).
- Three April words were withdrawn to holes on re-inspection: `39v:04` `ella` -> `[?ela]` (missing ring over `8` before `13`), `40r:01` `et` -> `[?et]` (unique crossed tall loop `j ^+`), and `40v:01` `scorso` -> `[?scorso]` (open curve `^e?`). April strict count via `replay.py`: **257 of 408** (62.99%, 151 holes).
- Three clear-text and archival corrections on cc. 39r–39v: `39r:06` *detta S.ra* (“the lady”, not “His Holiness”); an omitted plaintext line between `in corte di` (`39v:05`) and `{23}` (`39v:06`); and the archival annotation `Milano` in a separate hand on `39v`.

## Revised glyph separation and parallel edition (24 Dec 2026)

- Brice Dudout's `key.tsv` is unchanged. The sign corrections above edit `transcription.txt`, `decryption.txt`, `reading.md`, `july_transcription.txt`, `july_reading.md` and `july_translation.md`, so their hashes in `SHA256SUMS.txt` were refreshed on 24 December 2026; the earlier versions are in the Git history (`prior_counts()` = 257/408 April, 8/12 July). A parallel revised edition (`review_key.tsv`, `review.tsv`, `review_april.md`, `review_july.md`) records three glyph separations verified on the Estense Digital Library scans (`cc. 39r–41r` and `1r`), all corroborated across the build lines, held-out `H`, and the separate July letter:
  - Round cup `U` = `u`/`v` distinct from sharp pointed `u` = `t` (20 build occurrences, 4 in held-out `H`: *favorito*, *Guastalla*, *ufficio*, *via*, and 1 in July: *Mantoua*, where pointed `u` and round `U` sit side by side).
  - Ligated `13` = `a` replacing split `1` (`l`) + `3` (`a`) (confirmed by the contemporary interlinear gloss *alla qle et al figl* over `39v:08–09`, plus `39r:19` *alli*, held-out `H` `41r:01` *alla*, and July `1r:2` *all'ambassator*).
  - Small square `B` = `z` (4 distinct words across both letters: *apparenza*, *forzata*, *senza*, and July *Gonzaga*).
- Previously scan-confirmed readings (*ribellione*, *commissione*, *pagaremo*, July *ma*) are preserved. Unresolved or ambiguous items stay holes: `39r:08` `[?asoa]`, `39r:13` `[?per]` (scan shows pointed `u`, not `s`), `39r:14` `[?havesse]` (blotted bowl), `40r:05` `[?il]` (rubbed ends after `{24} R`), `40r:08` `[?questa]` (`i = s` has no other sure words), `di.`/`da.`/`do.` (`[?detti]`/`[?detta]`/`[?detto]`), `R` (`[?et]`), and nomenclator numbers `{22}`–`{27}`.
- Verified via `targets/ariosto1559/replay.py`: **345 of 408** sure cipher words in April (`84.56%`, 63 holes) and **11 of 12** in July (`91.67%`, 1 hole `[?S]`).
