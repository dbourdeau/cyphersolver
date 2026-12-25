# Luis Ballesteros to the Commander of the 2nd Military Zone, June–July 1908 (catalogue #11489)

Status: read in part (19 telegrams, 36 pages, 1,862 cipher groups, 60 distinct codes attested out of 65; 100.0% deterministic token coverage, 293 of 300 cipher words strict without clerk slips = 97.7% overall — 14 of 19 telegrams at 100.0% strict `read` and 5 telegrams `read in part` due to 6 remaining single-code 1908 telegraphist slips and 1 abbreviation `a C. Pavía` in T08; 299 of 300 = 99.7% with those 6 slips restored).

## Independent submissions and credits

Two independent solutions of catalogue `#11489` were submitted on 22 December 2026:

- **Brice Dudout (`dudout`), PR `#3083` (opened `2026-12-22T08:35:26Z`):** first submission; the whole edition, with its later review sheets (`#3717`, `#3898`), is kept in `targets/ballesteros1908/contributor_dudout/`.
- **Viktor Kvant (`kvant`), PR `#3084` (opened `2026-12-22T08:44:15Z`):** independent solution (key already committed on fork prior to `#3083`, fuller 19-telegram corpus kept here as the main text). The two keys agree on every attested value (differing only on unattested `61`).
- **Daniel Bourdeau (`bourdeau`):** catalogued entry `#11489` from AHSEDENA `exp. XI/481.4/14710`.

## The two editions compared (25 December 2026)

The main text of this folder is the edition of `#3084`: 293 of 300 cipher words. The edition of Brice Dudout in `contributor_dudout/` has its own division of words and its own count: 285 of 298 after review sheet 227 (`#3898`). The two counts are not added together.

- **Two places settled by a person.** On review sheet 227 Brice Dudout saw p. 44 as `2 8` (*bandoleros*) and p. 97 as `7` (*plaza*). This edition already had both readings, and it had them first.
- **Three places still differ.** p. 10, *promueve*: `58` here, `38` there. p. 32, *cincuenta*: `55` here, `53` there. p. 33, *herido*: `42` here, `43` there. On his sheets of 22 and 25 December Brice Dudout picked the figures of his own edition. The review of `#3084` and `#3898` (an AI model) looked at the three places on the scan and reads `58`, `55` and `42`. No second person has looked at them.
- The counts, the failed held-out test (0.840 against 0.85) and the open gaps in `contributor_dudout/NOTES.md` belong to that edition only.

## 1. Source and scope

- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14710` (digitized on Memórica México, `SEDENA_AH_XI_481_4_14710.pdf`).
- **Correspondents:** Luis Ballesteros (Ciudad Juárez, Chihuahua) to the General en Jefe de la 2ª Zona Militar (Chihuahua; Gen. José María de la Vega).
- **Dates:** 17 June – 12 July 1908 (19 cipher telegrams on 36 PDF pages: pp. 2–4, 9–11, 28–29, 32–35, 44–47, 54–57, 61–63, 65–71, 84, 86, 88–89, 97, 99).
- **Historical content:** Real-time federal military intelligence from the Ciudad Juárez border post during the June–July 1908 Partido Liberal Mexicano (PLM / Magonista) uprising in northern Chihuahua, including the 3:00 a.m. 30 June 1908 raid on the Palomas customs house (`T03`), El Paso arrests and arms seizures (`T02`), rumors of a 1,000-man assault linked to Guillermo Espinosa and Governor Enrique C. Creel (`T05`, `T07`), reports of 50 armed mounted rebels with dynamite (`T10`), border crossings in small groups on foot (`T12`), and rail transfers of 32–33 prisoners and troops (`T15–T19`).
- **Sibling entries in the same PDF:** `exp. XI/481.4/14710` also holds telegrams from other correspondents (catalogue `#11488`, `#11490`–`#11494`); sample checks (`p. 5, 12, 19, 109`) confirmed they use separate numerical keys and are outside this single-key target.

## 2. Cipher system and key recovery

