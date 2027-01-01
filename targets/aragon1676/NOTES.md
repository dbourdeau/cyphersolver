# aragon1676: Cardinal Pascual de Aragón to his brother Pedro de Aragón (BNE Mss/2043), system S1, p. 0496

Status: read in part, open avenues (2698 of 2898 words, 93.1%, with the clear copies of the time of papers 1 to 5; 2595, 89.5%, by the key alone; six rounds and a recount. 30 Dec 2026, Brice Dudout, recount; see "Papers 1 to 5 counted with their clear copies". 30 Dec 2026, Carlos Ortega: the twelve letters after a second copy of their signs, 1291 of 1472 words, and f. 660r, 97 of 100; see "Twelve letters". 27 Dec 2026, second copy of the signs of Carlos Ortega's papers 5 and 6: ff. 72-73, 289 of 330 words, and f. 660r, 91 of 100; see "Papers 5 and 6, a second copy". 27 Dec 2026, Carlos Ortega: these two papers read, 277 of 330 and about 82 of 101; see "Two more papers". 26 Dec 2026, Carlos Ortega: a fuller key, 0.989 on a page set aside, and four papers of ff. 28-52, 836 of 901 words = 92.8%; see "Four papers of about 1675". 5 Nov 2026, Brice Dudout, p. 0496; 82 of 95 words = 86% without restorations; key partial by our protocol, 0.742 on a single held-out page; the page carries a contemporary margin decipherment).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

30 December 2026: papers 2, 3, 4 and 5 set to read by the rule of issue #4889 (words given by a clear copy of the same message count). Paper 1, paper 6 and letter 17 were read already; the other eleven letters and p. 0496 stay read in part.

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents. Not in the catalogue; first reported in issue #254
(new lead "BNE Mss/2043"). No DECODE record found, nothing at Cryptiana (Tomokiyo), no edition found.

## Document

Madrid, Biblioteca Nacional de España, Mss/2043 (olim G. 85; BNE Digital, BDH bdh0000042925): letters of Cardinal Pascual
de Aragón (archbishop of Toledo) to his brother Pedro Antonio de Aragón ("D. Pedro mi S.r"), 1675-1677. The volume belongs
to the Aragón / Villahermosa papers. About 90-110 pieces are in one mixed syllabic cipher, called **S1** here. Several carry
a contemporary decipherment in the margin, and a separate gathering "Descifrado de las cartas…" (about f. 353) holds clear
copies of about fifty letters.

This target is **one page**: PDF view 0496, left and right pages (about f. 493). It has 20 cipher lines (273 signs) and a
contemporary decipherment in the margin. The date is not on the part transcribed; the content (suspension of arms, Sicily,
Carpio, Medina, Oropesa) points to 1676-1677. View numbers are image ranks in the PDF, not folios (folio ≈ view - 3).

Citation of images: "BNE Mss/2043, BNE Digital". Contributor's folder: no image included. The site write-up (5 Nov 2026)
adds one crop of the left page (cipher lines 1-6 with their margin), taken from the BNE Digital viewer (BDH bdh0000042925,
view 496), credited to the BNE.

## System S1 and key (`key.tsv`)

A syllabic cipher with mixed signs:

- numbers of 1-2 digits for letters and syllables (13 e, 16 a, 15 y, 18 z, 12 g, 25 que, 22 se, 21 pa, 26-30 sa…su,
  31-35 ma…mu, 36-40 ta…tu, 28 si, 23 pi, 6 p, 10 i, 20 c);
- letter-shaped signs read with a shifted consonant (te = de, ga = la, po/go = no, pa = na, ca = ua, ce = ue, to = do);
- simple signs: a = n, + = s, x = r, ø = o, a+ = l, r = u, ue = h, ) = d;
- a few 3-digit numbers, some nulls (916, 296, 316, 331), and 281 = V.E.

The key is CLE_C08c, the last of a series (see `validation.txt`). It was learned by EM alignment on 14 cipher/clear pairs
of the same volume (the margins of views 0138-0139 and 0484-0485, and ten letters of views 0318-0355 paired with the
"Descifrado" gathering), and frozen by SHA-256 before p. 0496 was opened. **It is partial by our protocol**: it clears the
shuffled-key controls by the required margin but stays under our absolute threshold of 0.85.

