# Telegram 00304 (1 January 1915): plates of 30 Nov - 1 Dec 2026 (Brice Dudout, with Claude Opus 5.5 agents)

These five pages were all read by Brice Dudout on images of JACAR B03050087500 (0160, 0161). No image or crop is
committed. Each rule was hashed before its page was built. The rules are in French and given verbatim, so that the
hashes check (`SHA256SUMS`). The scoring is in `RESULTAT-3011-0112.md`, a French working record kept as written. The key
(`decipher.py`) and the condenser table (`targets/laisaosang1915`) are **unchanged**.

| page | kind | controls | how it is used | mention (to keep wherever the result is used) |
|---|---|---|---|---|
| 150a (`REGLE-SELECTION-3011.md`, answers `reponses-rosamonde-grande-3011.json`) | blind, letter by letter, shapes of the same hand | **11/12** | integrated **after the threshold was lowered** from 12/12 to 11/12 by the reader once he had seen the answers | "contrôles 11/12 ; seuil abaissé après coup par le relecteur (Brice Dudout)" |
| 150b (same rule, `-b.json`) | blind, letter by letter | 9/9 | 9 Mar, 25 Feb, 7 Jul 1915 only (not 00304) | "q lu par le relecteur hors des options proposées (avenant post-hoc 30/11)" |
| mots-0112 (`REGLE-MOTS-0112.md`) | free transcription of whole groups by the reader | none | at most probable, never sure | "lecture du relecteur (transcription libre)" |
| elim-0112 (`REGLE-ELIM-0112.md`) | **not blind**: the expected reading was shown; possible / impossible | 3 traps, all rejected | "impossible" sends a word down; "possible" keeps it probable, never promotes | "page non aveugle, attendu affiché ; pièges 3/3 rejetés" |
| l6-0112 (`REGLE-L6-0112.md`) | blind, letter by letter | **3/3** (C02 right but hesitant a/o) | only page that makes characters of line 6 sure | "planche aveugle, contrôles 3/3 (C02 hésitant a/o)" |

The pages do not add up: each one is judged under its own rule. The reader is the contributor, so he is not
independent. These are targeted letters or whole groups, not a sample of signs, so there is no `sign_check` record.

## Effect on 00304 (sure / probable / supplied / unread)

| | before (PRs #1104, #1105) | after (1 Dec 2026) |
|---|---|---|
| sheet 1 (40 codes, Chinese) | 25 / 6 / 0 / 9 | **33 / 6 / 1 / 0** |
| sheet 2 (18 cipher words) | 3 / 9 / 4 / 2 | **8 / 4 / 5 / 1** |
| sheet 3 (6 cipher words) | 2 / 3 / 1 / 0 | **2 / 2 / 2 / 0** |
| whole telegram (64 units) | 30 / 18 / 5 / 11 | **43 / 12 / 8 / 1** (sure 0.67; sure + probable 0.86) |

The telegram stays **read in part** (under 95%). It is the state published on the Wenmi page on 1 Dec 2026
(https://bdudout.github.io/wenmi/en/rosamonde1914.html).

Main changes:
- **Sheet 1, line 6.** Our transcription had read 11 signs in G14 (`nabelenkaku`), which broke the alignment. Brice
  read 10 signs, so phase 0 holds to the end. With l6-0112, 兄 同 來 宋 and 迫 are sure (迫 is fragile: u/n/w). 設 stays
  probable and is contradicted: one letter was read e, which gives 計. 法 is supplied from the sense (設法): u was read
  three times, which gives 洱, a character with no sense here. 下 and 電 stay probable.
- **Sheet 1, other codes.** 願 and 救 are sure (150a). 女 of the opening is sure but fragile (u). 之 and 妹 stay
  probable: the letter was read x in free reading and r on 150a.
- **Sheet 2.** bearer, cable and marry are now sure but fragile (u/n/w, the class of the missed control). mother, one,
  take and "see" are sure; for "see" the group has 11 signs, and that reserve is kept. "Chu" is read in G3; the rest of
  G3 is unread. G1 is now {go with the} (b read in free reading), against the earlier yo[u]. G18 is "you [o]ver to"
  (supplied). G11 is [don't like]: j was read, which gives "dontlife".
- **Sheet 3.** G5 is "me [result] of": l was read, which gives "meresuttof".

`groups-00304-0112.tsv` lists every group whose reading changed, with the letters read and the page that decided them.
