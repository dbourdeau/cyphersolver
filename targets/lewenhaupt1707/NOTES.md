# Paleographic, Structural, and Cryptographic Notes (`lewenhaupt1707`)

Status: read (717/742 cipher words read strictly without holes, 96.6 %, across all six spreads under key_v2.tsv and word_ledger.tsv, section 8; frozen key.tsv = verification/key_v1.tsv and all RFC 3161 holdout files remain untouched).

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
- `632`: **withdrawn on 24 December 2026.** We had reported the gloss as `Fürst Wisnowiski`, against *printz*. That was our misreading: the gloss has `Printz Wiesnowiski` (`00190R`, line 7) and `der Printz` (line 13, which `gloss_v1/00190.txt` gives as `der Feind`). Viktor Kvant's *printz* is right. KubaFracek found the error (PR #3554, section 6.4); three new blind readings by AI agents agree (`verification/gloss_632/`). The frozen file `gloss_v1/00190.txt` is left as it was. The measurements of sections 5.1 and 5.2 and the count 450/467 do not use this word.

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

- 25 words across the six spreads (`word_ledger.tsv`: 7 on 00182, 7 on 00183, 5 on 00185, 3 on 00184, 2 on 00186, 1 on 00187L) remain counted as strict holes: 19 confirmed in-ink 1-group scribal slips shared by both witnesses or unique to a single witness (notably `75=u` written for `74=t` six times, `57=m` for `74=t` in *geringert*, `82=bi` over `32=r`, `74=t` for `75=u` in *auf*, dropped `l` in *welches*), 4 uninflected/contracted plural uses of stem `642=regiment`, and 2 original ink blots (`Poloz[ko]` on 00182L and `Pfer[de]` on 00183L, both legible as `151=ko` and `91=de` on the duplicate) - blocker: illegible; verified on full-resolution Riksarkivet scans (`R0000913_00182`–`00190`), zero unattested cipher codes remain in the 2,429-token letter.
- Independent human-eye review of the digits against the Riksarkivet scans has not yet been performed (all image checks were carried out by AI sessions) - blocker: needs-physical-access; recorded transparently here for maintainer verification.

## Escalation

- [x] siblings: lewenhaupt1706 key applied and corrected; 00187R viewed before the freeze; the duplicate's 00188-00191 read blind on 17 December 2026 for the gloss test (section 5).
- [x] clear-pages: the glossed duplicate 00187R-00190 is in the same volume; 00187R was viewed before the freeze (it glosses 00182L and the opening lines of 00182R), 00188-00191 were read blind after the v2 protocol was fixed (section 5). No clear copy of 00182-00185 is in the repository.
- [x] known-keys: the lewenhaupt1706 key tried and extended (33 new codes, 6 fixes).
- [n/a] print: no printed edition identified.
- [x] key-rebuild: key extended on 00182-00183, frozen, applied blind to 00185.
- [x] retry: the 14 post-measurement codes retried on 00185 and kept out of the frozen key; the open values looked at again on the duplicate on 24 December 2026 (sections 6.4 and 6.5).

## Open avenues

- Done on 17 December 2026 (section 5): the gloss of `00188`–`00191` was read blind, and `00191` was used as a pre-registered held-out page (PASS). Done on 24 December 2026 (section 6): the original leaves `00184` and `00186` and the postscript on `00187` left were transcribed and read.
- Still open: whether the 23 proposed values, among them `682` = will, `442` = allezeit, `632` = printz and `290` = tausend, enter the key; and code `57` on 00185.
- Have a person compare the transcribed digits of 00182 to 00186 and the postscript, and the blind gloss readings of 00188-00191, with the images.

## 6. Original leaves 00184 and 00186, the postscript, and the open values (24 December 2026)