Sign readings settled by Brice Dudout on blind shape plates (the shape seen was chosen, without values or words shown):
the three forms of the 6/10/20 family (crozier 20 = c, compact 10 = i, round 6 = p); the "U"-shaped tracing,
first transcribed as two signs 24b and 31b, is one sign and the same as the existing **21** (= pa); one occurrence on
view 0344 left, line 3, is **28** (= si). Ligature rules: "lo" = 10 (1 tied to 0), "2)" = 22; tied numbers are not one sign.

## Files

| file | content |
|---|---|
| `transcription.txt` | cipher of p. 0496, left (6 lines) and right (14 lines), 273 tokens |
| `margin_clear.txt` | the contemporary margin decipherment facing those lines (95 words) |
| `decryption.txt` | line by line, token = value, then the decoded letters, no correction |
| `reading.md` | the reading in Spanish, restored and corrected letters marked, word count |
| `translation.md` | English translation |
| `key.tsv` | the key CLE_C08c with the source of each value |
| `validation.txt` | every measurement made on S1, and the two runs on p. 0496 |

## Validation

One held-out page, opened after the key was frozen, cipher hashed before its margin was read. Character score (longest
common subsequence with the margin clear, head cut t ≤ 40) against the best of 200 shuffled keys.

- **Official result (run 2): 0.742 against 0.422 (margin +0.320): PARTIAL.** M5 0.281 against 0.186.
- Run 1 gave 0.392 against 0.344 (FAILED). It was spoilt by an input-format error: the measuring script skipped "#" note
  lines in the cipher file but not in the clear file, and the clear file began with 7 note lines, which were scored as
  clear. Run 2 was agreed before it was launched, declared as the official result with no third run, and changed only
  those 7 lines (checked by diff). Both runs are in `validation.txt`.
- An earlier key (CLE_C06) measured once on p. 0504 left gave 0.778 against 0.424: PARTIAL as well.

## Reading (`reading.md`)

95 words of the margin: 41 certain, 41 probable, 13 restored = 86% without restorations, so **read in part** by Daniel's
95% rule. The cipher corrects the margin in three places: "burgo" → **juzgo**, "mel ar" → **Melgar**, "tado" → **estado**.
At line 13 of the right page the decryption has "ualenzuela" where the margin has "valencia" (see `translation.md`: maybe
Fernando de Valenzuela; a hypothesis, not counted).

Gist: on the suspension of arms by which "lo de Sicilia" would be put in the Pope's hands; the resolution of Carpio; the
orders to Your Excellency "as they stand" at Melgar; what is clear is Medellín; the writer fears Medina, kept "in this
state" by discontent, and the conferences of Oropesa; Valencia (or Valenzuela) is "still very entrenched".

## Four papers of about 1675, and a fuller key (26 Dec 2026)

Contributed by Carlos Ortega (coforfe) with Claude Code, issue #4270, CC BY 4.0 (https://github.com/coforfe/cartas-aragon-1675).

Four papers wholly in cipher: ff. 28r-v and 52r-v, Cardinal Aragón to the Count of Medellín; ff. 30r-31v and 50r-51v, Medellín to the cardinal. 164 lines, 2,604 signs. Issue #254 had listed ff. 28, 50 and 52 as papers with no decipherment. They have one: clear copies of the time stand on ff. 29r, 32r-v, 48r and 49r. The contributor found them after reading the cipher.

| paper | folios | clear copy | words from the key alone | agreement with the copy |
|---|---|---|---|---|
| 1 | 28r-v | 29r | 148 of 155 (95.5%) | 0.97 |
| 2 | 30r-31v | 32r-v | 300 of 326 (92.0%) | 0.96 |
| 3 | 50r-51v | 48r | 243 of 263 (92.4%) | 0.95 |
| 4 | 52r-v | 49r | 145 of 157 (92.4%) | 0.96 |

A word completed from the clear copy, put right, or read with the second value of `cu` is a hole in this count.