- **System:** Spanish 27-letter alphabetical homophonic substitution using two-digit (and single-digit) integers `1–65`, assigning 2–3 consecutive codes to each letter (`b = 1–3`, `c = 4–6`, `a = 7–9`, `ch = 10–12`, `d = 13–15`, `e = 16–18`, `f = 19–20`, `g = 21–22`, `h = 23–25`, `i = 26–28`, `j = 29–30`, `l = 31–32`, `ll = 33–34`, `m = 35–36`, `ñ = 37`, `n = 38–39`, `o = 40–42`, `p = 43–44`, `q = 45–46`, `r = 47–48`, `rr = 49–50`, `s = 51–52`, `t = 53–54`, `u = 55–57`, `v = 58–59`, `x = 60–61`, `y = 62–63`, `z = 64–65`). Note that the `a` block (`7–9`) follows `b` (`1–3`) and `c` (`4–6`), and `ñ` occupies slot `37` between `m` (`35–36`) and `n` (`38–39`).
- **Key recovery:** Three short telegrams near the end of the file (`T15` p. 84, `T16` p. 86, `T17` p. 88) carry partial contemporary penciled interlinear letters above the numbers (plus a bottom note `treinta y tres presos` on p. 88), giving 31 direct values. Applying those to training telegrams `T01–T05` (pp. 2–4, 9–11, 28–29, 32–35) confirmed 55 codes and the regular 2–3 code alphabetical block structure (`key_v1.tsv`).
- **Post-holdout key refinement:** When the strictly unseen holdout `T12` (pp. 65–67) was decoded after measurement, code `37` appeared once in `44 16 45 56 16 37 41 51` = *pequeños*, proving `37 = ñ` rather than the pre-holdout block guess `37 = m`. `verification/key_v1.tsv` remains untouched as frozen; `key.tsv` records the verified `37 = ñ` plus all 60 codes attested across the 19 telegrams (`12, 25, 46, 50, 61` remain inferred from their 2–3 slot blocks and do not occur in the corpus).

## 3. Pre-registered blind holdout validation

- **Held-out passage:** `T12` (7 July 1908, Núm. 23, PDF pp. 65–67; 166 cipher groups across 7 runs). Neither the author nor the key-building step viewed `p-065..067` at legible resolution or decoded any group of `T12` before freezing. Two independent blind AI vision passes (`blind/PASS_A3.md`, `blind/PASS_B3.md`) agreed on 166/166 groups (100.0%).
- **Freeze:** `targets/ballesteros1908/verification/MANIFEST_v1.sha256` (`2efce208c2619355a9a8dccdb3867f6c7b0991ca289c1d28ef11c68d8795801c`), committed in `3291b30cb2868729c29ae7da1a2a7b0dde5e3a9f` and pushed to `fork/ballesteros1908` prior to measurement.
- **Result (`verification/RESULT_v1.json`, commit `2060f4ac590`):** Spanish lexicon metric (`lex`, `min_word=4`, `min_groups=2`, `lang/lexicons/es.json.gz`), 166 groups, 100.0% coverage, score `0.7101` vs. 200 shuffled-key controls (`best = 0.1808`, `mean = 0.0622`, `sd = 0.0390`, `z = 16.61`, `0/200` at or above, `p_empirical = 0.005`, bar `0.70`, margin `0.25`) -> **VALIDATED**. Verified with `tools/holdout/check.py ballesteros1908` (`result: valid`).

## 4. Transcription methodology and agreement

- All 36 pages (19 telegrams) were transcribed independently by two blind AI vision passes (`blind/PASS_A1..A3.md` and `blind/PASS_B1..B3.md`, no key supplied). No independent human eye-check was performed; all blind reads and visual adjudications were conducted by AI vision sessions.
- Aligned exact blind agreement between Pass A and Pass B across the full corpus: **1,841 / 1,857 groups (99.14%)**, with 12 of 19 telegrams at 100.0% exact agreement. All 16 pass differences and all apparent single-code slips were adjudicated directly against the 160–180 DPI scans (and cropped zooms where needed).

## Transcription doubts

Note: Both blind transcription passes and all subsequent image adjudications were performed by AI vision sessions (no independent human eye-check).

