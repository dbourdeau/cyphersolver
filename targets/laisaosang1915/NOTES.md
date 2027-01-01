# “Laisaosang” table: 4 telegrams, 28 June 1914 - 2 February 1915

Status: no write-up (contributed by Brice Dudout and published on his Wenmi site; listed with a link to this folder in the "Brice Dudout's tables" section of docs/sunintercepts.html, decided 27 Oct 2026)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Wenmi, https://bdudout.github.io/wenmi/ ; repository https://github.com/bdudout/wenmi, CC BY 4.0), with Claude Opus 5.5 agents. Published on the Wenmi site (telegrams page, system "“Laisaosang” table"):
https://bdudout.github.io/wenmi/en/telegrams.html . Already reported to this repository by email (11-23 Oct 2026) and
listed in `../sunyatsen/y1916/NOTES.md` ("Brice Dudout's wider corpus ... Not checked here"); this PR sends the full
texts required by CONTRIBUTING.md.

## The documents

Copies made by the Communications Bureau of the Ministry of Communications for the Foreign Ministry (Gaimushō
1.6.1.4-2-1-2, 特定人ノ発受郵便物取調), JACAR. The copies carry no decipherment.

- 0104a | 28 June 1914 | Tokyo Aoicho → Laisao Sung, 70 Broadway Terrace, Shanghai ; signé 頭山満 | JACAR B03050087400, PDF page 45
- 0182 | 31 January 1915 | Tokyo (頭山滿) → “Laisaosang”, Shanghai | JACAR B03050087600, PDF page 20 | sent 6 pm
- 0185 | February 1915 | Tokyo (頭山滿) → “Laisaosang”, Shanghai | JACAR B03050087600, PDF page 23 | sent 6 pm
- 0186 | 2 February 1915 | Shanghai → “Rosamonde”, Tokyo | JACAR B03050087600, PDF page 24 | sent 3.42 pm

## System

Tokyo (in the name of Tōyama Mitsuru) → “Laisaosang”, Shanghai, and Shanghai → “Rosamonde”, January–February 1915. Table recovered in October 2026. Also attested on 28 June 1914.

Key file: `key.tsv` (full table). Each pair of syllables (four letters) gives one
four-digit standard telegraph code (電報新編), with no additive.

## Reading

76 of 77 codes give a character. `transcription.txt` (letters by code), `decryption.txt` (code by code,
with status and emendations), `reading.md` (Chinese text, doubtful codes in {braces}), `translation.md` (English).
Doubtful letters were re-read on the scans by Brice Dudout in blind panels before publication.

## Proposed re-reads (issue #2186, Jason Yao, 14 Dec 2026)

Jason Yao (`yao`, GitHub y22t19053) listed rows of this target in issue #2186 (14 Dec 2026), re-read on the JACAR scans, with the old and new letters of each; the list for this target is `proposed_rereads_issue2186.tsv`. 16 rows: 2 letter changes (0182 #23 zaji -> zaju; 0186 #19 joru -> jolu) are applied in `transcription.txt` and `decryption.txt` and kept `douteux`; 4 rows change only the status (not changed in the files). 10 rows are not upgrades: in 0182 #22 and 00304f1 #4, 5, 9, 36, 37, 38, 39, 40 the old status is `illisible` and in 00304f1 #33 it is `sans sens`, so they are new readings of windows that were unreadable. In 00304f1 five of them re-cut the letter string by one place (apol -> poli, icob -> copu, ubik -> biko, oroh -> rohe, epur -> puri), a new transcription of nine groups of one telegram, supported by one crop in the issue (not seen here). They are not applied; they are listed in the TSV as a re-read to be made on the scan. If a second reader confirms the whole list, 00304f1 would read 40/40 instead of 27/40 and the target 108 of 117 (92.3%), still under 95%; 0186 (17/20) stays under the floor. The sure count does not move (92 of 117). Nothing counts as sure here: a second reader has to check the scans, and the issue gives a JACAR coordinate for each row, not a crop for each.

## Remaining gaps
- Issue #2186: ten proposed re-reads of illisible windows (0182 #22; 00304f1 #4, 5, 9, 33, 36-40) and two applied letter changes held as douteux until a second reader has checked the scans - blocker: workable

- Codes marked doubtful (status "douteux") or unread ([?]) in `decryption.txt` / `reading.md` - blocker: illegible (copying and transmission confusions on the Japanese copies).
- 00304 sheet 1, after 4 Dec 2026: 7 of 40 codes (之 妹, 秘, 設, 法, 下, 電) - blocker: illegible; u/n/w and a/o are not reliably told apart in this copyist's hand, and no image is committed here for a second reader.

