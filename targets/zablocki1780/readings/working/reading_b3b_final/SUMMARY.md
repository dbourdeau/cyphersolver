# Zabłocki, Berlin Oct-Dec 1792: reading of nine newly decoded cipher pieces (batch B3b)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

**Bottom line.** Eight despatches and one cover slip now have a running French text and an English translation: Nos 292, 293, 294, 296, 297, the despatch of 8 Dec (file 298a, header "N. 29x."), the slip of 8 Dec, No 298 of 11 Dec (file 298b) and No 300. 3791 of 4342 word groups (87.3%) are read from S/P key values. 252 more rest on tentative (T) values. Of the 299 gaps, 233 carry a guess shown in angle brackets and 66 are left open. The guesses are not readings. No clear copy is known to this project, and no person has checked the key or this reading group by group.

Files: `READING_No292.md`, `READING_No293.md`, `READING_No294.md`, `READING_No296.md`, `READING_No297.md`, `READING_No298a.md`, `READING_No298slip.md`, `READING_No298b.md`, `READING_No300.md`. Inputs were read only: the decodes in `<workdir>/zablocki1780/stamp_decode_b3_114906/`, the transcriptions in the `stamp_read_b3_zab_read_b3_w5` to `w9` folders that hold each number, and `key_v6_3.tsv`. The gap tables of batches 1, 2 and 3a were consulted for earlier guesses on the same groups. No outside source was consulted.

Check tool: `python3 -I build.py` recounts every piece from the transcription and the key, compares with `COVERAGE.tsv`, and checks that every gap in the decode appears exactly once in the French and once in the English, either as a tagged guess or as an open group, and that every T group is marked or replaced. Result: validation: no errors. There is no project checker for a reading of this kind; `_check_writeup.py` and `_check_profile.py` were not run, because no target folder, page or profile was touched.

## Counts per piece

| despatch | date | groups | marks | word groups | S/P read | T used | gaps | guesses B | guesses W | doubtful D | doubtful D2 | guesses in all | left open | S/P share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No 292 | Berlin, 13 Oct 1792 | 333 | 27 | 306 | 258 | 18 | 30 | 13 | 0 | 7 | 3 | 23 | 7 | 84.3% |
| No 293 | Berlin, 23 Oct 1792 | 799 | 43 | 756 | 644 | 55 | 57 | 29 | 3 | 11 | 1 | 44 | 13 | 85.2% |
| No 294 | Berlin, 3 Nov 1792 | 401 | 27 | 374 | 316 | 27 | 31 | 15 | 0 | 9 | 2 | 26 | 5 | 84.5% |
| No 296 | Berlin, 24 Nov 1792 | 854 | 51 | 803 | 712 | 51 | 40 | 20 | 1 | 10 | 1 | 32 | 8 | 88.7% |
| No 297 | Berlin, 4 Dec 1792 | 375 | 24 | 351 | 317 | 9 | 25 | 10 | 0 | 6 | 1 | 17 | 8 | 90.3% |
| the despatch of 8 Dec 1792 (file 298a, header "N. 29x.") | Berlin, 8 Dec 1792 | 1008 | 66 | 942 | 836 | 53 | 53 | 30 | 4 | 6 | 2 | 42 | 11 | 88.7% |
| the cipher slip of 8 Dec 1792 (file 298slip) | no place, 8 Dec 1792 | 55 | 5 | 50 | 41 | 3 | 6 | 2 | 1 | 1 | 0 | 4 | 2 | 82.0% |
| No 298 (file 298b) | Berlin, 11 Dec 1792 | 509 | 33 | 476 | 427 | 14 | 35 | 15 | 1 | 10 | 2 | 28 | 7 | 89.7% |
| No 300 | Berlin, 18 Dec 1792 | 308 | 24 | 284 | 240 | 22 | 22 | 4 | 0 | 10 | 3 | 17 | 5 | 84.5% |
| **All nine** | | 4642 | 300 | 4342 | 3791 | 252 | 299 | 138 | 10 | 70 | 15 | 233 | 66 | 87.3% |

Classes: B = bounded guess, key order and sentence agree. W = sentence guess, key order only approximate. D = doubtful group in the transcription whose key value, digits as read, fits. D2 = doubtful group read with one digit changed. Left open includes the opening and closing groups that have no place in the sentence and the dashes in the line that the decoder counts as groups.

