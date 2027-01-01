# Gronovius (Karlsruhe) to the Dutch foreign minister, No 26 of 29 Dec 1807 and No 3 of 18 Jan 1808 (NA 2.01.08 inv. 272; catalogue 12246, 12245)

Status: read in part (25 Dec 2026): No 26, 291 of 344 words (84.6%); No 3, 181 of 219 words (82.6%); together 472 of 563 (83.8%). Every hole waits for key material that is not known to exist.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Solved by Team CIARA (issue #3738, 25 Dec 2026, CC BY 4.0).** They found the letters (issue #3636, 24 Dec 2026), found that the Dutch legations at
Karlsruhe and Stuttgart used one code book, and rebuilt the code from the ministry's decipherments of five other letters. No code book has been found.

S. U. Gronovius, the Dutch minister at Karlsruhe, reports the talk of the Baden court. No 26: the long separation of the Hereditary Grand Duke from his
wife, the visit he did not pay her when she was ill, the meeting put off again. No 3: the arrival of Monsieur Talleyrand, councils at the palace, three
young men of the Hereditary Grand Duke's circle ordered out of town, and great changes expected at court.

## Documents

| letter | scans (inv. 272) | registered | lines | groups | text groups |
|---|---|---|---:|---:|---:|
| No 26, Karlsruhe, 29 Dec 1807 | 117 right to 119 left | "106. Exh 14 January 1808" | 56 | 535 | 523 |
| No 3, Karlsruhe, 18 Jan 1808 | 125 right to 127 left | "242 Exh. 29 january 1808" | 39 | 342 | 315 |

Neither has a decipherment in its sheet or, by Team CIARA's survey of all 753 scans, anywhere in the volume. The groups in round brackets in the
`_groups.txt` files are padding (the start and end of No 3, the last line of No 26) and two fillers in No 26 (551, 310).

## The count

`python decode.py` applies `key.tsv`, writes `decryption.txt` and counts `words.tsv`.

| letter | words | read | letter for letter | proposals | holes |
|---|---:|---:|---:|---:|---:|
| No 26 | 344 | 291 (84.6%) | 261 (75.9%) | 33 | 20 |
| No 3 | 219 | 181 (82.6%) | 163 (74.4%) | 21 | 17 |
| both | 563 | 472 (83.8%) | 424 (75.3%) | 54 | 37 |

A word is read when all its values are of class D or T and they give the word, in the clerks' spelling by sound: `pa-tri` patrie, `cou-rent` courant,
`avoit` avait. The column "letter for letter" counts only the words the key spells exactly; Team CIARA's own figure for it is 432 (265 and 167), by a
slightly wider rule. *Époux* is given three times in No 26 where the key has é-pouse, once (No 26, line 8, de son épouse) as the key has it. Proposals
and holes are never counted. A group that stands for a phrase (le Grand Duc) is one word.

## The key

One-part code in alphabetical order, numbers to about 1460, in columns of 69 numbers from 60 (60, 129, 198 ...), in four sections: a-e (60-404), e-m
(405-749), m-r (750-1097), s-z (1098-1439). Names and titles stand in blocks at the ends of the s-z columns. The 412 numbers of the two letters:

| class | numbers | what it means |
|---|---:|---|
| D | 322 | read in a decipherment of the time, and in its place in the order |
| T | 13 | from the order and the sense, confirmed in two or more different words or by a clear letter of the time |
| O | 68 | from the order and the sense, one place only: a proposal |
| ? | 9 | no value |

The decipherments behind class D, all French, with the marks used in `key.tsv`:

| mark | letter | code | decipherment |
|---|---|---|---|
| J | Karlsruhe, 30 July 1807 | inv. 272, 26 r - 27 l | 28 r |
| 4 | Karlsruhe No 4, 23 Jan 1808 | inv. 272, 130 r - 131 l | same sheet |
| 7 | Karlsruhe No 7, 15 Feb 1808 | inv. 272, 149 r - 150 l | same sheet |
| A | Dedel, Stuttgart, 26 Apr 1808 | inv. 269, 342 r - 344 r | not stated in the issue |
| B | Dedel, Stuttgart, 23 Jan 1809 | inv. 269, 441 r - 443 l | not stated in the issue |

The figure after `@` in the evidence column is a row of Team CIARA's working table, which is not here. Team CIARA tested the T class on Stuttgart letter A:
a blind reader filled 90 gaps without the decipherment and had 31 of 31 T words right.

`siblings/` holds the five deciphered letters behind class D: Team CIARA's transcriptions of their numbers and of the
ministry's decipherments, the group-by-group alignments, in which the figure after `@` names a row (the index of its first
group), and `d-values.tsv`, which gives every place of each class-D number (for #3738, 25 Dec 2026; CC BY 4.0; not checked
by a person). For No 4, No 7, A and B the scans in the "code" column above are those of the decipherments;
`siblings/README.md` gives the scans of the numbers.