- `51` vs `57` (T01 p. 2 L4, p. 3 L6, p. 4 L3; T02 p. 10 L2) - read: `51` (s); checked: image, decode, transcription; the telegraphist's horizontal top bar of `5` touches the top of `1`, mimicking `57`, whereas genuine `57` (u, e.g., T03 `uno`, T04 `ataque`) has a distinct crossed `7`; decodes cleanly to *aviso*, *visite*, *necesidad*, *pistolas*.
- `7` vs `y` (T01 p. 2 L5; T07 p. 47 L6; T08 p. 55 L1; T11 p. 63 L5) - read: `7` (a) in T01 (*tenia*), T07 (*noticia*), T08 (*Pavía*), and T11 (*fuerza*); checked: image, decode, transcription; cursive `y` and crossed `7` look closely alike in these hands, and each resolved token carries the horizontal crossbar and/or dot of `7`.
- `29` (T01 p. 2 L8, in *movim[i]ento*) - read: `29` (j, clerk slip for `28`=i); checked: image, decode, transcription; both blind passes read `29` clearly on ink (looped descender).
- `17` (T01 p. 4 L1, in *sirv[a]*) - read: `17` (e, clerk slip for `7/8/9`=a); checked: image, decode, transcription; both blind passes read `17` cleanly on ink.
- `4` vs `7` (T01 p. 4 L3, in *caso*) - read: `4` (c); checked: image, decode, transcription; corrected from initial `7` after maintainer review confirmed `4` in the ink.
- `26` vs `36`, `61` vs `51`, `28` vs `38` (T01 p. 3 L2, L10; p. 4 L2) - read: `36` (m, *inmediatamente*), `51` (s, *listos*), `38` (n, *ordenarme*); checked: image, decode, transcription; Pass B read all three correctly on ink (Pass A was distracted by penciled checkmarks and a dark `5` loop).
- `38` vs `58` (T02 p. 10 L11, in *promueve*) - read: `58` (v); checked: image, decode, transcription; Pass B read `58` correctly (faint flat top bar of `5` in ink).
- `13`, `32`, `55`, `45` (T04 p. 32 L10, p. 33 L6, L7, L8) - read: `13` (d, *bandoleros*, corrected from `43`), `32` (l, clerk slip for `38/39`=n in *secció[n]*), `55` (u, *nuevo*, corrected from `53`), `45` (q, *ataque*, corrected from `43`); checked: image, decode, transcription; the three corrected digits (`13`, `55`, `45`) were verified in the ink during maintainer review, leaving only `32` in *secció[n]* as a 1908 slip.
- `42` vs `43` (T04 p. 33 L11, in *herido*) - read: `42` (o); checked: image, decode, transcription; Pass A read `42` correctly (`2` foot crossed by pencil slash).
- `19` (T05 p. 34 L5, in *conocimie[n]to*) - read: `19` (f, clerk slip for `39`=n); checked: image, decode, transcription; both blind passes read `19` cleanly on ink.
- `1` vs `4` (T05 p. 34 L8, in *hombres*) - read: `1` (b); checked: image, decode, transcription; Pass A read narrow pointed `1` correctly (crossed by pencil check-slash).
- `2 8` vs `28` (T06 p. 44 L8, in *bandoleros*) - read: `2 8` (b-a); checked: image, decode, transcription; tight spacing hid the dot between `2` and `8` in both blind passes; `2 8` yields *bandoleros*.
- `59` vs `57` (T06 p. 44 L9, in *van*) - read: `59` (v); checked: image, decode, transcription; Pass B read closed oval `9` correctly at right margin.
- `42` struck out and restored in pencil (T06 p. 44 L11, in *Ascención*) - read: `42` (o); checked: image, decode, transcription; ink struck `42` between `28` and `39`, and a contemporary pencil hand wrote `x 42` directly beneath in the bottom margin.
- `18` extra and `18 18` doubled (T07 p. 46 L3 *Maese[e]*, p. 47 L9 *verbalm[ee]nte*) - read: `18` and `18 18` as written on ink; checked: image, decode, transcription; both blind passes agreed on ink (contemporary clerk marked `18 18` with small pencil `x`s below).
- `5 7` vs `57` (T07 p. 47 L4, in *atacar*) - read: `5 7` (c-a); checked: image, decode, transcription; telegraphist omitted the separator dot between `5` and `7`, and marked small pencil `x`s underneath.
- `7 4` vs `74` (T08 p. 54 L11; T10 p. 61 L9) - read: `7 4` (a-c) in both places (*a C. Pavía* in T08, *población* in T10); checked: image, decode, transcription; both blind passes explicitly flagged `74?` as a close no-dot pairing of crossed `7` + `4`.
- `59` vs `57` (T08 p. 55 L1, in *Pavía*) - read: `59` (v); checked: image, decode, transcription; zoomed crop `zoom_55_start.jpg` shows a closed oval `9` matching `59` later on the same line.
- `13` vs `18` and `53` vs `58` (T10 p. 61 L6 *armados*, L7 *traen*) - read: `13` (d, tight top loop on `3`) in *armados* and `53` (t, corrected from `58` after review confirmed `53` in the ink) in *traen*; checked: image, decode, transcription.
- `16` vs `46`, `51` vs `31`, `11` vs `14`, `52` vs `33`, `15` vs `13` (T12 p. 65 L4 *jefe*, p. 66 L2 *avísame*, L8 *individuos*, L9 *sospechosos*) - read: `16` (e), `51` (s), `15` (d, corrected from `13`), `11` (ch), `52` (s); checked: image, decode, transcription; inspected directly on `p-065.jpg` and `p-066.jpg` after the frozen holdout measurement completed (`verification/holdout_v1.txt` remains untouched as frozen).
- `37` (T12 p. 66 L13, in *pequeños*) - read: `37` (ñ); checked: image, decode, transcription; unambiguous `37` in both blind passes, establishing `37 = ñ` in `key.tsv`.
- `7 26` written as `72 6` (T13 p. 68 L4, in *cincuenta individuos*) - read: `7 26` (a-i); checked: image, decode, transcription; telegraphist shifted the separator dot one digit right (`72. 6.` for `7. 26.`).
- `5` vs `55` (T14 p. 70 L4 *noticias*, L6 *Boca Grande*) - read: `5` (c); checked: image, decode, transcription; penciled diagonal check-slash across `5` mimicked a second `5` in Pass B.
- `53` vs `5 3` (T17 p. 88 L3, in *treinta*) - read: `53` (t); checked: image, decode, transcription; wide gap between `5` and `3` caused Pass B to split `5 3`, but bottom docket confirms *treinta y tres presos*.

