# Paleographic, Structural, and Cryptographic Notes (`lewenhaupt1707`)

Status: read in part, open avenues (450/467 cipher words read, 96.36 %, after the gloss pass of 17 December 2026).

## 1. Archival Context and Transparency on `00187R`–`00190`

In Riksarkivet *Livonica II* (`SE/RA/2402/2402.1/C/III/122`, digital volume `R0000913`), Adam Ludwig Lewenhaupt's nine-page unglossed cipher original of **7 April 1707** (`00181R`–`00186R`, signed *"Riga d. 7 Aprilis Ao 1707 — Adam Lewenhaupt"* on `00186R`) is followed immediately by a contemporary interlinear-glossed chancery duplicate (`00187R`–`00190`).

During initial triage of `00181`–`00187`, image `00187R` (which glosses only `00182L` and the opening lines of `00182R`) was inspected before freezing `key_v1.tsv`; images `00184`, `00185`, `00186L`, `00188`, `00189`, and `00190` were kept strictly **unopened** until after `verification/KEY_FREEZE_v1.sha256` was DigiCert RFC 3161 stamped (`2026-12-15T15:41:51Z`) and pushed (`54a2fcf66b6`). Accordingly, `profile.json` records `prior_solution.exists: "in archive"` while `verification/RESULT_v1.json` proves the extended 319-code key blindly on the unopened unglossed spread `00185L`–`00185R` (`lex = 0.6369`, `z = +11.43`, `0/200` controls, `VALIDATED`).

## 2. Six Structural Corrections to `targets/lewenhaupt1706/key.tsv`

Comparison with Lewenhaupt's German prose on `00182`–`00183` resolves six errors (including three of the twelve codes left doubtful in `lewenhaupt1706`):

| Code | `lewenhaupt1706` value | Corrected value | Alphabetical / Grid Proof & Witness Context |
|---:|---|---|---|
| `10` | `ch` (doubtful) | **`ck`** | Series 1 `8=c, 9=ch, 10=ck` (parallel to Series 2 `44=ch, 45=ck`); `00183L` L19 *starck* (`starch`) |
| `52` | `tu` (doubtful) | **`h`** | Series 2 `48=f, 51=g, 52=h, 53=i`; `00182R` L19 *gefahr*, `00183L` L07 *nähren* |
| `82` | `""` (null) | **`bi`** | Syllable row `80=ba, 81=be, 82=bi, 83=bo, 84=bu`; `00183R` L06 *so bin ich genötiget* |
| `162` | `den` | **`mu`** | Syllable row `158=ma, 159=me, 160=mi, 161=mo, 162=mu`; `00182R` L08 *müßen*, L14 *unmüglich*, L17 *müßen*, `00183L` L01 *communication* |
| `227` | `kommit` (doubtful) | **`wu`** | Syllable row `223=wa, 224=we, 225=wij, 226=wo, 227=wu`; `00182R` L08–09 *nach Wunsche* |
| `371` | `li` | **`lich`** | Suffix block (`371=lich`, Series 2 `407=lich`); `00182L` L04 *täglich*, L13 *glücklich*, `00182R` L06 *vornehmlich*, `00183R` L15 *feindlichen* |

*(Additionally, `228` glossed `en` in Swedish functions as German `ein` in `00182L` L11 `ein zalreichen` and L16 `ein gross anzahl`.)*

## 3. Thirty-Three New Codes Added in `key.tsv` (From `00182`–`00183` & `00187R`)