- **Key** (`medellin_key.tsv`): made from one letter with its margin decipherment (image 138, ff. 135v-136r). About 45 values of this folder had been seen before, so it is not fully independent.
- **Test**: image 139 (`medellin_test_139.tsv`, 248 signs), set aside. The review repeated it: 0.989 agreement with the margin; best of 200 shuffled tables 0.325.
- **Same system as `key.tsv`, other names for the signs.** 13 there is 19 here (*e*), 22 is 27 (*se*), 25 is 45 (*que*), `x` is `oo`, `ø` is `o-`, `ue` is `cu`, `)` is 7, `ga ge gi` is `ya ye yi` (*la le li*), `pa pe pi pu` is `ga ge gi gu` (*na ne ni nu*). The pairs are matched by value. In this hand the 7 looks like ")" and the 4 has a stroke at its foot, so 27, 37 and 24, 34 are easily misread (contributor). New here: 13 *b/v*, 22 *pe*, 25 *pu*, 9 *m*, 278 *V.Em.*, `ga~ go~` *ña ño*, `xe` cancels the sign before it.
- **Where the cipher differs from the copy** the contributor prefers the cipher (inferred): "[ni] él a mí" (left out in the copy), "el público" (copy "pueblo"), "Los demás nonbrados" (copy "no haura dos"), "de Flandes paradas" (copy "para").
- Not checked: the signs against the scan. No person has checked the signs or the reading.

Files: `medellin_transcription.txt`, `medellin_key.tsv`, `medellin_decode.py`, `medellin_decryption.txt`, `medellin_reading.md`, `medellin_translation.md`, `medellin_clear_copies.txt`, `medellin_test_139.tsv`.

## Two more papers, and p. 0496 again (27 Dec 2026)

Contributed by Carlos Ortega (coforfe) with Claude Code, issue #4392, CC BY 4.0. The key of `medellin_key.tsv` is used unchanged.

| paper | folios | clear copy | words from the key alone |
|---|---|---|---|
| 5 | 72r-73v (heading in cipher on 74v) | 75r-v; 75v not transcribed | 277 of 330 (83.9%) |
| 6 | 660r | none found | about 82 of 101 (81%) |

- **Paper 5**, Medellín to the cardinal. 1,190 of the 1,270 letters of the clear copy agree (0.937, contributor). Against the copies of papers 1-4 the figure is 0.20-0.30. The signs were copied before the copy was read. The faults are signs that look alike (12 and 19, 10 and *to*, 20 and *tu*) and a few skipped signs.
- The cipher has *sin sobrescrito ni nema* ("no address and no seal string"); the copy leaves out *ni nema*.
- **Paper 6** is headed in cipher "[de]l señor duque de Sogor[be] al cardenal mi señor". Who the duke was is not settled. In this hand *ga/ya, ge/ye, gi/yi* (na/la, ne/le, ni/li) are hard to tell apart; they were chosen by the sense and are marked ? in the transcription.
- `do` stands once (*forma*, f. 660r.7) and has no value in the table; *fo* follows from the row rule. 326 and 666 have no value.
- **P. 0496 (image 496)** transcribed again, with the clear column in view. Whole words from the key, counted by one script against the contributor's transcript of the margin: 63 of 99 with the new transcription, 45 of 99 with `decryption.txt`. This count is stricter than the 82 of 95 above, which has 41 "probable" words. The new one gives *Valenzuela* and *enuían* where the first was broken.
- Not checked: the signs against the scan. No person has checked the signs or the reading.

Files: `medellin_transcription_2.txt`, `medellin_decode_2.py`, `medellin_decryption_2.txt`, `medellin_reading_2.md`, `medellin_translation_2.md`, `medellin_clear_copy_f75r.txt`.

## Papers 5 and 6, a second copy of the signs (27 Dec 2026)

The key and the first reading of these papers are Carlos Ortega's (coforfe, issue #4392); this is a fuller reading with his key, unchanged. By AI agents for Brice Dudout.