Sums, written out:

- Word groups: 306 + 756 + 374 + 803 + 351 + 942 + 50 + 476 + 284 = **4342**.
- Read from S/P: 258 + 644 + 316 + 712 + 317 + 836 + 41 + 427 + 240 = **3791** = 87.3% of 4342.
- T used: 18 + 55 + 27 + 51 + 9 + 53 + 3 + 14 + 22 = **252** (17 of them replaced by a guess because the T value breaks the sense).
- Gaps: 30 + 57 + 31 + 40 + 25 + 53 + 6 + 35 + 22 = **299**.
- Guesses: B 138 + W 10 + D 70 + D2 15 = **233**. None is counted as read.
- Left open: 7 + 13 + 5 + 8 + 8 + 11 + 2 + 7 + 5 = **66** (31 inside a sentence, 27 opening/closing groups, 8 dashes in the line).
- Check: 3791 + 252 + 233 + 66 = 4342 (= 4342).

"S/P share" is the same figure as `SP_share` in the decode's `COVERAGE.tsv`. It is a count of groups with a strong or probable key value, not a measure of how much reads as sense. The project's read bar (95% of tokens read as sense, measured) was not measured here.

## Gist of each piece

**No 292 (Berlin, 13 Oct 1792).** Count Nesselrode, the Russian minister in Berlin, asked Zabłocki why Abbé Roccatini, said to have served the King of Poland at Rome, was dismissed, and hinted that the abbé might be recommended for other service. Zabłocki said he did not know the man and now asks the King for orders, so that he is not drawn into harming anyone. Second item: talk of a letter from the Count of Artois to Louis XVI, said to have been found among the Tuileries papers, complaining of his lot among the émigrés and of having to seek support from a dull German king (on a bounded guess); it is said to have been sent from Paris to the King of Prussia.

**No 293 (Berlin, 23 Oct 1792).** The King had asked about La Fayette: why he was stopped from going to England and America and why he is held so closely at Wesel (name on a bounded guess). Zabłocki: nothing has been made public, but his part in the American and French revolutions is reason enough for the two courts. He quotes the King of Prussia's own-hand order to the commandant: I send you a rebel, treat him as such (two words on bounded guesses). Nesselrode wants a certain gazette (name not recovered) as a friend, not as Russian minister; Zabłocki will have Mr Sartorius send it direct. Countess Dönhoff is said to be ordered back to Berlin for her confinement; others deny it. Madame Ritz has returned in state, with Madame de Bandemer in her suite; Mr de Buchholtz is under her protection.

**No 294 (Berlin, 3 Nov 1792).** The King's orders on Roccatini have come: nothing is to be given to Nesselrode in copy, and Zabłocki will keep to that whatever Nesselrode says. Then the main news: last Tuesday evening (bounded guess) about a thousand printed placards were found in the main streets and around the palace in Berlin, some in portmanteaus. They attacked the King of Prussia's despotic reign, his spending and the unjust war against France, and called on citizens to throw off the yoke the next day. Nothing happened; the police have not found the authors.