- **Letters/digraphs:** `14=ff` (*difficultäten*), `30=pp` (*stoppeln*), `31=q` (*attaquiren*), `44=ch` (7×: *schwerer, dadurch, gemachet, nach, zugleich, zuschwächen, erachten*), `66=q` (*attaquiret*), `113=z` (11×: *zu, zusammen, abzubeugen, ziehen, zuträglichsten*).
- **Syllables:** `85=ca` (*communication*), `106=he` (8×: *eher, zuheben, sicherheit, herunter, herein, zuziehen*), `136=gi` (*colligiren*), `140=he` (*herunterziehen*), `156=lo` (*Polozko, Mohilowa*), `212=ru` (*totalen ruin*), `226=wo` (*wo nicht eher*).
- **Suffixes:** `317=det` (*empfindet, meldet*), `323=er` (6×: *sicherheit, pferde, verleget, ersetzen, erachten*), `350=der` (*empfindet der Feind, in der Heyde, wieder*), `364=gen` (*zubringen*), `377=ren` (*nähren*), `389=tion` (*communication*), `407=lich` (*tagtäglich*), `412=ret` (*attaquiret*), `422=ter` (*herunterziehen*).
- **Nomenclator words (`440–667`):** `440=allen`, `441=an`, `472=feld`, `492=conservation`, `517=ewrkoniglmaytt`, `553=general`, `574=ich`, `579=infanterie`, `596=macht`, `610=menschen`, `667=grosten`.

When tested on `targets/lewenhaupt1706/transcription/L119_30apr1707_397_399_400.txt` (Charles XII to Lewenhaupt, 30 April 1707), these corrections and new codes immediately resolve 6 additional occurrences (`10, 30, 106, 212, 441`), lifting mechanical coverage from `94.8%` to `96.0%`.

## 4. Fourteen Additional Codes Revealed Post-Measurement on Holdout `00185L`–`00185R` (Not Added to Frozen `key.tsv`)

Strictly kept out of `key.tsv` so `key.tsv == verification/key_v1.tsv`:
- Syllables: `86=ce` (*Subsistence, publice*), `104=gu` (*Bezeugung*), `128=du` (*Bekleidungen*), `170=pi` (*Sapieha, Sapiehischem*), `172=pu` (*publice*), `197=mo` (*dismondirten, Armouth*), `250=so` (*solte, also*).
- Nomenclator words: `442=auch`, `469=brief` (or *ordre/diplom*), `498=credit`, `561=herr` (*Feldherrn*), `609=mir`, `632=printz`, `682=werde` (or *wird*).

## 5. Contemporary Gloss of the Duplicate (`00188`–`00191`), 17 December 2026

Added by Brice Dudout's agents. The frozen key was **not modified** in either pass: `key.tsv` = `verification/key_v1.tsv`, SHA-256 `2e8501a9e0fff0acb6497ff5c5a5f504a287cad2d158a37efd7769ec25687aaf`. All files are in `verification/gloss_v1/` and `verification/gloss_v2/`. The protocols are in French, as they were hashed; their content is summarised here.

### 5.1 v1 (failed)
- Protocol hashed 2026-12-17T22:13:09Z (local SHA-256 only), before opening `00184` and `00186`–`00190`. Amendment 1 was hashed at 22:22:30Z, after a glance at `00188R` and before any view of `00189`/`00190`. Its unit was **one gloss line against one cipher line**.
- Three blind AI readers (Opus, without the key or the readings) transcribed `00188`–`00190`: codes and gloss.
- Held-out portion: the duplicate's copy of `00184`, which nobody had read. One measurement: character agreement **A = 0.2386**; 200 permuted keys, best 0.1547; criterion A ≥ 0.85 and ≥ best control + 0.30: **FAIL**.
- Cause: the clerk glosses roughly every other cipher line, and each gloss covers two cipher lines. Line-by-line pairing therefore set most glosses against half of their text.
- **After-the-fact calculation, not decisive** (the portion was already spent): the same portion concatenated end to end gave A = 0.696 against a best control of 0.276. It validates nothing. It was used only to set the v2 threshold.