A separate AI reader copied ff. 72r-74v and f. 660r by shape from enlarged strips, without having seen the first copy, the key, the reading or the clear copy. The two copies agree on 0.964 of the signs. Where they differ, the sign was settled on the enlarged image, by shape (`medellin_sign_changes_3.tsv`). The rule was written before the count (`medellin_criterion_3.md`): a letter lost in the fold, left out by the writer, supplied, or read from a sign that stays doubtful makes the word a hole, even where the clear copy gives it. The AI agent who settled the signs knew the first reading and the clear copy.

| paper | first reading | this count |
|---|---|---|
| 5, ff. 72r-73v | 277 of 330 (83.9%) | 289 of 330 (87.6%) |
| 6, f. 660r | about 82 of 101 (81%) | 91 of 100 (91.0%) |

The stricter rule also turns some words of the first count into holes (*generica*, *minutado*, *resoluciones*, *dije*, *y* twice, *con* on f. 73r). Against the clear copy the decode of paper 5 agrees on 0.958 of the letters; the best of 200 shuffled tables gives 0.191.

- **F. 660r, lines 3-11 now build sentences.** *Lo que puedo responder* (not *No … puedo*); *di quenta a V. Em.*; *añadiendo havía entendido el que V. Em. sería uno de los que fuesen a [ella]*. The letters *ya, yo* (la, lo) and *ga, go* (na, no) can be told apart on the image: the second pair has a closed bowl.
- **End of paper 5.** The clear copy ends on f. 75v with one line, *apartado de ser obligacion de Juramento* (`medellin_clear_copy_f75v.txt`). The cipher has *obligacon de juramento*. So *obligación de juramento*, not *obligado con juramento*.
- *Envio las copias*, *tuve*, *respondi*, *seis*, *haviendome*, *decirme*, *cartuja*, *quiera*, *gran*, *reconocer* now come from the signs; ff. 72v and 73v lose the ends of many lines in the fold.
- **Open:** on f. 660r the mark `xe` stands on the line after *ella*, *criados* and *dias*, not above a sign. It may be a stop there. The key makes it cancel the letter before, so the three words stay holes.
- Papers 1-4: a look at ff. 28r-v found the slips *hever* and *mater[i]a* on the paper as Carlos Ortega had them. Nothing is changed there.
- No person has checked the signs or the reading.

Files: `medellin_transcription_3.txt`, `medellin_copy_B_3.txt` (the blind copy as handed in), `medellin_sign_changes_3.tsv`, `medellin_decryption_3.txt`, `medellin_reading_3.md`, `medellin_translation_3.md`, `medellin_clear_copy_f75v.txt`, `medellin_criterion_3.md` and `medellin_criterion_3.sha256`, `medellin_count_3.py`.

## Papers 1 to 5 counted with their clear copies (30 Dec 2026)

Daniel Bourdeau decided in #4889 that a word also counts as read when it stands in a clear copy of the same message. Papers 1 to 5 have such copies, found and transcribed by Carlos Ortega (ff. 29r, 32r-v, 48r, 49r, 75r) and, for one line, by us (f. 75v). They follow the cipher word for word but for small changes (0.94-0.97 of the letters). `medellin_clear_count.py` counts a hole as read only if the copy has the same word there, between the nearest words that the key gives on both sides, and if the letters the cipher does give belong to that word. Every word is listed in `medellin_clear_words.tsv`.

| paper | words | by the key alone | with the clear copy | still open |
|---|---:|---:|---:|---|
| 1, ff. 28r-v | 155 | 148 (95.5%) | 155 (100%) | |
| 2, ff. 30r-31v | 326 | 300 (92.0%) | 325 (99.7%) | *las* (the copy has *desde seis*) |
| 3, ff. 50r-51v | 263 | 243 (92.4%) | 261 (99.2%) | *ni* (the copy leaves out *ni él a mí*); *porque* (two words, *por que*, in the copy) |
| 4, ff. 52r-v | 157 | 145 (92.4%) | 157 (100%) | |
| 5, ff. 72r-73v | 330 | 289 (87.6%) | 330 (100%) | |