**No 296 (Berlin, 24 Nov 1792).** Zabłocki told Nesselrode by word of mouth what was held against Roccatini and his father; Nesselrode was surprised and agreed the man could not be trusted with business. Prince Sacken begs the King to show no change of sentiment after acceding to the confederation, since a change would lose the kingdom. A false alarm in Berlin: Möllendorff had a courier from Lucchesini saying the Austrians had retaken a place from the French after a bloody fight (the place name is miscoded; Mons is the editor's suggestion), told his guests, and the news ran to Bellevue and Rheinsberg before anyone read Lucchesini's caution that it was unconfirmed. Count Ankwicz, leaving for Poland, refused a passport from Nesselrode as humiliating and gets a Prussian one through Alvensleben. He saw only Sacken and Madame Ritz; Zabłocki told him he had himself advised against sending her the King's portrait.

**No 297 (Berlin, 4 Dec 1792).** Everything in Berlin is contradiction. Prince Sacken says the King of Prussia himself does not know how affairs will turn out. Count Charles Brühl, not yet recovered (bounded guess), will answer the questions in the King's orders of a November date left blank. Brühl asks the King's orders on whether to press now for a compensation recognised by an earlier Diet and to write to Szczęsny Potocki about it (the surname rests on a T value read as Potocki).

**The despatch of 8 Dec 1792 (file 298a, header "N. 29x.") (Berlin, 8 Dec 1792).** Brühl's account, as promised in No 297. The French offered the King of Prussia money for the costs of the campaign to detach him from the Emperor; he refused. Brunswick is cleared of corruption but blamed for not attacking on 20 September, out of timidity and irresolution; the English Colonel Murray, sent by Pitt, was astonished. The retreat: Spielmann came to the camp and declared for the Emperor that the march on Paris must be given up to save the French royal family, the Queen having written to the Emperor in her own hand to beg it; want of provisions and bad roads did the rest. Brunswick's last declaration and all the manifestos would have been better unpublished. Brühl would not say what the second army corps is for; Zabłocki fears it is meant against Poland. It has been on a war footing since 6 December and is to march early in January.

**The cipher slip of 8 Dec 1792 (file 298slip) (no place, 8 Dec 1792).** A four-line cover note to a minister: Zabłocki sends his report to the King and begs that it be deciphered only by someone fully trusted, so that 'our friend' is not compromised (several words are guesses). It belongs with the 8 Dec despatch.

**No 298 (file 298b) (Berlin, 11 Dec 1792).** The Prussian entry into Poland will not take place: Möllendorff told Hertzberg so flatly last Sunday (bounded guess), and the two are old friends, so Zabłocki takes it as certain. He refers back to Brühl's explanation of the retreat, already sent. In Berlin a man named de Tourville, once at Warsaw, was taken to Spandau for an illicit correspondence with Pétion; the police have set up a mounted night patrol; seditious prints in German, signed in Dumouriez's name, were again found in the streets.

**No 300 (Berlin, 18 Dec 1792).** Prince Sacken explains his advice of No 296: the suspicion in Berlin about the King of Poland's sincerity in acceding to the confederation came from abroad, not from Warsaw, and has died away. Mr de Toll's departure for Warsaw is still unsettled; he hesitates, and seems to be waiting to know whether Count Potocki at Stockholm (surname on a T value read as Potocki) has obtained his recall.

## The 297/298 numbering

- Three pieces carry the dates 4, 8 and 11 Dec. The first has a clear "No. 297.", the third a clear "Nro. 298."; the second has a damaged "N. 29x." (7 or 8, per the transcription header).
- The text fixes their order. No 297 (4 Dec) says Count Charles Brühl will explain the points in the King's orders of a November date left blank. The 8 Dec despatch opens with Brühl having just explained the orders "du 10 Novembre", and dates itself again by "avant-hier le 6". No 298 (11 Dec) says the King will have read "l'explication que Charles [Brühl] m'a donnée sur la retraite subite des armées combinées", which is the 8 Dec text.
- So the 8 Dec despatch is a despatch of its own, written between No 297 and No 298. The text does not state its number. Either 297 or 298 was used twice; the reading cannot say which.
- The slip of 8 Dec is a cover note to a minister sent with "mon rapport au Roi", asking for a trusted decipherer so that "notre ami" is not compromised. It fits the 8 Dec despatch, which rests on Brühl's confidences (that "notre ami" is Brühl is the editor's inference). It shows the 8 Dec report travelled by a side channel with special handling. That may be why its number is out of series; the slip does not say so.
- What would settle it: the abraded digit on s409R, and any register or docket number on the Warsaw side. Neither was looked at here.

## Guesses that recur

20 groups without a key value take the same guess in two or more pieces of this batch.

| group | guess | class | despatches |
|---|---|---|---|
| 35 | -hui- / huit | B | 8 Dec, 298 |
| 175 | -juste / juste | B | 294, 297 |
| 376 | Mardi | B | 294, 296 |
| 472 | Małachowski | B | 297, 8 Dec |
| 516 | net- | B | 296, 298 |
| 1028 | quantité | B | 294, 297 |
| 1073 | rappel / rappel- | B | 294, 300 |
| 1134a | -ré- / re- | W | 293, 8 Dec |
| 1172 | retraite | W | 8 Dec, 298 |
| 1271 | -sel | B | 293, 296 |
| 1336 | somme- | B | 296, 8 Dec |
| 1610a | veille | B | 293, 8 Dec |
| 1616 | -vers- | B | 294, 8 Dec |
| 1712 | vous | B | 293, 8 Dec |
| 2042 | -le / le | W | 293, 296 |
| 2227 | -belle / Belle / belle | B | 293, 296, 8 Dec |
| 2242b | Br- | B | 8 Dec, 298 |
| 2378 | chemin / chemin- | B | 296, 8 Dec |
| 2484c | cor- | B | 293, 8 Dec |
| 2880 | Dimanche | B | 297, 298 |