## Read share with sure codes only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): sure only; a probable, inferred or unread unit is a hole. A Chinese telegram is wholly in cipher, and its unit here is the code: one four-figure code is one character, so
the share is counted in codes, not words (a word is one or two characters; no word count is made). Counted from the
status column of `decryption.txt`: `ok` and `confirmé:…` are sure; `douteux` (doubtful, the `{x}` of `reading.md`) and
`illisible` are holes.

| telegram | codes | sure | share | holes | state |
|---|---|---|---|---|---|
| 0104a | 20 | 19 | 0.950 | 1 douteux | read |
| 0182 | 32 | 28 | 0.875 | 3 douteux, 1 illisible | read in part |
| 0185 | 5 | 4 | 0.800 | 1 douteux | read (floor) |
| 0186 | 20 | 16 | 0.800 | 4 douteux | read in part |

**67 of 77 codes sure (87.0%)**; 3 of 4 telegrams under the bar, so the target goes **read -> read
in part**. Before, the doubtful codes were counted as read. Many telegrams are short: one doubtful code puts a
telegram of under 20 codes below 95%. The codes marked `douteux` are counted as they stand; none was re-read on the
scans for this count. Counted by a script on
`decryption.txt`; `v10_relabel.py` does not measure Chinese readings.

## Floor for short texts (19 Nov 2026)