### 5.2 v2 (passed)
- Protocol (`gloss_v2/PROTOCOLE-V2.md`), script (`mesure_v2.py`) and key were hashed in `PROTOCOLE-V2.sha256` at 2026-12-17T22:33:32Z and **DigiCert RFC 3161 timestamped at 22:33:37Z** (`.tsq`/`.tsr`). This was before image `R0000913_00191` was downloaded or opened by anyone in the project (downloaded 22:34:03Z; licence PDM 1.0 in `info.json`).
- Dated changes from v1, fixed before the measurement:
  1. **Comparison on concatenated text.** The decryption of all cipher lines of the page, in order, is compared with all of its gloss, in order. The comparison is a global character alignment (Levenshtein, unit costs, no free parameter), with A = 1 − lev / max(len), the v1 normalisation, and `ILLEG` gloss passages removed (they count as misses). This corrects the defect found in v1; it is not a fit to the result.
  2. **Criterion.** 0/200 controls ≥ A_obs, AND A_obs ≥ best control + 0.30, AND A_obs ≥ 0.60. The protocol says, in its own words: the absolute threshold was withdrawn after the v1 failure, because a paraphrasing gloss cannot reach it; the margin over controls is unchanged. The replacement floor of 0.60 is about 0.10 below the v1 after-the-fact figure.
  3. **Same frozen key**, with no change.
  4. **Controls.** 200 random keys of the same structure: the 319 values permuted among the 319 codes, seed 20261217, as in v1.
  5. **Measured portion.** The whole of image `00191`, with no selection after opening. The catchword and clear text in the cipher lines are excluded. The page counts as unmeasurable if it has fewer than 200 letters.
- Three blind Opus readers read the whole of `00191` (19 cipher lines, 247 groups; they disagree on only 3 groups). Their outputs were hashed before the measurement. A_obs is the median over the three readers, and each control is likewise the median over the readers.
- **Result (single measurement): A = 0.8140 / 0.7762 / 0.7957, median 0.7957; best control 0.2823, mean 0.2560, 0/200 ≥ A_obs. PASS.** `00191` is the last page of the letter: date (Riga, 7 April 1707) and signature in clear.

### 5.3 Words promoted (sure words only)
The protocol promotes a holed word only if a blind gloss reading gives **exactly** the value fixed in advance (section 4), the duplicate's codes match the original outside the hole, and the place is matched by the neighbouring words. Eight words were promoted:
- `00185`: credit (498), brief (469), publice (172+86), mir (609) twice, solte and also (250). The last two are on `00191`, read identically by all three readers.
- `00183`: Pferde, a blotted group that is `91` = de in the duplicate.
- **Fraction read: 442/467 → 450/467 = 96.36 %.** If both neighbouring words must be identical and legible (the strictest reading of the rule), the count is 445–446/467, still ≥ 95 %. The key file is unchanged.

Not promoted:
- Feltherrn (561 = herr, confirmed, but spelt differently).
- Sapieha (gloss `Sapieha` vs `Sa`+`pi`+`ha`).
- Subsistence (86 = ce, but the neighbouring gloss words are illegible).
- The first `[609]` (read `699` in the duplicate).
- `[607]`, `290`, `[?]` → 517 (no value fixed in advance).