- F. 660r (paper 6) has no clear copy: not recounted (97 of 100 after the second copy of its signs). P. 0496 is not recounted: six stretches of its cipher have no counterpart in the margin, and the margin itself is cut.
- The brackets and braces in the readings stay: they show what the key does not give. In most of these words the fold hides one or more letters.
- The rule was put into the script after the copies had been read. No image was opened and no sign, value or reading was changed. The reading reviews in `profile.json` were written before this count.
- In the whole folder, with the twelve letters below, this makes 2698 of 2898 words (93.1%); by the key alone 2595 (89.5%).

## Twelve letters of 1675-1677 (29 and 30 Dec 2026, issue #5195)

Sent by Carlos Ortega (coforfe), made with Claude Code, CC BY 4.0. Carlos Ortega went through the whole volume in the BNE viewer (images 1-687) and
counts 135 pieces with cipher: 33 with a decipherment of the time in the margin, 83 with a clear copy on another leaf, 6 in other ciphers,
and 13 with neither. These are the thirteen: f. 660r, which we had (paper 6), and the twelve letters below. The clear copies were matched by
their opening or their subject, not letter by letter. We did not check the survey.

| letter | folios | place and date | words | share | count of 29 Dec |
|---|---|---|---|---|---|
| 7 | ff. 79r-81r | Toledo, 28 December 1675 | 162 of 184 | 88.0% | 156 of 179 |
| 8 | ff. 169r-170v | Ventosilla, 1 February 1676 | 139 of 166 | 83.7% | 139 of 160 |
| 9 | ff. 171r-172r | Ventosilla, 5 (?) February 1676 | 141 of 163 | 86.5% | 138 of 157 |
| 10 | ff. 179r-180r | Toledo, 10 February 1676 | 54 of 67 | 80.6% | 53 of 65 |
| 11 | ff. 182r-183r | Toledo, 16 February 1676 | 142 of 162 | 87.7% | 122 of 158 |
| 12 | ff. 185r-186r | La Puente, 22 March 1676 | 65 of 81 | 80.2% | 62 of 76 |
| 13 | f. 587r-v | Aranjuez, March 1677 (day lost in the fold) | 41 of 44 | 93.2% | 40 of 44 |
| 14 | ff. 588r-589r | Aranjuez, 5 (?) March 1677 | 126 of 141 | 89.4% | 124 of 139 |
| 15 | ff. 614r-615r | Aranjuez, 22 (?) March 1677 | 117 of 133 | 88.0% | 112 of 131 |
| 16 | ff. 656r-657r | Villasequilla, 25 March 1677 | 148 of 167 | 88.6% | 138 of 163 |
| 17 | f. 675r-v | Toledo, 27 (?) March 1677 | 72 of 75 | 96.0% | 73 of 75 |
| 18 | f. 658r | undated; March 1677 (from its place in the volume) | 84 of 89 | 94.4% | 77 of 80 |
| all twelve | | | 1291 of 1472 | 87.7% | 1234 of 1427 |

All go from the cardinal to Don Pedro, but for letter 18, to the Duke of Segorbe. Files: `medellin_transcription_4.txt` (state of 30 Dec),
`medellin_copy_B_4.txt` (the second copies as sent), `medellin_sign_changes_4.tsv` (every change with its reason, in Spanish), `medellin_decode_4.py`
(writes `medellin_decryption_4.txt`), `medellin_reading_4.md` (the author's strict reading), `medellin_translation_4.md` (the author's English),
`medellin_count_4.py` (checks and counts; writes `medellin_words_4.tsv`, what the key gives beside each hole). `replay.py` replays the twelve letters and f. 660r.

**The second copy (30 Dec).** Three AI sessions copied the signs again from the viewer. By the author's account they saw neither the key, the reading nor the first copy.
They give the same sign in 4,035 of 4,228 places (95.4%). The readers without the key found `g` or `y` as the first copy did in 270 of 294 places; on ff. 182-183 only in 18 of 31, and there the choice still
leans on the sense. Another session, which knew the key, settled the differences at higher magnification.