Added by KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz. It builds on Viktor Kvant's key, transcriptions and readings (PR #2481) and on Brice Dudout's blind gloss pass (PR #2632). `key.tsv` and all earlier files and figures are unchanged. No person has checked this section against the images.

### 6.1 Transcription
- 00184 (532 groups) and 00186 left (231 groups) were transcribed from full-resolution crops before any transcription, reading, key or section text of this folder was opened; only the section headings of `NOTES.md` had been listed. `verification_kubafracek/blind_transcription.txt`, SHA-256 `1f6a81aab8bf0fba9739895b5653e47b46b3f836e2add186f80352eae0ba32bc`.
- A second pass over 00184 left and 00186 left from other cuts gave 500 of 500 groups equal (`blind_transcription_pass2.txt`, SHA-256 `5ec9d9a9c402aac22d5dee7ced4a73a8624637b4b77eee2277aefdaa10d7f929`). Both passes are by the same AI session, minutes apart, so this measures care, not independence. That the blind files came first rests on our own record.
- **Postscript.** Image 00187 left, the back of the signed leaf, holds a signed postscript in cipher with a period gloss. This folder did not mention it. It has 89 groups. It was transcribed with the gloss in view, so it is not blind.

### 6.2 Decoding with the unchanged key

| Page | Groups | In the frozen key | Words sure | Words probable | Unread |
|---|---:|---:|---:|---:|---:|
| 00184 | 532 | 518 (97.4%) | 138 | 19 | 0 |
| 00186 | 231 | 224 (97.0%) | 53 | 11 | 0 |
| 00187 left | 89 | 87 (97.8%) | 28 | 3 | 0 |

"Sure" = the frozen key alone gives the word, apart from spelling (umlaut, u/v, i/j and ij, one or two consonants, word division). "Probable" = the word needs a value from `proposed_values.tsv` or a clerk's slip put right, even where the gloss gives the word, or the key gives other letters than the word. Word by word: `words.tsv`. Word division is ours.

Control: the share of decoded letters covered by words of five or more letters from `verification/lexicon_de_v1.txt` is 0.6301 with the frozen key; 200 shuffled keys (seed 20261224) reach at most 0.5426, mean 0.3735, 0/200 at or above. The gap is small because the values are syllables and whole words, so shuffled keys also make German words. The measure was chosen after the text had been read.

Recount after Brice Dudout's review of PR #3554 (24 December 2026, maintainers): five words counted as sure differ from the key output by a dropped or changed letter and are now probable: *aller* (`440 32` = allen-r), *difficultät* (`89` = chu) and *gleicher* (`16 20 12 18 44 32` = g-l-e-i-ch-r) on 00184, *allergnädigsten* and *allerdemütigst* (allen-r again) on 00186. Before: 141 and 55 sure, 224 of 252 with the postscript; now 138 and 53, 219 of 252. Four readings now keep the spelling of the cipher (*hiher*, *hisiger*, *völlich*, *noth*); they had *hieher*, *hiesiger*, *völlig*, *noht*.

`440` is probably *alle*, not *allen*: it stands before `59` (n) in *allen*, before `32` (r) in *aller*, and alone for *alle* on 00185 (line 14, "alle übrige Regimenter"). The key is not changed. The older files 00182, 00183 and 00185 were not recounted by this rule; at least *alle* on 00185 would become a hole there.

### 6.3 Collation with the duplicate (00189-00191)
Script: `check.py`; all differences with a verdict from both images: `collation.tsv`.
- 00184: 506 groups are identical to the reader's transcription of the duplicate. Of 23 places that differ, 3 are real differences between the manuscripts, 16 are misreadings of the duplicate where gloss strokes cross the numbers, and 4 cannot be decided there.
- 00186: 226 or 227 of 231 are identical, depending on the reader. Three real differences, three misreadings.
- Real differences: the duplicate is wrong with 82 for 88 (Statscontoir), a repeated 216, 115 for 215 (hiesiger) and 114 for 214 (diese). The original is wrong with 84 for 81 (bedrängte) and 49 for 59 (in). So 49 is not a new code.
- Slips in both copies: 75 for 74 in *Stadts* and in *Unvermögenheit*, 74 for 75 in *auff*, and a missing `l` in *welches*. The postscript has 97 for 37 in *höchste*.
- Small double marks above some groups stand for umlauts: 75" in *Schützung* and *verhüten*, 162" in *allerdemütigst*, 27" in *Unvermögenheit*, 94" in *Düna*, 99" in *verfügen*.

### 6.4 The four open values
- `632` = **printz**. Viktor Kvant's value is right. On 00190 right the gloss reads "Printz Wiesnowiski" above line 7 and "der Printz" above line 13. The words "Fürst" and "der Feind" in `gloss_v1/00190.txt`, on which section 5.4 rests, are misreadings.
- `682` = **will**, not *werde/wird*. Both places have it in the gloss ("reussiren will", "verschlagen wil"), and it follows 680 = wohl, 681 = weiss.
- `442` = **allezeit** (probable), not *auch*. The gloss is clear ("so muß ich allezeit meinen"), but there is one place only.
- `290` = **tausend**. The original on 00183 left has `281 290 600`, not `28 290 608` as in `transcription_00183.txt`: the 1 of 281 is written, then a blot, and 600 is plain. With 281 = 20 and 600 = man this is "bis auf zwanzig tausend Mann", which is the gloss. The new page gives 289 with the gloss "hundert Pferde", and the number row (281 = 20, 282 = 30) puts 100 at 289 and 1000 at 290.

These and 19 other proposed values are in `proposed_values.tsv` with their evidence. One differs from section 4: `197` = **mu**, not *mo* (gloss "dismuntirten"; the text spells *Mundirung* with mu; between 194 = me and 198 = na the row leaves 195 mi, 196 mo, 197 mu). It stays probable. Whether to add any of them to the key is left to Viktor Kvant and the maintainers.

### 6.5 The holes of 00185
With these values and a new look at the masked places, every bracket in `reading_00185.md` closes except one. The masked numbers are, on the original: 101 in *verschlagen*, 27 in *vonnöthen*, 216 in *so ist*, 323 in *daß er*, 517 at the end. "607" is 601 = march ("im March begriffen", gloss "marche"). `[ver]ringert` is not in the cipher: the numbers are 135 175 24 135 67 57, "geringer" and 57, in both copies. 57 (= m in the key) stays open.

`reading_00185.md`, `transcription_00183.txt`, `transcription_00185.txt` and the figure 450/467 are left as they are. By the same rule the figure could be recounted; that is for the maintainers.

### 6.6 The whole letter
`letter_00181_00187L.md` gives the complete reading and an English translation of 00181-00187 left in one place, with every changed word marked.

Still open: the name of the major-general on 00183 (the cipher has "schiz", the gloss was read "Schyttet"), 57 on 00185, and a check by a person.

## 7. Strict recount of all six files, 27 December 2026

Added by Brice Dudout's agents. `key.tsv`, the transcriptions, the decryptions and the readings are unchanged. No image was opened for this section and no person has checked it. Files: `verification/gloss_promotion/`.

### 7.1 One rule for the six files
Section 6.2 counts a word as a hole when it needs a value outside `key.tsv`, or when the reading drops, adds or changes a letter of the key output. Spelling (umlaut, u/v, i/j, h, one or two consonants, word division) is not a hole. The rule had been applied to 00184, 00186 and 00187L only. Applied to the three older files it gives:

| File | Before | Strict | Holes |
|---|---:|---:|---:|
| 00182 | 152/153 | 143/153 | 10 |
| 00183 | 166/167 | 150/167 | 17 |
| 00185 | 132/147 | 120/147 | 27 |
| together | 450/467 | **413/467** (88.4 %) | 54 |

`recount_holes.tsv` lists the 54 holes with their groups; `recount.py` finds each one in the transcription and prints what the key gives. The word totals 153, 167 and 147 are taken as they stood.

- Fourteen words hold a group that gives another value than the word wants, a slip of the clerk or a misread number (`105` for `101` in *Mangel*, `75` for `74` in *contrahiren* and *resolviret*). The rule for one-digit slips in the README does not apply: this key is rebuilt, not the surviving key of the period.
- Six words of 00185 with a masked group (*verschlagen, vonnöthen, so, geringer, er*, and the last group) were bracketed in the reading but had not been counted. Section 6.5 gives these groups from the original (101, 27, 216, 135, 323, 517). If a second reader confirms them and the transcription is corrected, five of the words close; *geringer* keeps the open 57.
- `619` is *und* in the key. It is read *auch* four times ("sondern auch", "der Feind auch"). The blind gloss of 00188 also has *auch* in two of these places; a second value for 619 is a question for the key, so the four count as holes.
- *[Sachsen?]* on 00183 is `213 10 12 24 33`, which the key gives as *sa-ck-e-n-s*, Sackens. It counts as a hole only because the reading marks a guess.

### 7.2 Twelve words of 00184 and 00186 confirmed by the gloss
The README counts a word as read when the key gives it "or the plain text beside it does". The gloss of the duplicate was read blind on 17 December 2026, a week before the values of `proposed_values.tsv` were written. A criterion for the 33 probable words was written and hashed before the script was run (`CRITERE-lewenhaupt.md`, SHA-256 `d7ca206a1d700e5a867db75b2742bb86bfa878df3ae200cc32aa99456d1a84b0`; local hash only, no timestamp). Its author had already read the word list, the proposed values and the gloss files, so it is a mechanical rule, not a blind test.

- **Promoted, 12:** on 00184 *königliche, mich* (l. 3), *Curland, so* (l. 10 and l. 15), *disposition, mir* (right, l. 2), *hundert*; on 00186 *beherzigung, clemence, succurses, abwenden*. For 00186 at least two of the three blind readers hold the word.
- **Held, 21:** 12 need more than a value (a slip, a dropped letter); 4 are not found with their groups in the duplicate (*Statscontoir, anweisungen*, and *mich* twice in the postscript, which the duplicate does not have); the blind gloss reading does not hold the word for 5 (*mir* twice, *magistrat, sofort, provintz*, whose gloss has *province*). `verdicts.tsv` gives the reason for each.
- **A fault in the script.** The first run gave 5 words. It read the third column of `key.tsv`, which has two, so the key was empty. The column number was corrected after that run; nothing else in the script and nothing in the criterion was changed. If both neighbouring groups must match, *hundert* falls and 11 remain.

### 7.3 Result
413 + 219 + 12 = **644 of 719 cipher words, 89.6 %** (669, 93.0 %, before). The bar of 95 % needs 684. 00182 and 00183 go from read to read in part. The letter still reads as continuous German: most of the new holes are one wrong or missing sign in a word that the sentence makes plain, which the count does not accept.

The 23 values of `proposed_values.tsv` remain proposals. Whether they enter the key is for Viktor Kvant and the maintainers.

## 8. Key v2 Consolidation, High-Resolution Ink Verification, and Full Word Ledger (29 December 2026)

Added by Viktor Kvant (with AI agents) in response to the explicit invitation in sections 5.4, 6.4, and 7.3 to decide on integrating the gloss- and grid-attested values into the key while preserving every prior freeze untouched.

### 8.1 Preservation of Frozen Holdout Artifacts
- `key.tsv` remains byte-identical to `verification/key_v1.tsv` (SHA-256 `2e8501a9...87aaf`), and `verification/*` (including `holdout_00185.txt`, `RESULT_v1.json`, `gloss_v2/`, `gloss_632/`, and `gloss_promotion/`) plus `verification_kubafracek/*` are left 100% untouched. `tools/holdout/check.py lewenhaupt1707` remains `valid`.

### 8.2 Extended Key (`key_v2.tsv`, 345 entries)
`key_v2.tsv` adds **26 gloss- and grid-attested values** from sections 4–6 (`43=c, 86=ce, 104=gu, 128=du, 132=fo, 170=pi, 172=pu, 197=mu, 206=po, 250=so, 251=su, 289=hundert, 290=tausend, 349=den, 442=allezeit, 469=brief, 498=credit, 500=Cur, 561=herr, 589=könig, 598=magistrat, 609=mir/mich, 632=printz, 635=provintz, 664=Stat, 682=will`) and applies **8 verified bilingual/grid/gloss fixes** to `key_v1.tsv`:
- `15`: `u -> ft` (Series 1 `13=f, 14=ff, 15=ft, 16=g` in exact `+35` parallel to Series 2 `48=f..51=g`; resolves `00183L` L11 `19 32 40 15 12` = *Kräfte*; the two `15` readings in `lewenhaupt1706` were `1`/`7` misreadings of `75=u`).
- `89`: `chu -> cu` (exact 5-vowel row `85=ca, 86=ce, 87=ci, 88=co, 89=cu`; resolves `00184R` L10 *difficultät* and leaves only Lewenhaupt's `75=u` slip in `00182R` L26 *Difficultäten*).
- `281`: `tjugu -> zwanzig` (German equivalent matching `289=hundert, 290=tausend`).
- `440`: `allen -> alle` (7/7 occurrences across `00183`–`00186`: `440 24`/`440 59` *allen*, `440 32` *aller/allergnädigsten/allerdemütigst*, `440` *alle*).
- `454`: `armee -> artillerie` (contemporary gloss on duplicate `00187R` L02 explicitly reads *mit Artillerie*).
- `584`: `nichts -> nicht/nichts` (Swedish *intet*, attested as *nicht* on `00182R` L34 and *nichts* on `00184L` L03).
- `619`: `und -> und/auch` (Swedish *och*, attested as *und* throughout and as *auch* 4× across `00182`–`00183`, confirmed by period gloss *auch* on `00188`).
- `642`: `regimenter -> regiment` (Swedish *regemente* stem: `642` *Regiment* on `00183R` L29, `642 33` *Regiments* on `00185L` L08).

### 8.3 High-Resolution Original-Ink Verification (`R0000913_00182`–`00190`)
Full-resolution crops of the original unglossed pages and glossed duplicate resolved 12 earlier transcription errors/masks (all AI-session checks, awaiting human-eye review):
- `00183L` L16: `108 -> 100` (*ganz*, clear oval `0` on original `00183L`).
- `00183L` L18: `28 290 608 -> 281 290 600` (*zwanzig tausend Mann*, confirming section 6.4 directly on original `00183L`).
- `00183R` L24: `412 -> 472` (*Feld*) and `22 -> 92` (*die*, confirming `die Feld-Regimenter und die Stadt Riga` on original `00183R` and duplicate `00188R`).
- `00183R` L28–29: `33 9 18 79` (*Schiz*, duplicate `00189L` gloss *Schyttet*) is probably **Major-General Carl Gustaf Skytte**, from the name in the gloss (1647–1717, vice-governor of Dorpat/Riga), and `213 10 12 24 33` (*Sackens*) is closed.
- `00185L–R`: all six masked `?` slots verified on original ink (`L13: 101`, `L16: 27`, `L18: 216`, `L23: 101` [not `135`], `L29: 323`, `L39: 517`) plus `L19: 607 -> 601` (*March*) and `L24: 107 -> 101` (*wegen*, confirmed on `00185R` and `00190R`). On `00185R` L23, `101 175 24 135 67 57` is confirmed in ink on both original and duplicate (`geringerm`, a writer's slip `57` for `74` under the gloss *geringert*) and stays counted as a hole.
- `00182L` L05: duplicate `00187R` preserves crisp `151=ko` in *Polozko* (just as `00188` preserves `91=de` in *Pferde* on `00183L` L05); both original blots are conservatively kept as holes in `word_ledger.tsv`.

### 8.4 Full Token-Verified Ledger (`word_ledger.tsv`) & Independent Control
Applying the single strict whole-word rule of section 7.1 across all 742 words (2,429 tokens, 100% aligned by `verify_replay.py`; on `00186L` l6, original slips `84` and `49` are resolved by unanimous 3/3 blind duplicate readings `81=be` *bedrängte* and `59=n` *in* on `00191`):
- `R0000913_00182`: **156/163 = 95.7%** (7 holes)
- `R0000913_00183`: **175/182 = 96.2%** (7 holes)
- `R0000913_00185`: **140/145 = 96.6%** (5 holes)
- `R0000913_00184`: **154/157 = 98.1%** (3 holes)
- `R0000913_00186`: **62/64 = 96.9%** (2 holes; *bedrängte* and *in* attested 3/3 on duplicate `00191`)
- `R0000913_00187L`: **30/31 = 96.8%** (1 hole)
- **Whole letter:** **717/742 = 96.6%** (25 holes; zero unattested codes).