59 groups take a guess here that an earlier batch (1, 2 or 3a) already made for the same group. These are the first candidates for a key update, after a check against the scans.

| group | guess here | despatches here | same guess earlier in |
|---|---|---|---|
| 35 | -hui- / huit | 8 Dec, 298 | 270 |
| 175 | -juste / juste | 294, 297 | 264, 273 |
| 252 | -len- | 293 | 279 |
| 376 | Mardi | 294, 296 | 270, 274, 282 |
| 472 | Małachowski | 297, 8 Dec | 285 |
| 516 | net- | 296, 298 | 260, 275 |
| 626c | off- | 8 Dec | 268 |
| 721 | parce | 8 Dec | 248, 258 |
| 754 | perm- | 293 | 260, 262, 264, 272, 274 |
| 816 | pourquoi | 292 | 271 |
| 824b | pouv- | 292 | 264 |
| 845 | prêt | 8 Dec | 268, 272, 274, 279 |
| 882 | publi- | 293 | 274 |
| 1031 | quatre | 293 | 260, 264, 280 |
| 1073 | rappel / rappel- | 294, 300 | 264, 280 |
| 1081 | recevoir | 292 | 270 |
| 1134 | ren- | 8 Dec | 248, 259, 263, 265, 266, 269, 270 |
| 1172 | retraite | 8 Dec, 298 | 268 |
| 1220 | ruine | 296 | 279 |
| 1251 | sang- | 296 | 248, 286 |
| 1253 | satisf- | 300 | 260, 273 |
| 1271 | -sel | 293, 296 | 268, 269 |
| 1336 | somme- | 296, 8 Dec | 248, 260, 274, 286 |
| 1374d | -sta- | 293 | 261, 262, 266, 270, 279, 286 |
| 1432 | -ski | 293 | 259, 275 |
| 1451 | -tro- | 298 | 266 |
| 1485 | tir- | 292 | 284 |
| 1581 | vu | 296 | 258, 260, 266, 279, 285 |
| 1610a | veille | 293, 8 Dec | 272 |
| 1616 | -vers- | 294, 8 Dec | 258, 262, 263, 264 |
| 1712 | vous | 293, 8 Dec | 286 |
| 2006 | -as- | 296 | 273 |
| 2050 | afin | 293 | 260 |
| 2074a | ami | slip | 262 |
| 2084 | année | 297 | 260, 290 |
| 2161 | autenti- | 292 | 258 |
| 2328 | -cer | 8 Dec | 260, 279 |
| 2341 | chacun- | 293 | 285 |
| 2378 | chemin / chemin- | 296, 8 Dec | 260 |
| 2415 | commande- | 293 | 249annex, 262, 263, 268, 275, 279 |
| 2446 | congé- | 292 | 269 |
| 2484c | cor- | 293, 8 Dec | 288 |
| 2486 | correspond- | 298 | 269 |
| 2780 | démontr- | 8 Dec | 264 |
| 2827 | dévoue- | 297 | 261 |
| 2831 | -dict- | 297 | 262, 263 |
| 2853 | donné | 296 | 259, 285 |
| 2880 | Dimanche | 297, 298 | 269, 271, 273 |
| 3062 | employé | 292 | 264, 265, 279 |
| 3078 | -ente | 297 | 280 |
| 3100 | entendre | 292 | 268, 271, 275, 279, 284 |
| 3106 | entreprise | 294 | 286 |
| 3214 | facile- | 293 | 258, 271, 289 |
| 3216b | facti- | 293 | 258 |
| 3223 | famille | 8 Dec | 290 |
| 3246 | fils | 296 | 260, 261 |
| 3276 | frais | 8 Dec | 280 |
| 3401 | 1 | 294 | 290 |
| 3415 | 14 | 293 | 266, 272 |

4 groups take a guess here that differs from an earlier batch's guess for the same group. Some differ only in form (the same syllable spelt two ways, as prè- / prêt); where the words differ, both cannot be right unless the group has two values.

