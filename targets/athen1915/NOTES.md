# German General Staff → Military Attaché at Athens, November 1915 – January 1916 (catalogue 12028, NARA RG 242 T1022 Roll 854)

Status: read in part. Eighteen telegrams, 841 of 917 groups (91.7%). A further 60 groups on 55 lines have a value in the published table that rests only on telegrams of this same roll; with them it is 901 of 917 (98.3%). The figures per part that follow, and the marks in the readings, are by the published table. Part 1 (five telegrams, this file): 408 of 411 (99.3%); 29 December 1915 was reviewed as read and the other four in part (24 December 2026; document states kept unchanged pending maintainer review because the 37 lines added to the published table in Part 1 rest on Roll 854 only). Part 2 (seven telegrams, `NOTES_part2.md`): 281 of 287 (97.9%); 16 December 1915 was reviewed as read, five in part, and 14 January 1916 as decoded, not read (document states kept unchanged pending maintainer review; 18 of 19 newly published Part 2 values rest on Roll 854 only, and `26960 = Zukunft` is independently attested from Galatz). Part 3 (six telegrams, `NOTES_part3.md`): 212 of 219 (96.8%); five are read, 2 January 1916 in part. Catalogue: 12028.

Five German General Staff (Abteilung III b / Nachrichtenoffizier Berlin) code telegrams forwarded through Admiralstab der Marine, Dezernat B 3, to the German military attaché at Athens, read in the **Athens variant (`Punkt = 25742`)** of the **Yellow "Mackensen" Satzbuch** (reconstructed and published by George Lasry on The WWI Cipher Repository, https://ww1ciphers.com/chapter/satzbuch-mackensen) together with its embedded **12-pair self-reciprocal letter involution** (https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups).

Across the five telegrams (`367` five-digit codegroups, `2` four-digit supplement signs, and `42` embedded letter-cipher tokens), **`364/367` (`99.2%`)** five-digit codegroups match published `ww1ciphers.com` Mackensen Satzbuch values directly (`361` via the published Athens Table 3 page map, which now includes `Bukarest 414 = Athens 416 / Galatz 414`, `685 = 682`, and `688 = 683`, and `3` via `Athens 533 = Bukarest 538`, which remains outside Table 3; up from `323/367` = `88.0%` after syncing `37` lines / `41` occurrences added to the published table in December 2026 — all `37` resting on Roll 854 telegrams only and not independent checks), **`2/2`** four-digit supplement signs match (`081-51`, `081-52`), **`2/367`** are documented raw-ink adjacent-digit clerk transposition slips (`88513 -> 88531 = ist`; `21438 -> 21348 = sofort`), and **`1/367`** (`56284 = b844-62`, before `15308` drop last 3 letters in `athen1915-05`) remains absent from the published chapter table. All **`42/42` (`100%`)** embedded letter tokens decode deterministically, attesting two letter-involution pairs (**`b <-> z`** bidirectionally and **`j -> v`**) missing from `ww1ciphers.com`'s published 10-pair Athens/Galatz table.

## Prior Work & Scope

- **Existing repository research:** `research/hunt_2026-12-22/nara_242/` transcribed a subset of Roll 694/695/759/854 attaché telegrams and established that Athens, Constantinople, Bucharest (Roll 672), and Sofia share one codebook (`p = 0.0002`), with Athens placing the line number in digits `2` and `3`.
- **Published Athens telegrams on `ww1ciphers.com`:** At initial submission (23–24 December 2026), the five Athens Mackensen telegrams listed at https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen were all drawn from Rolls 694 and 695 (`r.694 f.1025`, `f.1054`, `f.1059`, `ff.1075–1076`; `r.695 f.0076`), and none of these five Roll 854 telegrams (`ff.310–312`, `438–439`, `447–448`, `475`, `488`) was published there; all 18 Roll 854 telegrams were subsequently added to that page in December 2026 (bringing the listing to 23 telegrams).
- **What this contribution adds (ciphertext-only with respect to key material prior to codebook lookup):**
  1. Ink-level transcriptions of all five Roll 854 Athens telegrams across **9 full-resolution NARA TIFF scans**, including the previously untracked continuation and collation-repeat frames (`f.311`, `f.312`, `f.439`, `f.448`).
  2. Complete 12-pair self-reciprocal letter involution key (`a<->u, b<->z, c<->g, d<->m, e<->o, f<->l, h<->k, i<->y, j<->v, n<->t, p<->w, r<->s`), adding **`b <-> z`** (`2x b->z`, `5x z->b` ink) and **`j -> v`** (`4x` ink) beyond the 10 pairs published on `ww1ciphers.com`, and identifying `tez` / `qetez` (`nob`) as **N.O.B.** (*Nachrichtenoffizier Berlin*).
  3. Two newly confirmed Athens -> Bukarest word-page mappings missing from `ww1ciphers.com` Table 3 (**`Athens 416 = Bukarest 414`**, `68841 -> 414-88 = Pass-`, `3x`; **`Athens 533 = Bukarest 538`**, `38453 -> 538-84 = übrig`, exact published hit, plus `36553 -> 538-65` and `30753 -> 538-07` *(corrected from an initial faint-stroke `3`/`8` misread `88453/86553/80753` after bold `37153` on Part 2 `f.477` and native-resolution re-check of `f.438/439`)*), plus the two opening geographical-name A-pages (**`Athens 685 = Bukarest 682`** and **`Athens 688 = Bukarest 683`**).
  4. Reproducible stdlib-only decoder (`replay_athen1915.py`), standalone verifier (`verify_athen1915.py`), attested-only key table (`athen1915_key_attested.tsv`, strictly limited to the `201` codegroups occurring `>= 1x` in these five telegrams), raw decodes, cleaned German readings, and English translations (`reading.md`).

**The telegrams on ww1ciphers.com.** George Lasry, The WWI Cipher Repository, has a page for each of the eighteen (links from George Lasry, 27 December 2026, #4042; the number is the number of the telegram here, athen1915-01 to -18): [01](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0310-sb-mackensen), [02](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0438-sb-mackensen), [03](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0447-sb-mackensen), [04](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0475-sb-mackensen), [05](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0488-sb-mackensen), [06](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0280-sb-mackensen), [07](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0410-sb-mackensen), [08](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0443-sb-mackensen), [09](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0457-sb-mackensen), [10](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0477-sb-mackensen), [11](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0521-sb-mackensen), [12](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0539-sb-mackensen), [13](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0450-sb-mackensen), [14](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0482-sb-mackensen), [15](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0520-sb-mackensen), [16](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0542-sb-mackensen), [17](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0549-sb-mackensen), [18](https://www.ww1ciphers.com/message/nara-rg242-t1022-r854-0551-sb-mackensen). Linked, not copied. The final numbers of 16, 17 and 18 (725, 741, 802) are now on these pages, with credit to Vincent Johansson; the notes of part 3 were written before that and call them "left raw".

## The Documents (NARA RG 242, T1022, Roll 854, NAID 336609854)

| File | Frame | Date | Bytes | SHA-256 | Role |
| --- | ---: | --- | ---: | --- | --- |
| `T1022-0854-00310.tif` | 310 | 1915-11-11 | `35910478` | `2e996816688189affdbb6ef208c0dbbb382e47c2b9b23a5d8013448b62d986b1` | `athen1915-01` top half (covered below by clear slip; full sheet 1 on f.311) |
| `T1022-0854-00311.tif` | 311 | 1915-11-11 | `35910478` | `d227edf1f5769224ac726a4556ff40a130e462dc50b6edcbc8ae0a7d6e425e3f` | `athen1915-01` complete sheet 1 (file B 21444) |
| `T1022-0854-00312.tif` | 312 | 1915-11-11 | `35910478` | `d03838141f8153761c04ed4331210a4d22319be74d19782f9ead1452bcd4f9fe` | `athen1915-01` sheet 2 continuation + complete `vergl.` collation repeat |
| `T1022-0854-00438.tif` | 438 | 1915-12-12 | `35910478` | `12b2f6f9dd9ea0ccad26a929e925179dd1b21310dafcf32061eb0db6805bc19e` | `athen1915-02` complete telegram (file B 24219) |
| `T1022-0854-00439.tif` | 439 | 1915-12-12 | `35788750` | `b158761aaa359332a1ab7e5f293589d54b2f818c6f29b9d73a7e9447b9f54953` | `athen1915-02` complete numeric `zahlenvergleich` collation repeat |
| `T1022-0854-00447.tif` | 447 | 1915-12-14 | `35423558` | `86cd1d63f44ed02dc96006972e605aff69f66dd99d7a68231ff64d67045430bf` | `athen1915-03` complete telegram + `zahlenvergleichung` (file B 24389) |
| `T1022-0854-00448.tif` | 448 | 1915-12-14 | `35910478` | `35dc8c69063f88af0af26d8703ba81e73f00325d6a060e69cfa838399557c3d2` | `athen1915-03` verso `qe-` letter-group collation repeat (`qehekf`) |
| `T1022-0854-00475.tif` | 475 | 1915-12-29 | `34084542` | `c6c98277fe80e1970832353d9ae14635a34d04aa8b301eea4e44815f4b93e5b4` | `athen1915-04` complete telegram + `vergleichung` (file B 25449) |
| `T1022-0854-00488.tif` | 488 | 1916-01-06 | `37371222` | `357190c48f01d53b7e97c7b6d05954cc1e9d1ca4b2665330754d0db33af0fe1e` | `athen1915-05` complete telegram (file B 414) |

Adjacent frames `313`, `449`, `476`, and `489` were checked and confirmed to be Admiralstab forwarding cover slips (`Telegramm an: ...`) containing no additional ciphertext.

## Codebook Structure & Mechanical Verification

- **GLIPA digit order:** In the Athens variant (`Punkt = 25742`), each five-digit codegroup `d1 d2 d3 d4 d5` encodes Athens page `PAG = d4 d5 d1` and line `LI = d2 d3`. Four-digit grammatical supplement signs omit the leading zero (`P = 0`), giving page `0 d4 d1` and line `d2 d3` (`1518 -> 081-51`, drop last letter; `1528 -> 081-52`, drop last two letters; five-digit `15108` and `15308` also occur with explicit `0` in `athen1915-05`). Numbers occupy Athens page `924` (`Bukarest 928`), where `4nn92` encodes the literal integer `nn` (`40692 = 6`, `41092 = 10`, `42892 = 28`, etc.).
- **Permutation sweep (`5! = 120`):** Testing all `120` intra-group digit permutations of all `367` five-digit codegroups against the canonical `PAGLI` Mackensen codebook yields a single overwhelming peak at cyclic rotation `DEABC` (`perm = [3, 4, 0, 1, 2]`): `323/367` exact hits (`88.0%`, `z = +9.91`), vs. `4.4%` for identity and `27.8%` for second place.
- **Attestation split (`athen1915_key_attested.tsv`):** `201` unique codegroups attested `>= 1x` (`63` attested `>= 2x`, `138` singletons `1x`, `0` unused entries), comprising `198` exact published/new-page values (`63 >= 2x`, `135` singletons: `193` `ww1ciphers_exact` + `3` `new_athens_page_exact` + `2` `ww1ciphers_exact_4d`), `2` raw-ink clerk slips (`21438`, `88513`), and `1` unpublished Mackensen line (`56284`).
- **Embedded 12-pair letter involution (`athen1915_involution_key.tsv`):**

| Pair | `a -> b` (ink) | `b -> a` (ink) | Bidirectional Ink | Status vs. `ww1ciphers.com` |
| --- | ---: | ---: | --- | --- |
| `a <-> u` | 10 | 40 | yes | present |
| `b <-> z` | 2 | 5 | yes | **newly attested** |
| `c <-> g` | 5 | 11 | yes | present |
| `d <-> m` | 11 | 10 | yes | present |
| `e <-> o` | 19 | 22 | yes | present |
| `f <-> l` | 14 | 8 | yes | present |
| `h <-> k` | 13 | 9 | yes | present |
| `i <-> y` | 3 | 25 | yes | present |
| `j <-> v` | 4 | 0 | no (`j->v` 4x) | **newly attested** |
| `n <-> t` | 9 | 22 | yes | present |
| `p <-> w` | 2 | 3 | yes | present |
| `r <-> s` | 19 | 19 | yes | present |

## Transcription & Paleographic Notes

All nine frames were transcribed directly from native-resolution TIFF crops and cross-checked against every collation repeat (`f.312`, `f.439`, `f.447`, `f.448`, `f.475`):

- **Teleprinter `3` vs. `8`:** On the Ferndruck tape (`f.438/439`, `f.447`), `3` has a wide flat horizontal top bar while `8` has a narrow rounded top loop with a faint left curve. Native-resolution inspection corrects systematic OCR `8 -> 3` misreads (`14785` Sofia, `92839` Nachrichtendienst, `78838` nach, `51338` mit, `17858` wird, `86414` beide, `89554` Verbindung, `88821` en, `28124` finanz, `68841` Pass-, date `18.11. Nr. 39`).
- **Raw-ink clerk slips (preserved unedited in `athen1915_messages.tsv`):**
  - `athen1915-01` (`f.312`, body & `vergl.`): `88513` (transposed `13` for `31` in `88531 = ist`, `b315-85`).
  - `athen1915-02` (`f.438`): `qewysuor -> piraes` (omitted cipher `a` -> plain `u`); `qehsytcz -> kringb` (crisp in ink, kept unedited).
  - `athen1915-03` (`f.447`, body & `zahlenvergleichung`): `21438` (transposed `43` for `34` in `21348 = sofort`, `b489-13`).
  - `athen1915-03` (`f.447` front vs. `f.448` verso): front prints `gehekf` (`ge-` prefix typo for `qe-`); verso collation repeat prints `qehekf` (`kohl`).
- **Codebook note (`70654 = b540-06`):** `ww1ciphers.com` glosses `540-06` as `und`; preserved verbatim in the key table, while its alphabetical position immediately before `540-07 unmöglich` also suggests `unmittelbar` in `athen1915-03`.

## Remaining gaps

- **60 groups on 55 lines** (41 in Part 1, 19 in Part 2) have a published value that rests only on telegrams of this same roll. They are not counted as read - blocker: open-codes; another telegram with the same group would settle each one.
- `56284` (`b844-62`, before `15308` drop last three letters in `athen1915-05`) - blocker: open-codes; not in the published chapter table (the other 37 Part 1 lines, 41 occurrences, are in `ww1ciphers.com/chapter/satzbuch-mackensen` since December 2026, all from Roll 854 telegrams only and not independent checks)
- two groups with exchanged figures, `88513` and `21438` - blocker: open-codes; read as `88531` and `21348`
- part 2: 4 groups on 4 lines without a published value (`68336` and `56068` in `athen1915-06`; `11448` and `03817` in `athen1915-11`) - blocker: open-codes; list in `NOTES_part2.md` (19 other Part 2 lines, 20 occurrences including `54078 = Lörrach` twice, plus `62714 = Bauer` four times, are in the published table since December 2026: only `26960 = Zukunft` is attested on that site from another telegram, Galatz `paaa-rz201-20085-img246-sb-mackensen`; the other 18 newly published values and `62714` rest on Roll 854 only and are not independent checks)
- part 3: six groups of telegram 14 without a published value, and `65414` in telegram 18 - blocker: open-codes; the table has *Bedenken* for `65414`, the reading *Bedeckung*
- part 2: two slips of the clerk, `47241` and `68811` - blocker: open-codes; read as `67241` and `68841`

## Transcription doubts

The checks are the contributor's, on the scans of roll 854. The review of PR #3490 did not see the scans.

- `athen1915-01`, "88513" - read: `88513`; checked: image, repeat of the telegram, decode; figures exchanged for `88531` (*ist*)
- `athen1915-03`, "21438" - read: `21438`; checked: image, repeat of the figures, decode; figures exchanged for `21348` (*sofort*)
- `athen1915-02`, "qewysuor" - read: `qewysuor`; checked: image, decode; gives *piraes*, a letter is missing
- `athen1915-02`, "qehsytcz" - read: `qehsytcz`; checked: image, decode; gives *kringb*
- `athen1915-03`, "gehekf" - read: `gehekf`; checked: image, repeat on f. 448 (`qehekf`), decode; gives *kohl*
- figures 3 and 8 on the tape (ff. 438, 439, 447) - read: as in `athen1915_messages.tsv`; checked: image, decode; the two look alike

## Notes on the open groups

- **Published-table sync & provenance check (25 December 2026):** Checking `ww1ciphers.com/chapter/satzbuch-mackensen` and all 90 Mackensen message pages on that site (72 non-Roll-854 across Early Variant, Bukarest/Konstantinopel, Konstantinopel–von Lossow, Sofia, Athens Rolls 694/695, and Galatz; plus 18 Roll 854) shows that **37 of the 38** previously unpublished Part 1 lines (`41` occurrences) are now in the published chapter table (including `21213 = b138-12 Ausdehnung` and `54868 = b682-48 albanisch`, and Table 3 now maps `Bukarest 414 = Athens 416 / Galatz 414`, `Athens 685 = Bukarest 682`, and `Athens 688 = Bukarest 683`, while `Athens 533 = Bukarest 538` remains outside Table 3). None of those 37 Part 1 entries occurs in any non-Roll-854 telegram on `ww1ciphers.com`; all 37 rest on Roll 854 telegrams added in December 2026 and are therefore not independent checks.
- **1 remaining unpublished Mackensen line in Part 1** (`1/367` tokens, `0.3%`): **`56284` (`b844-62`, between `Salonik` and `Saß-`) + `15308` (`drop last 3 letters`)** in `athen1915-05` before `, Symi und Budrum besetzt?` remains absent from the published chapter table (the site's `f.488` page proposes `Samos` with a footnote that the three dropped letters are unexplained).
- **Unattested involution letters:** Ciphertext letters `v` and `x` do not occur in these five telegrams (`j -> v` is verified `4x` in ink; `v -> j` and `x`'s partner remain unattested).

## Escalation

- [x] siblings - the Athens telegrams of rolls 694 and 695 are published and were used for the book
- [x] clear-pages - the cover slips next to the telegrams were checked, no draft
- [x] known-keys - the published Mackensen Satzbuch
- [x] print - none found
- [x] key-rebuild - two pages and two letter pairs added
- [x] retry - every open line placed between its neighbours

## Review of PR #3490 (24 December 2026)

The letter key was found from the scans of roll 854 before the contributor knew the published table (statement in issue #3427). The review compared all 151 published word values of the key file with the page of the book: all agree. It did not see the scans. `decryption.txt`, `reading_de.md` and `translation_en.md` are made from the script and from `reading.md`.

## Review of PR #3548 (24 December 2026)

The seven telegrams of part 2 were read twice, separately, on the same day. The reading here is that of Vincent Johansson (PR #3548, 14:31 UTC, the first one published). Brice Dudout published another one in PR #3561 at 15:52 UTC; the text says that it was finished before PR #3548 was open. The two have the same 287 groups, after a correction on f. 443 (`78084`, *Schweiz*). They use the same published book, so the agreement checks the copying and not the values. The review added `decryption_part2.txt`, `reading_de_part2.md` and `translation_en_part2.md`, taken from the contributor's files. It did not see the scans.

## Review of PR #3707 (25 December 2026)

The six telegrams of part 3 are also on The WWI Cipher Repository since 24 December 2026, as the contributor states; part 3 is counted as a second, separate reading. The review ran the script and the verifier (both correct). It counts `65414` as a hole, so 212 of 219 groups. It did not see the scans or the pages of the repository. It added `decryption_part3.txt`, `reading_de_part3.md` and `translation_en_part3.md`, taken from the contributor's files.

## Sources & Attribution

- National Archives and Records Administration (NARA), RG 242, Microfilm Publication T1022, Roll 854 (NAID `336609854`), frames `310–312`, `438–439`, `447–448`, `475`, and `488`.
- George Lasry, *The WWI Cipher Repository*:
  - [The Yellow "Mackensen" Satzbuch](https://ww1ciphers.com/chapter/satzbuch-mackensen)
  - [Spelling names and words with letters](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups)
  - [SB Punkt 25742 (Athen) — published Rolls 694/695 messages](https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen)
- AI assistance credit: **Google Gemini (via Google Antigravity)**.
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).
- **Use of the code book values:** George Lasry agreed on 26 December 2026 (PR #4042) that the values used in these telegrams stay in this folder, with name and link: George Lasry, https://www.ww1ciphers.com/chapter/satzbuch-mackensen. The MIT License does not cover them.

## Part 2 Extension (`athen1915-06` through `athen1915-12`)

- **Part 2 files:** `NOTES_part2.md`, `reading_part2.md`, `athen1915_part2_messages.tsv`, `athen1915_part2_key_attested.tsv`, `athen1915_part2_involution_key.tsv`, `athen1915_part2_verified.json`, `replay_athen1915_part2.py`, and `verify_athen1915_part2.py` decode the remaining seven catalogued Roll 854 frames (`ff. 280-281, 410, 443-445, 457, 477, 521, 539`; `281/287` = `97.9%` exact ciphered groups after syncing 19 newly published lines / 20 occurrences — 18 resting on Roll 854 only and `26960 = Zukunft` independently attested from Galatz — plus `67427 = gesandt(e)` updated from `genutzt`, attested from Galatz).
- **Part 1 erratum applied above:** `athen1915-02` (`f.438/439`) tables (`athen1915_messages.tsv`, `athen1915_key_attested.tsv`, `athen1915_verified.json`) have been updated directly from `80753/86553/88453` (`a538=b538`) to `30753/36553/38453` (`a533=b538`), and `verify_athen1915.py` passes cleanly.

## Part 3 Extension (`athen1915-13` through `athen1915-18`)

- **Part 3 files:** `NOTES_part3.md`, `reading_part3.md`, `athen1915_part3_messages.tsv`, `athen1915_part3_key_attested.tsv`, `athen1915_part3_involution_key.tsv`, `athen1915_part3_verified.json`, `replay_athen1915_part3.py`, and `verify_athen1915_part3.py` decode the six remaining Roll 854 Athens Mackensen frames (`ff. 450, 482, 520, 542, 549, 551`; `213/219` = `97.3%` exact ciphered groups: five read in full at `100.0%` and `athen1915-14` read in part at `91.0%`), completing all 18 Roll 854 Athens telegrams (`athen1915-01` through `athen1915-18`).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Nachrichtenoffizier Berlin of the Army High Command to Military attaché, German legation, Athen, 14 January 1916](https://www.ww1ciphers.com/m/8684) (his count: 14 of 14). State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).