README rule of 19 Nov 2026 (owner's decision): a document of fewer than 40 cipher words is read when its holes are at most 5% of its cipher words or at most 2 words, whichever allows more; never for 40 words or more; for Chinese telegraphic codes one code is one word. Applied to the counts of 18 Nov above, nothing recounted, for the documents under 95%:

- 0185: 5 codes, 1 hole -> **read** (floor used)
- 0182: 32 codes, 4 holes -> stays read in part (more than 2 holes)
- 0186: 20 codes, 4 holes -> stays read in part (more than 2 holes)

The class stays **read in part**.

## Telegram 00304, sheet 1: Tokyo → “Chu”, 1 January 1915 (added 30 Nov 2026)

Contributed by Brice Dudout (with Claude Opus 5.5 agents). Lecture lettre par lettre, Brice Dudout, planches 145/145b
(rosamonde-f1). No JACAR image or crop is committed; the shelfmark is cited.

### The document

JACAR **B03050087500** (same series, 1.6.1.4-2-1-2, 特定人ノ発受郵便物取調, July 1914 - January 1915), PDF page 49,
image 0160. The image holds two forms side by side. The right-hand one is Tokyo form no. **00304**, dated 1 January 1915,
sent 0.35 pm, word count "60/49", addressed "Chu, 70 Broadway East, Shanghai" (most probably Zhu Zhuowen, Sun's relay in
Shanghai), in Tōyama Mitsuru's name (頭山滿). It carries fifteen cipher words of syllables and, in clear between the
second and third, "miss rosamonde soong". The left-hand form (numbered "2") and the form of image 0161 (numbered "3") are
in the English Rosamonde cipher; that they continue telegram 00304 is our finding of 29 Nov 2026 (order and numbering of
the sheets, signature, system, continuity of the English text, word count) and is sent with `targets/rosamonde1915`
(separate pull request). This sheet is read here with the “Laisaosang” table, which was **not changed**.

Files: the `00304f1` block of `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`
(`outcome.texts` entry with `reading_section`).

### Transcription

Two passes by a Claude Opus 5.5 agent (A: thirds of lines enlarged, then word crops; B: half-page read straight
through), same reader, same session: 9 of 15 cipher words identical, every difference on a letter already flagged.
Exposure declared: an exploratory working reading of 29 Nov 2026 and the 15 Oct 2026 reading of this sheet had been
read before; neither was opened during the passes, and nothing was decoded before both passes were written.
Transcribed words (letters settled by plate 145b in capitals here only): rohepoju**P**o dobiscapoli [clear: miss
rosamonde soong] vasanayopo **Q**ijnga**Q**olu **Q**uvabovuru menacubore gahobiricu **R**efoyacomo pojuropoge
saju**F**abiko purigopero herokukeju cobi**B**etofo nabelenkaku ioeicobubi korohepuri.

Doubtful letters (G = cipher word, r = rank):
- G1 r9 p/k - read p (plate 145b); k on plate 145: unstable, see below
- G1 r7 j/y - read j (pass A); y in pass B; the opening 女 stays probable
- G2 r5 s (`dobiscapoli`, 11 letters, "sc" not a syllable) - read as written; 之 妹 of the opening only if "sc" is a cursive x (`dobixapoli`): probable
- G4 r1 g/q, G4 r7 g/q, G5 r1 g/q - read q (plate 145b; g/q is a Morse confusion, `--.` / `--.-`)
- G4 r4 n/u - read n (both passes); `jnga` is not two syllables: unread. Brice Dudout sees r5 as q (remark on 145b); no effect, `jnqa` is no syllable pair either, and nothing is restored (the sense asks for 逼/迫)
- G5 r9 r/v - read r; 願 probable
- G7 r2 a/o - read a (`gaho` 救); o gives 凊, no sense; on plate 145 Brice saw o (a failed control): 救 probable
- G8 r1 s/r - read r (plate 145b): 請
- G8 r4 o/a, G9 r3 j/y, G9 r4 u/m, G10 r6 a/o - first option kept (both passes or pass A); the other options give 撼 (faya), 妓 (poyu), 奸 (pomu), 迓 (jufo), none of which builds the sentence; not put to a plate, and the windows are counted sure as transcribed
- G10 r5 f/l - read f (plate 145b): 送 confirmed
- G13 r5 b/l/h - read b (plate 145b): 見
- G14 `nabelenkaku`, letters 7-11, 11 letters - the alignment breaks here; six windows unread

### Out-of-sample test (preregistered)

Question: does the table read this sheet better than chance? The table was recovered on 15 Oct 2026 from
B03050087600 p. 20 (0182) and confirmed on 0185, 0186 and 0104a; this sheet was transcribed only on the evening of
15 Oct and was never in a search input. Preregistration written and hashed before any measure (sha256
b0aa2e15ba445e0d54549f49bbc444b92f255ff50374daf943ad8a6e26a4bcb6). Stream: the transcription after the clear words,
first option of every doubt, before the plates, no correction. Statistic: mean Chinese LM3 score per four-letter window
(invalid window or empty code -8), max over phases 0 and 2, the same for every table.

| test | real table | 10,000 permutations of its 100 values | 2,000 tables of the condenser family |
|---|---|---|---|
| T1, all 34-35 windows | 1.72 | -1.48 +/- 0.40 (max -0.01), rank 1 of 10,001 | -1.45 +/- 0.41 (max -0.04), rank 1 of 2,001 |
| T1, share of characters in the 1,000 most frequent | 60% | 10% +/- 4% (max 31%), rank 1 | rank 1 |
| T2, 16 windows of words not used to pick the table | -1.70 | -3.28 +/- 0.48, rank 9 (p = 0.0009) | -3.26 +/- 0.48, rank 2 (p = 0.001) |

Reservation, hence T2: an exploratory session of 29 Nov picked this table (12 tables x 2 phases) on these same words.
Among the project's 12 Wenmi tables the next best scores -0.84. Both criteria met (T1 p < 0.01, T2 p < 0.05).

### Blind letter-by-letter plates (Brice Dudout)

- **Plate 145** (rosamonde-f1-2911): 7 targets, 3 hidden controls, rule hashed before the vignettes (sha256
  dfdb5fb4cea5bf4fcf814b6939af13c77d1da77c62eb0363680e50b33d1e42a0). Controls 2/3 (an a of `gahobiricu` seen as o):
  **nothing integrated**. Six of seven answers went the way of the reading (q q q r b f); G1 r9 was answered k.
- **Plate 145b** (rosamonde-f1-b-2911): same targets, boxes and options; a/o examples taken only from the clear
  "rosamonde soong" (letters known without any table); new controls (o and k of `herokukeju`, a of `vasanayopo`); rule
  hashed before the vignettes (sha256 621512cf52330fe300c10311bc6a8273adc8bf0948eb10350e13f6d6c62f846b). Controls
  **3/3**. Answers: q, q, q, r, p, b, f, so 姊 嫁 非 請 士 見 become sure and 送 is confirmed. Answers of 145 are not added.
- One letter framed per question, neighbours blurred, options are letter forms of the same hand with no letter or value
  shown. The plates were built and scored by Claude Opus 5.5 agents. Seven targets, under the 8 a `sign_check` record
  needs (README, 19 Nov 2026): recorded here and as a solution step only.
- **士 is unstable**: G1 r9 was answered k on 145 (`kodo` 吳) and p on 145b (`podo` 士). By 145b's rule it counts as
  sure; the opening 宋{女}士{之}{妹} ("{the younger sister of Miss} Soong") should be put to a plate again before it is quoted.
- a and o are hardly told apart by this copyist (two plates on the two halves of this page failed a control on a/o);
  no a/o question decides a character here.

### Reading and count

> 宋{女}士{之}{妹}　miss rosamonde soong　爲母姊[?]嫁非所{願}，求我{救}。今請兄令女子{秘}送下電到宋家，約他見。[?]×8

"{The younger sister of Miss} Soong, miss Rosamonde Soong. Her mother and elder sister [...] her to marry a man she does
not {wish} to marry; she asks me to {rescue} her. Now I beg you, brother, to have your daughter {secretly} carry the
telegram below to the Soong house and arrange a meeting with her. [...]"

Unit = one code window (one character). 40 windows: **25 sure** (宋 士 · 爲 母 姊 嫁 非 所 求 我 今 請 兄 令 女 子 送 下 電 到
宋 家 約 他 見), **6 probable** (女 之 妹 of the opening, 願, 救, 秘), **9 unread** (`jnga`; 儷 and 觱, rare codes with no
sense, status "sans sens"; six windows of line 6, counted from the transcription where the alignment is broken, an
estimate). 25/40 = **0.625**, read in part (40 codes or more: the short-text floor does not apply). Statuses in this
block of `decryption.txt`: ok = sure; douteux = {x}; illisible = window that is not two syllables of the table; sans
sens = a code that gives a rare character with no sense, left unread. The trailing "i" after the last window is left over.

The whole target: 92 of 117 codes sure (0.786); class unchanged, read in part.

Cross-checks, without forcing: "送下電到宋家" ("carry the telegram below to the Soong house") describes sheets 2-3,
the English cipher addressed to Miss Soong, sent with the Chinese for the relay; sheet 2 says in English that her
mother and sister are forcing her to marry one whom she does not like, and that "him" is asked to plan with her; sheet
3 ends "See him now". {姊} could be Ailing; not established.

### Remaining gaps (this sheet)

- `jnga` (G4 r3-r6), 儷 觱, six windows of line 6 - blocker: illegible (copying or transmission errors; non-syllable
  windows and an 11-letter word break the four-letter alignment)
- 女 之 妹 of the opening, 願, 救, 秘 - blocker: illegible (doubtful letters j/y, "sc", r/v, a/o; 秘 is a rare code)

### Update 4 Dec 2026: plates of 30 Nov - 1 Dec 2026

Brice Dudout read five more pages on this sheet and sheets 2-3 (rules, answers and scoring in
`targets/rosamonde1915/dudout/00304/plates-3011-0112/`, README there; the table is unchanged). On this sheet: plate
150a (blind, letter by letter; **contrôles 11/12 ; seuil abaissé après coup par le relecteur (Brice Dudout)**) makes
女 (fragile u), 願 and 救 sure. A free reading of line 6 (mots-0112, **lecture du relecteur (transcription libre)**)
counts 10 signs, not 11, in G14 (`cobibetofo yabebupaku jocicopubi kohohepuri`), so the alignment holds to the end of
the line. Plate l6-0112 (**planche aveugle, contrôles 3/3 (C02 hésitant a/o)**) makes 兄 同 來 宋 迫 sure (迫 fragile u).
設 stays probable and contradicted (one letter read e, which gives 計); 法 is supplied from the sense (設法), the letters
read (u three times, including elim-0112, **page non aveugle, attendu affiché ; pièges 3/3 rejetés**) give 洱; 下 and 電
stay probable.

Reading: 宋女*士{之}{妹} miss rosamonde soong 爲母姊迫*嫁非所願，求我救。今請兄令女子{秘}送下電到宋家，約他見。兄{設}[法]同來。{下}宋{電}。
Count: **33 sure / 6 probable / 1 supplied / 0 unread of 40** (0.825 sure; was 25 / 6 / 0 / 9). Still read in part.
The section above is the state of 30 Nov 2026 and is kept as filed.

## Escalation
- [x] siblings: the other telegrams of the table (0182, 0185, 0186) and the English sheets 2-3 of the same telegram (targets/rosamonde1915) were read with the same key
- [n/a] clear-pages: the copies carry no translation or decipherment to compare
- [n/a] known-keys: the table is the only key of this family
- [x] print: contributor's search of the printed literature on the Soong telegrams found no print of these forms (see targets/rosamonde1915/NOTES.md)
- [n/a] key-rebuild: the table is unchanged and decodes the sure codes; the open codes fail on copying, not on the key
- [x] retry: five further pages on 30 Nov - 1 Dec 2026 (PR #1258); line 6 is now read to the end