| group | guess here | despatches here | earlier guess | earlier despatches |
|---|---|---|---|---|
| 845 | prêt | 8 Dec | -prè- | 263 |
| 1031 | quatre | 293 | jours | 279 |
| 1580 | -vo- | 8 Dec | vœ- | 273, 279 |
| 2277 | -cclé- | 296 | -cle- / Clè- | 258, 271, 280 |

## Main candidates for key review

Each reading file lists its own in section 5. The ones that recur or matter most:

- 1010 "-cki" (T) follows "Mr Ignace", "Mr Szczęsny" and "le Comte .. à Stockholm" (Nos 297, 300): Potocki, as batch 1 proposed from No 262.
- 2383 "cher-" (T) reads as chez three times in No 296. 2771 "délai" (T) stands where dans is wanted (8 Dec) and where a participle is wanted (No 293). 2451 "connoiss-" (T) stands once where dans is wanted (No 293).
- 3165 "expédi-" (T) reads as exhort- (No 294). 1266 "con-" (T) reads as secret (No 298). 2385 "frère" (T) reads as chiffre (slip). 1333c "tribu" (T) reads as -sol- (8 Dec). 3051 "Electo-" (T) reads as elle (No 293). 1338 "trouppes" (T) reads as sond- again (8 Dec).
- 3373 "[?]" (T) is a question mark twice in No 293. 147 "ici" (T) is Juillet, 2223 "beau" (T) is Bas-, 2375 "avoir" (T) is château, 1143 "répondu" (T) is répan-: each the other value already on record.
- Under-letter codes with no entry of their own, decoded through the bare number: 2243a and 2257e (Bru-, not but / Brunswick), 22c (an h-syllable, not hier), 2805c (désa-), 2704e (coû-), 2766b (défa-), 752p (per-).
- Brühl is spelt 2243a or 2242b or 2257e + 22c or 32c or 35 or 1 + an l-group, six times in Nos 297, 298 and the 8 Dec despatch.
- 411 "-ment" (S) stands three times where j' or même is wanted (Nos 297, 300). 464 "mouvement" gives Du-mou-ri-er twice and stands once for mon: its value is rather mou-.
- S/P values one digit from the word wanted: 137 for 1037 quelque, 1204 for 1207 Roi (No 292); 2066 for 2060b -ain (No 293); 1051 for 1053 -r (No 296); 800 for 880 Prussien, 464 for 454 mon (No 298); 742 for 741 pas, 2167 for 2170 avec (No 300); 616 for 613 objet, 2724 for 2734 de, 666 for 636 ont (8 Dec). These may be slips in the original or in the transcription; the scans were not looked at for this reading.
- Doubtful groups read with one digit changed (D2), all worth a look on the scans: 852 as 832, 614 618 as 674 678 (No 292); 2438 as 2458 (No 293); 1035 as 1055, 2221 as 3221 (No 294); 1784 as 784 (No 296); 3174 as 374 (No 297); 1613a as 1615a, 270a as 370a (8 Dec); 1701 as 1711, 1044 as 1054 (No 298); 2411 as 2441, 1506 as 1576, 2785 as 2783 (No 300).
- The gazette Nesselrode wants is "de 3311 -ve" in No 293 and "de ?3341 -ve" in No 294. One of the two is wrong; the name is not recovered.
- 621 (No 294), 35 (Nos 296, 298, 8 Dec), 1485 (No 292 tir-, 8 Dec where -tion is wanted), 2042 (le, Nos 293, 296) and 1134a (re-, Nos 293, 8 Dec) need a decision with the earlier batches in view.

## Limits

- The reading was made from the decode and the transcription, not from the images.
- Names are given as the text spells them. Where a name rests on a guess or on a T value (Wesel, Amérique, Małachowski, Potocki, Brühl, Belle-vue, Rheinsberg, Tourville, Murray as "Me-rai", Mons for the miscoded "Mr"), the tag or the notes show it. These identifications lean on general knowledge of the period and were not looked up.
- Weekdays (Tuesday 30 Oct, Sunday 2 and 9 Dec 1792) are the editor's reckoning, not checked against a calendar source.
- Clear passages in the originals of Nos 292, 293, 294, 296, 300, the 8 Dec despatch and the slip were not transcribed and are not part of this reading; section 4 of each file gives their opening words from the transcription header. Nos 297 and 298 have none.
