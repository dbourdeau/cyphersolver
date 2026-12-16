# Paleographic, Structural, and Cryptographic Notes (`lewenhaupt1707`)

Status: read in part, open avenues.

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

## Transcription doubts

- `?` (`00182L` L05 group 4) - read: `?` (`150` or `200`, `ko` in *Polozko*); checked: image, decode; heavy ink oval obscures the final digit.
- `32` (`00182R` L05 group 11) - read: `32` (`r` in *sondern*); checked: image, decode; smudged first digit, matches stroke shape and recurring `216 24/59 91 32 59` pattern.
- `82` (`00182R` L19 group 3) - read: `82` overwritten over `32` (`r` in *Gefahr*); checked: image, decode; scribe wrote `8` over `3`.
- `?` (`00183L` L05 group 3) - read: `?` (`91=de` in *Pferde*); checked: image, decode; ink blot covers second digit after `9`.
- `412` (`00183R` L04 group 3) - read: `412` (likely scribal/visual slip for `472=feld` in *die Feld-Regimenter*); checked: image, decode; `1` vs `7` stroke ambiguity.
- `101`/`107`, `27`/`24`, `226`/`216`, `?`/`323`, `517`/`577` (`00185L–R` positions 164, 197, 223, 288, 366, 508) - read: masked as `?` in `transcription_00185.txt` and `verification/holdout_00185.txt`; checked: image, decode, transcription; the 6 positions out of 509 where independent blind Readers A and B differed (`503/509 = 98.82%` consensus) were conservatively replaced with `?` prior to freezing `MANIFEST_v1.sha256`.

## Remaining gaps

- 00185: 22 holes in 147 words, 14 codes found after measurement with probable values (section 4) - blocker: workable; the glossed duplicate 00187R-00190 and leaves 00184/00186 were left unopened on purpose before the key freeze.
- 00183: unattested code 290 and one blotted group - blocker: workable; other glossed leaves of R0000913 may attest it.
- Human check of the digits against the scan - blocker: workable; both blind transcribers were AI sessions (98.82% agreement on 00185, 6 positions masked `?`).

## Escalation

- [x] siblings: lewenhaupt1706 key applied and corrected; 00187R viewed before the freeze; 00187R-00190 otherwise not yet opened.
- [x] clear-pages: the glossed duplicate 00187R-00190 is in the same volume; 00187R was viewed before the freeze (it glosses 00182L and the opening lines of 00182R), 00188-00190 are not opened (see Open avenues). No clear copy of 00182-00185 is in the repository.
- [x] known-keys: the lewenhaupt1706 key tried and extended (33 new codes, 6 fixes).
- [n/a] print: no printed edition identified.
- [x] key-rebuild: key extended on 00182-00183, frozen, applied blind to 00185.
- [x] retry: the 14 post-measurement codes retried on 00185 and kept out of the frozen key.

## Open avenues

- Open the glossed duplicate 00187R-00190 and the unopened leaves 00184 and 00186L, which may attest the 14 post-measurement codes of section 4, code 290 and the blotted group on 00183, and may give the 22 holes of 00185 a second witness. Re-read 00185 with the extended key afterwards and test the extension on a new passage; the frozen holdout does not cover it.
- Have a person compare the transcribed digits of 00182, 00183 and 00185 with the images.