- F. 656r had one more line, under the watermark of the viewer (656r.9): *tendra, pero en lo esterior*.
- Letter 11 now builds sentences: *no le vasta para traer una vida con menos zozobra*; the business of Valenzuela is *cosa ridicula*; *no se que fruto puede ser el que su muger
  govierne los vosques*; *la hija de don Luis Ponce*. On 29 Dec we had called it decoded, not read.
- 656v.10 *Toledo* (was *todo*); 614v.7 *no entiendo* (was *entiendo*); 185v.9 *Alburquerque*.
- `44` is a second sign for *que* (four places). `96`, `299` and `441` have no value. `ge~` = *ñe* is no longer attested.

**The count.** `medellin_count_4.py` is ours, not the author's script. It checks that each word outside braces stands in the signs, letter by letter, without a doubtful sign. The author
counts 1289 of 1463 for these twelve letters (1379 of 1554 with f. 660r). We take five words with `cu` = *bu* as holes, as in papers 1-6, and we count the cipher heading of
letter 18. That heading takes letter 18 from 96.2% to 94.4%: read in part. Letter 17 is over 95%.

**F. 660r.** With `do` = *fo*, `44` = *que* and the stop sign, *forma*, *duque*, *ella*, *criados* and *dias* come from the signs; the paper has *publica*, not *publicada*. The count is
97 of 100 (91 before); open are *Del* and *Sogorbe* in the heading and *permitia*. The author's first copy of this leaf was made before seeing ours: 266 of the 270 signs were the same.

**Not checked.** The BNE viewer refused our plain request (403) on 30 Dec 2026, so no sign was compared with the scan. The control in the issue (Spanish trigrams: -2.16,
best of 1,000 shuffled keys -3.44) was made on the first copy and was not repeated. No person has checked the readings.