This is not the code of the Dutch legation at Munich (`hogendorp1808`), of Van Spaen (`spaen1808`) or of Vienna.

## What supports the reading

- The key comes from decipherments of other letters; nothing was fitted to these two.
- Gronovius's clear letters in the same volume (Team CIARA): No 2 of 15 Jan 1808 (123 r - 124 r) reports the arrival of "Monsieur Ch. Aug. Talleyrand,
  Chambellan"; No 1 of 6 Jan (121 r - 122 r) has the phrase "Du Résultat de la première Entrevue rien n'a percé dans le public"; No 5 of 29 Jan (133 r -
  134 r) sends Margrave Louis to "Sallmannsweiler", as No 3 does.
- The ministry's decipherment of No 4 (23 Jan 1808) sums up No 3: the young men sent away, the valet de chambre, Margrave Louis and his estates.

## Checked in the review (25 Dec 2026)

- The printed decipherment follows from the printed key for all 838 text groups, and all counts above were made again from `key.tsv` and `words.tsv`.
- Scan 118 left, ten lines of No 26 (lines 9-18, 100 groups) were compared by eye with the archive's scan: all agree.
- Not checked: the other scans, and most of the five deciphered letters behind the key (`siblings/`, PR #4098). Of the letter of
  30 July 1807 (inv. 272), six lines of numbers on scan 26 right and passages of the decipherment on scan 28 right were
  compared with the scan on 26 Dec 2026: they agree.
- Four numbers of letter No 4 in `siblings/no4-numbers.txt` differed from the scans (Brice Dudout, review of PR #4098, 26 Dec 2026):
  scan 129 right line 3, last group 540 (typed 510?); scan 132 right line 1, second group 95 (typed 93), and line 7, fifth group 541
  (typed 511); scan 133 left line 1, last group 407 (typed 607?). Team CIARA looked at the four on the scans, agreed, and corrected the
  numbers, the alignment, `karlsruhe-key.tsv` and `d-values.tsv` (PR #4298). `key.tsv` already had 540, 95 and 407; 541 *mois* is in
  `siblings/settled-key.tsv` only, and stands in neither No 3 nor No 26. No value and no count of the two letters changes.
- No person has checked the reading.

## Transcription doubts

- 1436 (No 26, line 12) - read: 1436; checked: image, decode, transcription (first reading 1236); on the scan at full size the second figure is a 4.
- 254, 65, 642, 1303 (twice), 607, 381, 1044 (No 26) - read: as given; checked: image, decode, transcription (first readings 256, 62, 622, 1363, 667, 281, 1046), all by Team CIARA at full size; not looked at again here.

## Remaining gaps

The 54 proposals (class O, marked `{x}` in the readings) - blocker: no-key-material; each value stands in one place only, and no other deciphered letter in this code is known. The holes:

- No 26: jouira (groups 722 651) - blocker: no-key-material; ju-ira: a vowel off
- No 26: voisin(e) (groups 1418 647) - blocker: no-key-material; vois-in gives voisin; voisine needs a supplied e, which is sounded
- No 26: conjectures (groups 96 505 1333) - blocker: no-key-material; con-je-ture: a sound short (k)
- No 26: mu(l)tipliés (groups 1029 1192 921 405) - blocker: no-key-material; mu-ti-pli-és: an l short
- No 26: mésintelligence (groups 744 647 1256 492) - blocker: no-key-material; més-in-telli-gens: a sound short (the final s of -gence)
- No 26: augustes (groups 73 1407 1325) - blocker: no-key-material; aug-uste-tes: a syllable too many
- No 26: à (groups 367) - blocker: no-key-material; 367 (ceux, by the order and Stuttgart A "tous ceux qui") is clear on the scan; "à lui faire visite" needs 337 or 267: a slip of the clerk
- No 26: tout(e) (groups 1328) - blocker: no-key-material; tout for toute: the final t is sounded in toute
- No 26: bulletin (groups 292 591 1326) - blocker: no-key-material; bul-le-tient does not spell bulletin
- No 26: re(jo)indre (groups 1082 582 254) - blocker: no-key-material; ré-ion-dre: rejoindre needs jo, and no number for it stands here
- No 26: ... (groups 1163) - blocker: no-key-material; 1163 lies in the name block 1155-1166; no decipherment row; a place name (Bruchsal is only a guess)
- No 26: marquante (groups 670 866) - blocker: no-key-material; mar-quan: a sound short (the t of marquante)
- No 26: pouvoit (groups 1064 1146) - blocker: no-key-material; pouv-voir does not spell pouvoit
- No 26: n'envisagent (groups 823 265 1025 699) - blocker: no-key-material; n'envi-sa-gen: a letter short (t)
- No 26: daigne (groups 311 577 962) - blocker: no-key-material; 962 (na: No 4 "me-na-cent") is clear on the scan; daigne needs 964 ne: a slip of the clerk
- No 26: publi(c) (groups 1071) - blocker: no-key-material; 1071 = publi (Stuttgart B row); public needs a supplied c
- No 26: souhai(ts) (groups 1111 429) - blocker: no-key-material; sou-hai: souhaits needs ts
- No 26: ... (groups 805 1421) - blocker: no-key-material; 805 has only a proposal (réci), 1421 no value (name block 1415-1436); no word found
- No 26: consolider (groups 373 1310 335) - blocker: no-key-material; 1310 (sites) is clear on the scan; consolider needs 1312 solid: a slip of the clerk
- No 26: d'attendre (groups 311 1191 254) - blocker: no-key-material; d'-terme-dre: 1191 is terme; d'attendre needs 1190 ten (a slip of the clerk, confirmed on the scan)
- No 3: Talyrand (groups 1321 736 946) - blocker: no-key-material; Ta-ly-ren: the vowel of Talley- is off (the name is sure from the clear letter of 15 Jan)
- No 3: ... (groups 128) - blocker: no-key-material; 128 has no value (last number of the first column)
- No 3: ... (groups 1430) - blocker: no-key-material; 1430 has no value (name block 1415-1436): a name or title
- No 3: ... (groups 819) - blocker: no-key-material; 819 has no value (first number of its column): the day of the councils
- No 3: ... (groups 1292) - blocker: no-key-material; at Stuttgart 1292 is le Roi de Wurtemberg (rows A@655, B@279), which cannot follow "le Ministre" here: the two legations' copies may differ in the name blocks
- No 3: ... (groups 1293) - blocker: no-key-material; 1293 has no value (name block 1283-1292 ends just before it): a second minister's name
- No 3: publi(c) (groups 1071) - blocker: no-key-material; 1071 = publi (Stuttgart B row); public needs a supplied c
- No 3: dix/douze (groups 115) - blocker: no-key-material; 115 has no value: dix and douze both fit the sense, no row decides
- No 3: en (groups 330) - blocker: no-key-material; 330 is elle in the key; "se rendre en garnison" needs en
- No 3: Fribou(rg) (groups 558 84 876) - blocker: no-key-material; Fri-bou-reg: 876 is reg (règne, règleroit), so Fribourg has a letter too many
- No 3: Offenbou(rg) (groups 766 84 876) - blocker: no-key-material; Offen-bou-reg: as Fribourg, a letter too many
- No 3: jouissoit (groups 722 583 1109) - blocker: no-key-material; ju-is-soit: a vowel off (jou-)
- No 3: Salmansweiler (groups 1026 739 1274 266) - blocker: no-key-material; Sal-man-veill-er: an s short (the place is sure from the clear letter of 29 Jan)
- No 3: ... (groups 571) - blocker: no-key-material; 571 has no value
- No 3: comtesse (groups 95 1322 1236) - blocker: no-key-material; com-te-se spells comtese (one s): not sound-exact
- No 3: Ministres (groups 746) - blocker: no-key-material; Ministres breaks the order by one letter: it must come after 747 le Ministre
- No 3: d'ap(prendre) (groups 242 139 402) - blocker: no-key-material; d'-ap-entre: 402 is entre; d'apprendre needs prendre

## Escalation

- [x] siblings: the five deciphered letters used; inv. 272 surveyed in full, inv. 273, 306, 307 and 329 looked at for more (Team CIARA).
- [x] clear-pages: Gronovius's clear letters No 24, 25, 1, 2, 5 and the postscript letter of 22 Jan 1808 read for names and phrases (Team CIARA).
- [x] known-keys: the code book of 1798-99 in inv. 204A is another code; none on the ledger fits.
- [x] print: Colenbrander, *Gedenkstukken* V, searched in its scan text; the *Politische Correspondenz Karl Friedrichs von Baden* ends in 1806; nothing found.
- [x] key-rebuild: made twice in separate sessions, differences settled by the alphabetical order (Team CIARA).
- [x] retry: every group read again on the scans, eleven corrections in No 26 (Team CIARA).

The papers of the cipher secretary S. E. Croiset (NA 2.21.045 inv. 18 and 21, not scanned) may hold the code book.

## Credit

Team CIARA (Claude Code, Claude Opus 5.5 and 5.6; no human checked it): letters found, transcription, key, reading and translation, CC BY 4.0. Scans: Nationaal Archief.