### 5.4 Section 4 values contradicted by the gloss (reported, not corrected here)
The blind gloss readings of the duplicate contradict three probable values of section 4. They are left as they are in `key.tsv` and in the brackets of `reading_00185.md` and `translation_00185.md`, for the original contributor, Viktor Kvant (`kvant`, PR #2481), to review; these values are his section 4 notes and appear on the page's translation (maintainer note, review of PR #2632, 18 December 2026):
- `682`: gloss `vorschlagen wil` (and `reussiren wie(?)`), i.e. ≈ **will**, not *werde/wird*.
- `442`: gloss `so muß ich allezeit`, i.e. **allezeit**, not *auch*.
- `632`: **withdrawn on 24 December 2026.** We had reported the gloss as `Fürst Wisnowiski`, against *printz*. That was our misreading: the gloss has `Printz Wiesnowiski` (`00190R`, line 7) and `der Printz` (line 13, which `gloss_v1/00190.txt` gives as `der Feind`). Viktor Kvant's *printz* is right. KubaFracek found the error (PR #3554); three new blind readings agree with him (`verification/gloss_632/`). The frozen file `gloss_v1/00190.txt` is left as it was. The measurements of sections 5.1 and 5.2 and the count 450/467 do not use this word.

### 5.5 Deviations
- v1: its unit was ill-designed (see above); amendment 1 came after a glance at `00188`; the freeze was local only; v1's crops were bad, and the readers made their own.
- v2: the freeze was not pushed to a remote branch, but an RFC 3161 timestamp was taken instead before the image was downloaded. `00191` is a single page, not a spread; it was taken whole, as planned. The readers are AI models (same model, same tiles), not human palaeographers.

## Transcription doubts

- `?` (`00182L` L05 group 4) - read: `?` (`150` or `200`, `ko` in *Polozko*); checked: image, decode; heavy ink oval obscures the final digit.
- `32` (`00182R` L05 group 11) - read: `32` (`r` in *sondern*); checked: image, decode; smudged first digit, matches stroke shape and recurring `216 24/59 91 32 59` pattern.
- `82` (`00182R` L19 group 3) - read: `82` overwritten over `32` (`r` in *Gefahr*); checked: image, decode; scribe wrote `8` over `3`.
- `?` (`00183L` L05 group 3) - read: `?` (`91=de` in *Pferde*); checked: image, decode; ink blot covers second digit after `9`.
- `412` (`00183R` L04 group 3) - read: `412` (likely scribal/visual slip for `472=feld` in *die Feld-Regimenter*); checked: image, decode; `1` vs `7` stroke ambiguity.
- `101`/`107`, `27`/`24`, `226`/`216`, `?`/`323`, `517`/`577` (`00185L–R` positions 164, 197, 223, 288, 366, 508) - read: masked as `?` in `transcription_00185.txt` and `verification/holdout_00185.txt`; checked: image, decode, transcription; the 6 positions out of 509 where independent blind Readers A and B differed (`503/509 = 98.82%` consensus) were conservatively replaced with `?` prior to freezing `MANIFEST_v1.sha256`.

## Remaining gaps

- 00185: 15 holes in 147 words after the gloss pass of 17 December 2026 (section 5); `682` and `442` have probable values that the gloss contradicts, and `632` = *printz* agrees with it (section 5.4, corrected 24 December 2026) - blocker: workable; review of these values by the original contributor.
- 00183: unattested code 290 (gloss on `00188`: `zwantzig tausend Mann`, so probably *tausend*; no value was fixed in advance, so it is not counted). The blotted group is resolved (section 5.3) - blocker: workable.
- Human check of the digits against the scan - blocker: workable; both blind transcribers were AI sessions (98.82% agreement on 00185, 6 positions masked `?`).

## Escalation

- [x] siblings: lewenhaupt1706 key applied and corrected; 00187R viewed before the freeze; the duplicate's 00188-00191 read blind on 17 December 2026 for the gloss test (section 5).
- [x] clear-pages: the glossed duplicate 00187R-00190 is in the same volume; 00187R was viewed before the freeze (it glosses 00182L and the opening lines of 00182R), 00188-00191 were read blind after the v2 protocol was fixed (section 5). No clear copy of 00182-00185 is in the repository.
- [x] known-keys: the lewenhaupt1706 key tried and extended (33 new codes, 6 fixes).
- [n/a] print: no printed edition identified.
- [x] key-rebuild: key extended on 00182-00183, frozen, applied blind to 00185.
- [x] retry: the 14 post-measurement codes retried on 00185 and kept out of the frozen key.

## Open avenues

- Done on 17 December 2026 (section 5): the gloss of `00188`–`00191` was read blind, and `00191` was used as a pre-registered held-out page (PASS). Still open: the original leaves `00184` and `00186` (downloaded, not yet transcribed); a review of `682` and `442` against the gloss (section 5.4); and `290` (probably *tausend*).
- Have a person compare the transcribed digits of 00182, 00183 and 00185, and the blind gloss readings of 00188-00191, with the images.