**The second cipher, f. 558r-v.** Its text stands in clear on ff. 556r-557v. Brice Dudout sent the key first (pull request #5356, 30 Dec 2026), and Carlos Ortega made it separately
(issue #5412); that leaf has its own folder, aragon1677b558.

## Transcription doubts (ff. 28-52)

- three lines of f. 50v - read: after the clear copy was seen (a bad crop had left them out); checked: image, decode (by the contributor)
- one sign on f. 30r and one on f. 31v - read: corrected after the clear copy was seen; checked: image, decode (by the contributor)

## Declared deviations

- **Two executions** of the measurement on p. 0496, as above; the first is kept.
- **A glimpse of the margin before the hash**: the first overview strip of the left page showed the right edge of the
  margin clear (a few word endings) before the cipher was hashed.
- **The interlinear clear on the right page was not read** and was not used.
- **Controls**: each measurement has two control figures, characters and M5, both from the same 200 shuffled keys;
  each control key takes its own best head cut. Because the control is computed against the clear file, the two runs
  on p. 0496 have two different control values (0.344, then 0.422).
- The margin on the right page is partly cut by the binding; the transcription of p. 0496 is less secure than the
  training pieces (pale ink, crossing interlinear writing; 7 doubtful signs given as A|B, 3 illegible).
- The left-page margin starts before the cipher block: the head cut t = 24 removes "en la suspension de armas con" from
  the score; "suspension de armas" is still counted probable in the reading because it is in the decryption.
- One reader only (an AI agent) for the transcription and the reading; Brice Dudout only answered the shape plates.

## Remaining gaps

- ff. 72-73: line ends of ff. 72v and 73v in the fold, 28 of 330 words - blocker: needs-physical-access; the clear copy gives the words, the signs need a photograph with the volume opened wider
- ff. 72-73: 13 more words: doubtful signs (*Justamente*, *estado*, *y* twice, *minutado*, *generica*, *con* on f. 73r, *en*), 666 in *vea*, `cu` = *bu* in *tribunal*, slips or missing letters (*han*, *o*, *obligacion*) - blocker: illegible; two separate copies and enlarged strips do not settle the doubtful signs
- f. 660r: 3 of 100 words (*Del*, *Sogorbe*, *permitia*) - blocker: needs-physical-access; the heading runs into the fold; one sign of *permitia* is doubtful
- 13 of 95 margin words restored from the margin, not given by the key ("en", "la", "con", "que" x3, "lo", "hando", "cierto", "ahi", "se" x2, "mui"), and the cipher stretches "tararahasii", "hsmir", "enne", "eyseco", "prohcp", "lapide" - blocker: open-codes; the key is partial (0.742 on the held-out page) and the signs behind these stretches have no settled value
- 3 illegible signs and 7 doubtful signs given as A|B in the transcription (pale ink, crossing interlinear writing) - blocker: illegible; a second reader or a better image would settle them
- start of the right-page margin lines, caught in the binding ("mel ar", "tado", "me as", "contentar e", "el iene") - blocker: needs-physical-access; only the cut margin is on the scan
- no held-out page with a clear is left to test the key again (every margined page chosen has been used once) - blocker: no-key-material; a new test needs another page with a contemporary decipherment
- ff. 28-52: 65 of 901 words with letters in the fold or slips - blocker: needs-physical-access; the clear copies give the words, the signs need a photograph with the volume opened wider
- *ferrión* (f. 51v) - blocker: open-codes; clear in cipher and copy, meaning not known
- ff. 79-186, 587-675: letters lost in the fold (line ends and starts) - blocker: needs-physical-access; the likely words stand in braces, the signs need a photograph with the volume opened wider
- ff. 79-186, 587-675: about 40 words with a doubtful sign, and slips of the writer - blocker: illegible; two separate copies and a third look at higher magnification do not settle them

Not gaps of this reading (scope): the interlinear clear on the right page was not read and was not used, so that the held-out
test stayed clean (declared deviation above); it is not part of this reading. The other S1 pieces of the volume (about 90-110,
with or without a margin) are not part of it either. The date of the letter and the individuals behind Carpio, Medina,
Oropesa and Valencia/Valenzuela are not established here; the content points to 1676-1677.

## Open avenues

F. 75v and the second copy of ff. 72-73 and f. 660r were done on 27 Dec 2026. A second copy of ff. 30-31 and 50-52, and p. 0496 with the fuller key by the strict count, are still to do. The second copy of letters 7-18 came on 30 Dec 2026.

## Escalation

- [x] siblings: the other margin pieces of Mss/2043 (views 0138-0139, 0484-0485) and ten letters of views 0318-0355 were opened as training pairs; held-out pages 0493, 0495, 0501, 0504, 0519-0520 were measured by earlier keys (validation.txt)
- [x] clear-pages: the separate gathering "Descifrado de las cartas..." (views 0356-0368) holds clear copies, paired with ten letters for training; the margin decipherment of this page is the reading of the time and is what the key was measured against
- [x] known-keys: no key for S1 was known beforehand; the keys CLE_FIGEE, C02, C03, C04, C06 and C08c were all built here, in that order, and only C08c was frozen for this page
- [x] print: web searches 4-5 Nov 2026 found no edition or study of these letters; nothing at Cryptiana (Tomokiyo); no DECODE record; Maura (Vida y reinado de Carlos II) and studies of Valenzuela and Juan Jose, which may quote the cardinal's letters in clear, were not opened
- [x] key-rebuild: CLE_C08c learned by EM alignment on 14 cipher/clear pairs, with the 6/10/20, 21/24/31 and 28 sign shapes settled on blind shape plates by Brice Dudout, then frozen by SHA-256 before p. 0496 was opened
- [x] key-rebuild, 26 Dec 2026: fuller key from ff. 135v-136r (0.989 on ff. 136v-137r); p. 0496 transcribed again with it on 27 Dec 2026
- [x] retry, 27 Dec 2026: ff. 72r-74v and f. 660r copied a second time by a separate reader and decoded with the same key (289 of 330 and 91 of 100 words)
- [x] retry, 27 Dec 2026: p. 0496 transcribed again and decoded with the fuller key (63 of 99 words whole, against 45)
- [x] siblings, 29 Dec 2026: Carlos Ortega went through images 1-687 and counts 13 cipher pieces with no decipherment of the time; all thirteen are now in this folder
- [x] retry, 30 Dec 2026: second copy of the signs of letters 7-18 and f. 660r by readers without the key (Carlos Ortega, issue #5195); 1291 of 1472 and 97 of 100 words
