# Letters from Paris to Fagel's circle, 1674-1675 (Nationaal Archief 3.01.18 inv. 417)

Status: read in part, open avenues (25 December 2026: 178 of 207 cipher words are read, 86.0%, up from 155 of 208 on 23 December; one slip is at 79.5%).

Nationaal Archief, The Hague, archive of the Grand Pensionary Gaspar Fagel, NL-HaNA 3.01.18, inv. 417. A correspondent in Paris writes in French mixed with Dutch and hides words in numbers. The writer's name was not found; one letter has a written-out signature that is not read (scan 0014 left). Some letters open "Madame", others "Monsieur"; two leaves are addressed to Fagel. At least one letter to "Madame" closes "de V. A. S." (see "Clear text of the letters").

**What is new and what is not**

- **The letters are known to historians.** C.-É. Levillain, "Une guerre souterraine contre Louis XIV. L'Espagne, la Hollande et les projets de révolte de 1674", *Mélanges de la Casa de Velázquez* 42-2 (2012), https://journals.openedition.org/mcv/4682, cites and prints in part letters of inv. 417, as "anon. à Fagel" (see "Comparison with Levillain 2012"). He names no writer and does not mention a cipher.
- **"New cipher" here means only this:** absent from the DECODE public list and from the catalogue of this repository on 23 December 2026. It does not mean an unknown document.
- **Already known in clear:** scan 0006 (slip), scan 0007 (letter, about 4 May 1674) and four cipher lines on scan 0004 left. The clear text of the time is on scans 0004 right, 0005 and 0006. No solution is claimed for them.
- **Also known in clear at the time:** the slip on scan 0076. Its clear text, in another hand, is on a loose leaf on scan 0067. We found it after reading the slip. It is no longer counted as a new reading.
- **The key** is taken from the slip and its clear text. We did not find it published.
- **Read with that key, no clear text seen:** scans 0014, 0016-0017, 0029-0030, 0052-0053, 0074-0075. **Most of the volume was seen at small size only**, and 0076 shows that a clear text may exist. Of 207 cipher words, 178 are read (86.0%) since issue #3859; the first count was 155 of 208.
- **The key passed one test and failed a second** (scan 0019, 83.3% for a threshold of 90%). See "Tests".
- **0014 and 0016-0017 are read since issue #3859** (short-text floor); before, fewer than 60% of their words were certain.

## The cipher

Homophonic, one number per letter, 101 to 199; words divided by strokes or by the clear text around them; a few codes above 200.

| a | b | c | d | e | f | g | h | i/j | k | l | m |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 101-105, 126, 127 | 128-131 | 132-134, 135? | 136-139 | 106-110, 140-142 | 142-144 | 145-148 | 149-151 | 111-115, 152, 153 | 155 | 156-160 | 161-164 |

| n | o | p | q | r | s | t | u/v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 165-170 | 116-120, 171, 172 | 173-175 | 176, 177 | 178-181 | 182-185 | 186-189 | 121-125, 190, 191, 193 | 192, 193 | 194, 195 | 196-198 | 199 |

The vowels come first in fives (a, e, i, o, u), then the whole alphabet in order. Codes: 201 the King, 203 the Prince [of Condé], 212 Louvois, 221 finances, 223 cavalry, 224 infantry, 282 Tournai, 308 Fagel (a gloss of the time, scans 0016 and 0017). `key.tsv` gives the ground for each value. 130 = b was added after test 2, from one word on scan 0019. **154 is open** and 135 is c or d (see "The open 8"). 142 stands for e in 0007 and for f in "fond" (scan 0004 left); we cannot say whether this is a slip.

**4 and 9.** The writer's 4 looks like a q. Both blind copyists of the slip wrote 9 everywhere but noted two shapes, a straight tail and a curved one. We read the straight tail as 4. That step was taken with the clear text in view, so it is not blind.

## Tests

### Test 1, scan 0007: passed

Protocol written and hashed before scans 0004, 0005 and 0007 were opened (`verification/PROTOCOLE.md`, `hashes.txt`). The key was frozen on the slip of scan 0006 alone (33 numbers).