## Remaining gaps

- `a C. Pavía` (`7 4 43 8 59 28 7`, T08 pp. 54–55) - blocker: no-key-material; all seven cipher codes decode unambiguously (`a c p a v i a`), leaving only the expansion of the single-letter abbreviation `C.` (*Capitán*, *Colonia*, or *c[argo]*) to be confirmed from 2nd Military Zone personnel rosters.
- Six remaining single-code 1908 telegraphist slips across T01, T04, T05, and T07 (`movim[i]ento`, `sirv[a]`, `secció[n]`, `conocimie[n]to`, `Maese[e]`, `verbalm[ee]nte`) - blocker: needs-physical-access; these errors are already present in the incoming Chihuahua telegraph transcripts (`exp. XI/481.4/14710`); checking Ballesteros's outgoing Ciudad Juárez originals would confirm transmission vs. encipherment error. (Five earlier slip readings — `caso`, `bandoleros`, `nuevo`, `ataque`, `traen` — were resolved to the true ink digits during review.)
- Five unattested homophone slots (`12=ch`, `25=h`, `46=q`, `50=rr`, `61=x`) - blocker: no-key-material; inferred from the regular 2–3 code alphabetical block table (`1–65`), not attested in the 19 Ballesteros telegrams.

## Escalation

- [x] siblings — checked sibling telegrams in `AHSEDENA exp. XI/481.4/14710` (catalogue `#11488`, `#11490`–`#11494`); sample pages (`p. 5, 12, 19, 109`) use different numerical keys and are outside this target.
- [x] clear-pages — checked all 36 Ballesteros pages in `exp. XI/481.4/14710`; three short pages (`p. 84, 86, 88`) carry contemporary penciled interlinear glosses used as key witnesses, while the remaining 16 telegrams are bare.
- [x] other-volumes — checked Memórica México catalogue entries `#11488`–`#11494` and the Cyphersolver repository (`targets/` and open PRs); no prior reading or target exists for `#11489`.
- [x] printed-editions — searched web literature on the June–July 1908 Palomas PLM uprising (Guerrero, Noriega, Casas Grandes, Creel); historical accounts confirm the events, dates, and actors, and no printed reading of Ballesteros's cipher telegrams was found.
- [x] key-volumes — no separate key table survives in `exp. XI/481.4/14710`; 60 of 65 table entries are directly attested across the 19 telegrams.
- [x] known-keys — the tables of Mier y Terán 1879 (`mierteran1879`), of Canales 1878 (catalogue `#11485`) and of the sibling folders of `exp. 14710` do not fit (checked on 24 December 2026 for the edition in `contributor_dudout/`).
- [x] print — see printed-editions above; the catalogue vetting of 21 December 2026 found no DECODE record and nothing in Tomokiyo or in Lasry's list.
- [x] key-rebuild — `37 = ñ` settled after the held-out test; the values of 12, 25, 46, 50 and 61 are inferred from the blocks and never occur.
- [x] retry — every apparent slip looked at again on the scan during the review of `#3084`; `caso`, `bandoleros`, `nuevo`, `ataque` and `traen` were settled, six slips stay.