- One agent copied 0007 without key or clear text; another copied 0004-0005 without 0007; a third, who saw no number, key or score, said whether the clear text was that of the letter, and set the limits of each passage.
- **Single measurement: 231 of the 240 numbers with a value in the frozen key give the letter of the clear text (96.2%).** The key covers 59.4% of the 404 numbers. The rule asked for 90%, at least 60 numbers, and more than every control.
- Controls: 200 shuffled keys, three seeds; best 42.5%, 41.2% and 36.7%.
- Afterwards, with a second blind copy of 0007 (395 numbers the same of 399 and 397): 229 of 238, 96.2%.
- Afterwards, on the four lines of scan 0004 left, which had not served for the key: every number covered by the frozen key is right (46 of 46 in one copy, 50 of 50 in the other, of 84). This was not in the protocol.

Limits: an earlier survey had shown scans 0004-0007 at small size, and hypotheses on some values had been noted at that time. The agent who made the key did not open 0004, 0005 or 0007 before freezing.

### Test 2, scan 0019: failed

Scan 0019 has three lines of cipher with the decipherment of the time written above them. Rule hashed first (`verification/tests-2312/REGLE-T1.md`). The table tested was the full `key.tsv` of that time, extended after test 1. Two blind copies of the numbers and the decoding were hashed before the gloss was copied; two agents copied the gloss.

- **Single measurement: 40 of 48 covered numbers give the letter of the gloss, 83.3%.** 48 of 49 numbers were covered. **The rule asked for 90%, at least 30 numbers, and more than every control. The first condition was not met: the test failed.**
- Controls: 200 shuffled tables, three seeds; best 33.3%, 37.5% and 39.6%. The score is above all of them.
- By origin of the values: from 0006, 30 of 34; from 0007, 7 of 10; from context, 3 of 4.
- The second copy of the numbers gives the same score, so the test shows no loss from copying. An error common to both copies is not excluded.
- Limit: the coordinating agent had seen the scan at small size and knew that it had a gloss, not what the gloss says.

**Where the 8 losses come from** (looked at after the measurement):

| losses | cause |
|---|---|
| 4 | the rule compared line by line: "Cambray" is cut between two lines and glossed on the second only (3 letters), and a last t stands raised in the margin of the wrong line |
| 2 | spelling: *cambrai* for "cambraÿ", *droict* for "droit" |
| 2 | another letter: 145 (g) where the gloss has h in "chemins"; 162 (m) where it has n in "baponne", a word that can also be read "bapomme" |

None is a value from context giving another letter.

**After the fact, not a test:** with the three lines joined, 43 of 48 (89.6%), still below 90%. With the raised number also put back at the end of the first line, 44 of 48 (91.7%). Both changes were chosen with the gloss in view. They do not replace the 83.3%.

### Scan 0067, clear text of 0076: a check after the fact

Scans 0067-0068 had been set aside as a possible clear text. A rule was hashed before they were opened (`REGLE-T2.md`): a match needed a run of six words in clear, or two runs of four, shared with one of our pieces. **No piece met it, so there is no second test here.** The leaf was matched to 0076 afterwards: 50 of the 59 words in clear of 0076 occur in it in the same order (20 at most when the words are shuffled 200 times).

- Of the 49 cipher words of 0076, the leaf confirms all 37 certain words, spelling of the time apart, and 11 of the 12 probable ones.
- **One is contradicted:** the numbers give *conn*, taken before as *connétable*; the leaf has "Comte" Wrangel. The reading now has *Comte*, from the leaf. In the cipher the word ends with a colon and may be an abbreviation.
- The writer of the leaf put "29" over the b and "48" over the g of "Somberg". They fit 129 and 148 of the cipher.

**Count with the leaf (31 December 2026).** By the answer to #4889 a word that stands in a clear copy of the same message counts as read. Slip 0076 then has 48 of 49 cipher words (97.9%), 37 by the key alone. *Comte* stays open, because the numbers give *conn*. A blind third copy of the leaf confirms the eleven words filled from it. The slip stays out of the count of new readings (178 of 207). Rule, word table and limits: `count_2026-12-31/README.md`.

### Values from context

24 values are attested neither by 0006 nor by 0007: 22 come from context and 2 were filled in between two equal values. The clear texts of 0019 and 0067 face 11 of the 24:

- right each time: 105, 116, 117, 135, 138, 148, 164, 184, 189;
- another letter, never right: **154** (i, the leaf has s in "ose") and **168** (n, in *conn*). Both numbers are open there. The 5 of 154 may be an 8, and 184 is s. 154 = i now rests on one word, *convoi*.

By the strict rule (`verification/REGLE-CORRECTIF.md`, written with all results known, and able only to remove words) no word with 154 or 168 is certain. Five words were lost, all through 168: *gravinne, schriven, venir, Verdun, duisent*. If an open number is not allowed to contradict a value, the count stays at 160 of 208.

## The open 8 (24 December 2026, issue #3859)

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, compared the doubtful figures on the full-size scans.

- **The writer has two kinds of 8.** One is closed; the other is an open S whose upper end runs to the right, and three of the four copyists took it for a 5. *Prisink* on scan 0052 (175 181 111 185 115 169 155) shows it beside real 5s, which have a flag to the right.
- **The measurement.** 1,873 sure figures were cut out of scans 0052, 0053, 0074 and 0075, among them 96 fives and 140 eights. A classifier trained on them, each figure scored by a model that had not seen its line, takes none of the 5s for an 8 and one 8 for a 5. On the pieces with a clear text of the time it had not seen: scan 0007, 1 error in 47 fives and 1 in 69 eights; scan 0076, 0 in 28 and 3 in 30. Eight figures were dropped there after the run, for reasons given in the issue.
- **Where a clear text decides:** in *ose* on scan 0076 the number read 154 measures as an 8, so 184 = s, as the leaf of the time has it. 154 now stands in *convoi* only, and its value is open.
- **168 = n** is no longer in doubt: *conn* on scan 0076 ends with a colon and is an abbreviation (perhaps *connétable*, Wrangel's office in Sweden), and 165 to 170 are all n.
- **Two figures that are not a 5 or an 8:** 133 in *avec* and 115 in *attaquoit*.

This gives 23 more words. Five of them rest on one figure that is not clear-cut: *peine, avec, altesse, affaires* (scan 0052) and *attaquoit*; without them it is 173 of 207. The lone 140 in the margin of scan 0074 is the end of *forte*, so there is one word less in all.

The numbers are in `numbers_later_letters.txt`; `decode_later.py` decodes them with `key.tsv` and counts. **Checked in the review:** the script gives the contributor's letters for all 207 words and the count of 178; ten of the places were looked at on the scans, and the open 8 is plausible in each. The classifier was not run again. The contributor knew the wanted words when measuring. No person has checked the figures.

| scans | cipher words | read | |
|---|---|---|---|
| 0014 | 11 | 10 | read, short-text floor |
| 0016-0017 | 2 | 2 | read, short-text floor |
| 0029-0030 | 27 | 25 (93%) | read, short-text floor |
| 0052-0053 | 78 | 62 (79.5%) | read in part |
| 0074-0075 | 89 | 79 (88.8%) | read in part |

**The 29 holes.** Twenty are slips of the writer: *pai[s], mor[r]t, ic[y], h[y]ve[r], depleis[i]r, fra[n]sman, aff[a]ires* (scan 0052 L27), *onde[r]nemen, l'[i]ssue, pa[r]ler, hollan[d]er, [v]erdagt* (scan 0053), *parle[n]t, [a]ssurez, honde[rt]* (scan 0075 L08), *iame[t]z, tionuil[l]e, tre[ve]s, [t]oul, vo[u]s*. Seven have a figure that is lost or cannot be settled: *S* after *altesse*, *mo[u]sson, fursten[b]erg, roc[r]ois, boui[l]lon, conv[o]i, h[o]mmes*. Two have a number found in no other word: *[c]ent* (135) and *e[x]pedient* (194).

The sections below are the state of 23 December 2026, before this work.

## Count (23 December 2026)

Rule in `verification/REGLE-COMPTE.md`, written after decoding and before counting. A word is **certain** only if both blind copies give the same numbers, none marked doubtful, every value is known from 0006-0007 or stands in three words or more, and the letters give the word with no change.

**Third copy and fourth reader (23 December 2026, evening; the first count was known).** New rule, hashed before the third copy: `verification/REGLE-3.md`, with an addition (`REGLE-3-annexe.md`) hashed before the fourth reader. Three new agents copied all the later letters again, without key, reading or earlier copies, from the same photographs cut otherwise and enlarged. A fourth reader, equally blind, then copied 85 lines: every line with an open number or a wrong letter, and 28 others drawn at random. It was not told which was which. A number is fixed when A, B and C agree (at most one doubt, none in C), or when the fourth reader is sure and two earlier copies give the same number. A firm number that it read otherwise is open again.

- Of 1,257 numbers, 1,221 are fixed and 36 stay open. The key and the list of words did not change.
- **Certain words went from 186 to 197 of 257,** 0076 included: 12 gained, 1 lost (*million*, scan 0076).
- 20 of the 59 probable words have every number fixed and still differ by a letter: slips of the writer, or a wrong value. They stay probable.
- On scan 0014 the fourth reader has a firm 8 for seven middle or last figures where A, B and C have a 5 (an open S). With 8 the letters are those of the proposed words (*de, rets, altesse, etat*). The rule leaves them open: three readers of the same photograph say 5.
- Limits: all four read the same photographs, and all are Claude Opus agents. One technical repair was made after the first run of the script: numbers thrown to the end of another line were put back at their place. No reading was changed. The count did not move.

**Strict recount after the tests** (`verification/compter4.py`): without 0076, from 160 to 155 of 208.

| scans | date | cipher words | certain | |
|---|---|---|---|---|
| 0007 | about 4 May 1674 | 87 | 51 | decoded, not read; known in clear at the time; 27 probable, 9 codes known from the clear text |
| 0014 | 28 May 1674 | 11 | 6 (55%) | decoded, not read |
| 0016-0017 | 25 May | 2 | 1 (50%) | decoded, not read; plus the glossed code 308 |
| 0029-0030 | 9 July 1674 | 27 | 25 (93%) | read in part |
| 0052-0053 | undated, after 11 August 1674 | 78 | 50 (64%) | read in part |
| 0074-0075 | undated | 90 | 73 (81%) | read in part |
| 0076 | undated | 49 | 37 (76%) | known in clear at the time; not counted as a new reading |

Most of the values marked "context" in `key.tsv` come from these same letters. The count is therefore not a test. Of the later pieces only 0076 has been set against a clear text. No second reader has gone over the sense. `_check_reading.py` gives 0.42 clean sentences for the whole file and calls it "not a reading". The text mixes French and Dutch with old spelling, and has probable words in many sentences.

One gloss of the time supports the key: "Sedan" stands in brown ink over 182 140 136 127 165 (scan 0074), which the key gives as *sedan*.

## Doubts

- 5 and 8, and 6 and 0, look alike. Most doubtful numbers are of that kind; in 0014 the letters come out only with the second reading of the first copyist, which is also the fourth reader's.
- The writer slips: *price* for prince, *frasman* for fransman, *roul* for Toul, *tresueu* for Treves.
- 0052 lines 21-26: the word copied "gesonden" in clear may be "gehouden"; his h is close to an s.
- "Prisink", "Sterreberg", "Nihof" and "Danis" are given as spelled. We did not identify them.
- The dates of the undated slips are not known. They lie on letters of 15 October 1674 (0052-0053) and 18 January (0074-0076).

## Comparison with Levillain 2012

Done on 23 December 2026, after `decryption.tsv`, `decryption.txt`, `key.tsv` and `reading_fr.md` had been frozen and hashed. **No reading was changed.**

| Levillain | letter cited | what he gives | in our pieces |
|---|---|---|---|
| § 19, n. 29 | 8 Nov. 1674 | short quotation: bills of exchange from Holland in Rohan's boxes | no piece of that date here |
| § 44, n. 77-79 | 4 May 1674 | four short quotations: fear of a Dutch landing, Brittany, Brest, Bordeaux | none is in 0007 or in its clear text |
| § 44, n. 80 | 13 May 1674 | one quotation: the people want peace with Holland | no piece of that date here |
| § 50, n. 91 | 9 July 1674 | three words, "insultes du peuple" | 0029 line 19 has "insultes", in clear, without "du peuple" |

- **Cipher words confirmed: 0. Contradicted: 0. Not covered: all, 87 in 0007 and 257 in the later pieces (0076 included).** The article is therefore no check of the key or of the reading, for or against.
- Words such as "milice", "paix" and "Brest" occur on both sides, but in other sentences. They are not counted.
- His 4 May passages are not in 0007. He cites another letter, or leaves we did not open. A sheet lying under scan 0004 is headed "4 may de Paris", and the slip 0006, on landings on the coast, refers to a letter "de la mesme date". Our date for 0007, "about 4 May", stays an estimate.
- 9 July: he may cite another letter of that day, or quote 0029 loosely. Not settled.
- He does not say whether he read words in clear in the letters or a clear text of the time. His spelling is modernised.

## Transcription

Claude Opus agents, from images about 4,400 pixels wide, two blind copies of every cipher piece and of the clear text. For the later letters there are a third full copy and a fourth reading of 85 lines. `transcription.txt` is copy A, with a mark on the 36 numbers still open. All copies are in `verification/`. **No person has checked them.** Words in clear were not proofread.

## Prior art, 23 December 2026

- This repository at `3ad3984d`: every file with number-letter pairs (100,342 text files read) compared with this key; best agreement 31% of shared numbers, chance level. The same search finds a known key at 100%. A key shifted by a constant would not be found.
- Inv. 417 is not in the repository, in `research/nationaal_archief/`, or in `na_hits.jsonl`.
- DECODE public list, titles read: "Fagel" (90 records), "3.01.18" (85), "1674" (36), "1675" (4). No record of 3.01.18 inv. 417 or of letters from Paris to Fagel in these years.
- Literature, searched in part: Levillain 2012 (above), found after the reading was frozen. Ravaisson, *Archives de la Bastille*, vol. 7, Cauzé de Nazelle's memoirs (ed. Daudet, 1899) and L. Matte (1910) were searched as machine-read text for the names in the letters: nothing, inconclusive because the text is poor.
- **Not seen:** Klaus Malettke, *Opposition und Konspiration unter Ludwig XIV. Studien zu Kritik und Widerstand gegen System und Politik des französischen Königs während der ersten Hälfte seiner persönlichen Regierung*, Göttingen, Vandenhoeck & Ruprecht, 1976 (Veröffentlichungen des Max-Planck-Instituts für Geschichte 49), pp. 360-368. According to Levillain (notes 86 and 90), these pages print two memoirs from another Fagel archive, NA 1.10.29 inv. 447 (nos. 55 and 52), not letters of inv. 417.
- HCPortal AI register: searched at the review of #3414, no record of these letters.
- Not checked: Cryptiana, other studies of the Dutch agents in France in 1674.
- Views opened at full size: 0004-0007, 0013-0019, 0029-0031, 0051-0054, 0067-0068, 0073-0077. The others from 0008 to 0445 were looked through once by an agent at small size (about 570 pixels each) after the readings: no clear text of these pieces and no other glossed page seen.

Photographs: Nationaal Archief. No image is copied here.

## Clear text of the letters (29 December 2026, issue #4936)

minimumnz, with Claude Opus 5.6 and a Codex model, read the clear text of the pages in the writer's hand from scan 0004 to 0084 (CC BY 4.0). No key value and no cipher reading changes. The review (an AI agent, knowing the text) compared the closings on scans 0014 left and 0051 right and the postscript on scan 0070 left with the scans: they agree. The rest was not compared. No person has checked it.

- **A signature, not read.** The letter on scan 0014 left (11 May 1674 by the contributor) ends "Vostre treshumble et tresobeissant serviteur" and a written-out name with a barred first letter. Neither the contributor nor the review can read it. The letter on scan 0051 right ends with another signature, perhaps beginning with M. It is dated 1 October; "la 12." after the date is perhaps the number of the letter (the review's guess).
- **"Madame" is of princely rank.** Scan 0051 right: "Madame", "de V. A. S. le treshumble et tresobeissant serviteur", apparently *Votre Altesse Sérénissime*. This agrees with *V. altesse S.* in the cipher of scan 0014 right. The Prince of Orange under a cover name, or a princess of the house, are the contributor's two candidates; it is open.
- **The writer on themself.** Scan 0056 right, 25 October 1674: do not say that the news comes from me, "de peur que ie ne tombe dans mon païs dans le mesme inconvenient comme ie l'ay eté car on y veut touiours que ie sois bon francois". Scan 0058 left: "on me tiendra touiours pour un homme suspect et pour un trop bon francois".
- **The Prince's silver.** Scan 0070 left, postscript (letter of 7 December 1674 by the contributor): "on a vendu depuis peu icy beaucoup de vaisselles d'argent de S. A. Le Prince d'Orange. un homme de ma Connoissance en a acheté le grand Sceau qui est parfaictement bien gravé, et ie crois en Angleterre. il paise 2 marck d'argent et la gravure en doit avoir coute 40 ou 50 pistoles car elle est tres belle et tres parfaicte." The writer offers to get it for 20 pistoles or less. A seal is the natural sense; *seau*, a silver cooler, is possible. The loss of the Prince's baggage at Seneffe (11 August 1674) could explain the sale; the letter does not say so.
- **The letters are numbered**, starting again twice. The last found is no. 12 of the third count, 18 January 1675 (scans 0074, 0077-0079). Scans 0031-0032 and 0043-0045 seem to be in another hand.

## Remaining gaps

- 20 words with a slip of the writer, 2 with a number found in no other word - blocker: no-key-material; the key itself or a clear copy would be needed.
- 7 words with a figure that is lost, blotted or written over - blocker: illegible.
- **Clear texts of 0014, 0016-0017, 0029-0030, 0052-0053 and 0074-0075: none found.** Scans 0008-0445 were looked through once at small size, and all 445 again at 1,000 pixels for rows of numbers (issue #3859), with inv. 418, scans 1-165 of inv. 416, and inv. 57 and 209: no more cipher by this writer. Blocker: workable; another volume could still give a clear text.
- The table has not passed a test since it was extended. Blocker: workable; a clear text of another piece would allow one.
- The writer's name - not identified after a partial search of the literature; Levillain 2012 leaves him anonymous. Blocker: workable; read the signature on scan 0014 left (and the one on scan 0051 right) against signed letters of the 1670s.

## Transcription doubts

- the open 8, copied as 5 by three of four readers (scans 0014, 0052, 0053, 0074, 0075) - read: 8; checked: image, decode, transcription (figures measured on the full-size scans, issue #3859; ten places looked at in the review)
- 154 in *convoi* (scan 0052) - read: open; checked: image, decode, transcription (on scan 0076 the number read 154 measures as 184)
- *peine, avec, altesse, affaires* (scan 0052) and *attaquoit* (scan 0074), one figure each - read: as in the reading; checked: image, decode, transcription (not clear-cut; without them 173 of 207)
- the 7 words with a lost or blotted figure named under "The 29 holes" - read: open; checked: image, decode, transcription

## Escalation

- [x] siblings: the cipher pieces on the views opened at full size are copied; whether the look at small size showed others is not recorded
- [x] clear-pages: scans 0008-0445 looked through once at small size; clear texts found for 0006, 0007, 0004 left and 0076 only
- [x] known-keys: every key file of the repository compared, none agrees
- [x] print: Levillain 2012 read; a web search of 25 December 2026 for the letters, the shelfmark and a cipher found only the pages of this project; Malettke 1976 not seen
- [x] key-rebuild: 168 = n and 184 = s settled, 154 open (issue #3859); the extended table has not passed a test
- [x] retry: the open numbers measured on the scans (issue #3859); no person has looked at them

## Files

`numbers_later_letters.txt`, `decode_later.py` and `decryption_later_letters.txt` hold the present state of scans 0014 to 0075 (issue #3859). `key.tsv` was changed by hand on 25 December 2026 (135, 147, 154, 168, 193, 199): `build.py` below writes its earlier state, and `decryption.tsv` and `decryption.txt` show the earlier count for those scans.

`verification/` keeps the French working names, because the files are hashed. `python3 etape2.py`, `compter3.py`, `compter4.py`, `compter-0007.py`, then `python3 build.py`, rebuild `key.tsv`, `transcription.txt`, `decryption.txt` and `decryption.tsv`; `mesure.py cle-gelee-0006.tsv paires-0007.tsv` repeats the test; `compter.py` repeats the first count, `compter3.py` the second, `compter4.py` and `compter-0007.py` the present ones. `tests-2312/` has the rules, copies, scripts and results of test 2 and of the comparison with scan 0067; file names that begin with `apres` are work done after the measurement. `clair-0067.txt` is the clear text of 0076, `comparaison-0076.tsv` the word-by-word comparison. `lecture-suite-AVANT.tsv` is the reading before the third copy.
