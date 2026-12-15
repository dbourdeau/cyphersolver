# Zabłocki, Berlin 1792: reading of eleven newly decoded cipher despatches (batch B2, Nos 263 to 273)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

**Bottom line.** All eleven despatches (16 June to 24 July 1792) now have a running French text and an English translation. 5878 of 6501 word groups (90.4%) are read from S/P key values. 352 more rest on tentative (T) values. Of the 271 gaps, 243 carry a guess shown in angle brackets and 28 are left open. The guesses are not readings. No clear copy is known to this project, and no person has checked the key or this reading group by group.

Files: `READING_No263.md`, `READING_No264.md`, `READING_No265.md`, `READING_No266.md`, `READING_No267.md`, `READING_No268.md`, `READING_No269.md`, `READING_No270.md`, `READING_No271.md`, `READING_No272.md`, `READING_No273.md`. Inputs were read only: the decodes in `<workdir>/zablocki1780/stamp_decode_b2_part1/` (Nos 263 to 268) and `stamp_decode_b2_part2/` (Nos 269 to 273), the transcriptions in `<workdir>/zablocki1780/stamp_read_b2_part2/`, `key_v6_3.tsv`, and the batch 1 reading in `<workdir>/zab_reading_b1/`. No outside source was consulted. The request named the batch as June to August 1792; the headers as transcribed run from 16 June to 24 July.

Check tool: `python3 -I build.py` recounts every despatch from the transcription and the key, compares with the two `COVERAGE.tsv` files, and checks that every gap in the decode appears exactly once in the French and once in the English, either as a tagged guess or as an open group, and that every T group is either marked ° or replaced by a tagged guess. Result: validation: no errors. There is no project checker for a reading of this kind; `_check_writeup.py` and `_check_profile.py` were not run, because no target folder, page or profile was touched.

## Counts per despatch

| despatch | date | groups | marks | word groups | S/P read | T used | gaps | guesses B | guesses W | doubtful D | doubtful D2 | guesses in all | left open | S/P share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No 263 | Berlin, 16 Jun 1792 | 1001 | 68 | 933 | 839 | 52 | 42 | 22 | 2 | 5 | 5 | 34 | 8 | 89.9% |
| No 264 | Berlin, 19 Jun 1792 | 951 | 63 | 888 | 806 | 50 | 32 | 19 | 1 | 7 | 4 | 31 | 1 | 90.8% |
| No 265 | Berlin, 23 Jun 1792 | 424 | 34 | 390 | 357 | 18 | 15 | 7 | 0 | 3 | 3 | 13 | 2 | 91.5% |
| No 266 | Berlin, 30 Jun 1792 | 689 | 53 | 636 | 560 | 46 | 30 | 22 | 0 | 5 | 0 | 27 | 3 | 88.1% |
| No 267 | Berlin, 3 Jul 1792 | 302 | 18 | 284 | 260 | 14 | 10 | 5 | 0 | 3 | 1 | 9 | 1 | 91.5% |
| No 268 | Berlin, 7 Jul 1792 | 578 | 46 | 532 | 491 | 24 | 17 | 12 | 1 | 0 | 3 | 16 | 1 | 92.3% |
| No 269 | Berlin, 10 Jul 1792 | 435 | 28 | 407 | 367 | 17 | 23 | 16 | 0 | 5 | 1 | 22 | 1 | 90.2% |
| No 270 | Berlin, 14 Jul 1792 | 560 | 35 | 525 | 465 | 32 | 28 | 19 | 0 | 6 | 1 | 26 | 2 | 88.6% |
| No 271 | Berlin, 17 Jul 1792 | 587 | 42 | 545 | 487 | 30 | 28 | 19 | 0 | 3 | 2 | 24 | 4 | 89.4% |
| No 272 | Berlin, 21 Jul 1792 | 635 | 42 | 593 | 553 | 23 | 17 | 11 | 0 | 3 | 0 | 14 | 3 | 93.3% |
| No 273 | Berlin, 24 Jul 1792 | 824 | 56 | 768 | 693 | 46 | 29 | 19 | 0 | 8 | 0 | 27 | 2 | 90.2% |
| **All eleven** | | 6986 | 485 | 6501 | 5878 | 352 | 271 | 171 | 4 | 48 | 20 | 243 | 28 | 90.4% |

Classes: B = bounded guess, key order and sentence agree. W = sentence guess, key order only approximate. D = doubtful group in the transcription whose key value, digits as read, fits. D2 = doubtful group read with one digit changed. Left open includes the opening and closing groups that have no place in the sentence.

Sums, written out:

- Word groups: 933 + 888 + 390 + 636 + 284 + 532 + 407 + 525 + 545 + 593 + 768 = **6501**.
- Read from S/P: 839 + 806 + 357 + 560 + 260 + 491 + 367 + 465 + 487 + 553 + 693 = **5878** = 90.4% of 6501.
- T used: 52 + 50 + 18 + 46 + 14 + 24 + 17 + 32 + 30 + 23 + 46 = **352** (35 of them replaced by a guess because the T value breaks the sense).
- Gaps: 42 + 32 + 15 + 30 + 10 + 17 + 23 + 28 + 28 + 17 + 29 = **271**.
- Guesses: B 171 + W 4 + D 48 + D2 20 = **243**. None is counted as read.
- Left open: 8 + 1 + 2 + 3 + 1 + 1 + 1 + 2 + 4 + 3 + 2 = **28** (18 inside a sentence, 10 opening/closing groups).
- Check: 5878 + 352 + 243 + 28 = 6501 (= 6501).

"S/P share" is the same figure as `SP_share` in the decode's `COVERAGE.tsv`. It is a count of groups with a strong or probable key value, not a measure of how much reads as sense. The project's read bar (95% of tokens read as sense, measured) was not measured here.

## Gist of each despatch

**No 263 (Berlin, 16 Jun 1792).** The King of Poland's speech of 21 May, printed in the Berlin gazettes, had given Zabłocki some hope; the Berlin Ministry's answer to the Marshal (read as Potocki) ended it. Minister Schulenburg was visibly agitated on the day of the Marshal's second audience. A rumour that Prussian regiments were ordered to cover the frontier in Pomerania and the New March is, on his enquiries, unfounded: no marching order has been given, for or against Poland. Berlin is said to be indignant at Prince Louis of Württemberg's latest conduct. General Heymann was shown the bill of exchange (a gift from the King of Poland, on a bounded guess nine hundred écus) and paid in time before leaving on the 15th; he goes to Coblentz to deal with the French Princes, expects a short war, and says the King of Prussia means well by Poland but is contradicted by his Ministry.

**No 264 (Berlin, 19 Jun 1792).** A bitter despatch. Zabłocki sets out the duplicity of the court of Berlin: its ministers pushed the Diet into hasty steps against Russia, the King of Prussia approved the Constitution of 3 May in his own hand, and now the court disowns its work; Schulenburg even told the Marshal that the King's letter of congratulation did not exist, then blamed Hertzberg for it. A plan for an armed mediation existed and Schulenburg sank it. The Polish mission in Berlin has nothing to do. Prince Jabłonowski has asked for his recall out of weariness; Zabłocki advises a leave of a month or two on grounds of health instead, so that the post is not abandoned.

**No 265 (Berlin, 23 Jun 1792).** Berlin has talked for weeks of the Empress's request to march 16 thousand Russians through Prussian Silesia to the Rhine. The King agreed, the route was drawn up in forty-eight hours and approved, and nothing more has been heard. Zabłocki does not read this as good understanding between Berlin and Petersburg; the coolness between them is also why Prussia will not use its good offices for Poland. The King of Prussia will go to Anspach after all, to meet King Francis, a meeting arranged by Bischoffwerder. The rest of the despatch is in clear and was not transcribed.

**No 266 (Berlin, 30 Jun 1792).** Prince Louis of Württemberg is still in Berlin, abusing Poland and preparing a memoir to justify himself. Lucchesini's declaration at Warsaw clears the King of Prussia of any part in the Prince's conduct, but will not stop the King favouring him. The Prince of Nassau arrived from Petersburg, conferred three hours with Schulenburg, saw the King at Potsdam and left for Coblentz: Russia will give its contingent of 16 thousand men in money, because the troops could not reach the Rhine in time. On Zabłocki's instances the King has had 14 thousand écus (bounded guess) paid to a set of heirs whose name is not read; the assignation went to Mr Matuszewicz.

**No 267 (Berlin, 3 Jul 1792).** A correction: the governor named for Anspach and Bayreuth is not Prince Louis of Württemberg but his father, with a pension of eight thousand écus and his old rank of Prussian Lieutenant General. He leaves shortly to take the homage of those lands; his wife will winter in Berlin with Princess Ferdinand, and the dowager Landgravine of Hesse has come, so the three sisters are together. The King's departure stays fixed for the 10th; the first Prussian regiments are due at Coblentz today. The rest is in clear and was not transcribed.

**No 268 (Berlin, 7 Jul 1792).** General Schlieffen has asked for his discharge because he got no command against France and a junior was preferred. The King offered him the Hessian corps; he declined it as precarious, and the Landgrave of Hesse-Cassel is in any case said to be withdrawing his troops because the three ecclesiastical Electors refused him their votes for an Electoral dignity. Zabłocki reports this because the Diet wants able foreign generals for Poland. Jabłonowski has left for Frankfurt and Zabłocki is in charge. Lucchesini is said to be replaced at Warsaw by Buchholtz. The rest is in clear and was not transcribed.

**No 269 (Berlin, 10 Jul 1792).** A Cabinet despatch for Jabłonowski arrived by express on the 8th and was sent on to Frankfurt unread: the Prince has the cipher with him. Zabłocki warns of the delay if it held orders for Berlin. The King of Prussia took leave of the Berlin garrison through Möllendorff and left Potsdam by Dessau for Anspach or Bayreuth; whether he goes on to Coblentz is very uncertain. The Prince Royal has left with Count Charles Brühl. Prince Louis of Württemberg leaves on Saturday. Schlieffen's discharge has been issued; Denmark (bounded guess) is expected to seek him. The rest is in clear and was not transcribed.

**No 270 (Berlin, 14 Jul 1792).** Zabłocki now thinks the forwarded despatches held orders to be carried out in Berlin, since nothing is yet known there of the arrest of the two Polish gentlemen. A man arrived from Stockholm, whose name is not securely read, offers the Polish government cannon and munitions and a loan of 4 to 6 million livres tournois at 5 per cent; the Polish envoy in Stockholm had sent him to Jabłonowski, who said nothing of it. His petition to the King is enclosed. The King of Prussia stays at Anspach until the 19th and will meet the new Head of the Empire. Today's post brought the Vice Chancellor's orders on the arrest of Bojanowski and Obniski.

**No 271 (Berlin, 17 Jul 1792).** Prince Louis of Württemberg's talk about the Polish crown is meant to impress his creditors; he has left for Coblentz with Count Maucler. The contents of the despatches forwarded to Jabłonowski are still unknown to Zabłocki. The King of Prussia reached Anspach. Many think he will not go on to Coblentz, for fear the French Princes will press him for more money and for fear of an attempt on his life; Zabłocki concludes he will go, briefly. Great care has been taken over the King's table, cellar and personal servants.

**No 272 (Berlin, 21 Jul 1792).** Francis II was crowned at Frankfurt on the 14th (bounded guess from the number run) and meets the King of Prussia at Mainz on the 20th; Schulenburg is ordered there to settle the plan of operations. First reports from Coblentz say the French Princes and the Prussian generals have fallen out at their first meetings. Just before the King left, the Russian envoy Alopeus received the project of a Russo-Prussian alliance; Zabłocki is sure Prussia will accept, on the model of the Austro-Prussian alliance. Alopeus has followed the King to Frankfurt on tacit consent. The rest is in clear and was not transcribed.

**No 273 (Berlin, 24 Jul 1792).** Zabłocki prays for an armistice with Russia. He passes on a warning: the Empress has been told of remarks made about her during the Diet and means personal revenge on their authors, and harm is feared for the Marshal (read as Potocki). Letters are being opened, so he sends under double cover. A plot against the new Emperor was discovered on the morning of his coronation; one accomplice escaped. The two sovereigns will meet at Aschaffenburg, not Mainz. He has circulated the decree against the Polish recruiters whose doings in Lucchesini's courtyard caused the trouble. The Russo-Prussian alliance project is confirmed. The Russian minister Simolin passed through on his way to Aix-la-Chapelle.

## Key review 1: groups without a key value guessed in both batches

39 groups that have no key value carry a bounded or sentence guess in batch 1 and again in batch 2. In 39 the two guesses are the same word or syllable; in 0 they differ. The agreeing ones are the first candidates for a key update, after a check against the scans. The batch 2 guesses were made with the batch 1 list in hand, so the two batches are not independent witnesses: what counts is whether the batch 1 value makes sense in the new sentence.

| group | guess in batch 1 | batch 1 despatches | guess in batch 2 | batch 2 despatches | same? |
|---|---|---|---|---|---|
| 37c | hum- | 259 | hum- | 270 | yes |
| 47 | -ju- | 260 | -ju- | 266 | yes |
| 138 | -ission | 260, 262 | -ission | 264, 272 | yes |
| 274 | Lithuanie | 262 | Lithuanie | 266 | yes |
| 548 | numéro | 258, 261 | numéro | 273 | yes |
| 625 | offici- / officier | 248, 260 | officier / officiers | 266, 273 | yes |
| 682 | pla- | 260 | -pla- | 268 | yes |
| 754 | perm- | 260, 262 | perm- | 264, 272 | yes |
| 1031 | quatre | 260 | quatre | 264 | yes |
| 1134 | ren- | 248, 259 | ren- | 263, 265, 266, 269, 270 | yes |
| 1253 | satisf- | 260 | satisf- | 273 | yes |
| 1272 | selon | 260 | selon | 267 | yes |
| 1334 | sollicit- | 260 | sollicit- | 271 | yes |
| 1374d | Sta- / sta- | 261, 262 | -sta- | 266, 270 | yes |
| 1374e | -st- / St- | 248, 260 | st- | 263 | yes |
| 1581 | vu | 258, 260 | vu | 266 | yes |
| 1607a | -va- | 262 | -va- | 263 | yes |
| 1616 | vers | 258, 262 | -vers- / vers | 263, 264 | yes |
| 1622 | Vice | 248 | Vice | 270, 271 | yes |
| 1733 | w- | 248, 249annex | w- | 265 | yes |
| 1751 | Wurtemberg | 262 | Wurtemberg | 263, 264, 266, 269, 271 | yes |
| 1752 | Wurtemberg | 261 | Wurtemberg | 266, 267 | yes |
| 2025b | accomp- | 259 | accomp- | 269 | yes |
| 2074 | ami | 259 | amis | 263 | yes |
| 2225 | beau / beau- | 248, 260, 261 | beaux | 269 | yes |
| 2276 | -cla- | 258 | -cla- | 263 | yes |
| 2277 | -cle- | 258 | -cle- | 271 | yes |
| 2347 | Chancellerie | 260 | Chancellerie | 265, 272 | yes |
| 2415 | commande- | 249annex, 262 | commande- | 263, 268 | yes |
| 2427 | compt- | 248, 258 | compt- | 266, 273 | yes |
| 2473 | contraire | 258, 259 | contraire | 268 | yes |
| 2717 | Chreptowicz | 248 | Chreptowicz | 270, 271 | yes |
| 2753 | dat- | 248, 259, 260 | dat- | 273 | yes |
| 2831 | -dict- | 262 | -dict- | 263 | yes |
| 3055 | éloigne- | 260 | éloigne- | 266 | yes |
| 3140 | étoient | 248 | étoient | 273 | yes |
| 3214 | facile- | 258 | facile- | 271 | yes |
| 3236 | femme | 260 | femme | 263 | yes |
| 3426 | 24 | 248 | 24 | 265 | yes |

Groups left open in one batch that occur in the other:

| group | batch 1 | batch 2 |
|---|---|---|
| 252 | open (260) | open (263) |
| 314 | open (260) | open (263, 270) |
| 2343 | Chambellan (259) | open (263) |
| 2862 | open (262) | -dresse (269) |
| 3055 | éloigne- (260); open (259) | éloigne- (266) |

## Key review 2: new guesses that recur inside batch 2

14 further groups without a key value take the same guess in two or more despatches of this batch.

| group | guess | class | despatches |
|---|---|---|---|
| 80 | impos- | B | 263, 273 |
| 175 | juste | B | 264, 273 |
| 626b | offr- | B | 268, 270 |
| 845 | -prè- / prêt- | B | 263, 268, 272 |
| 1271 | -sel / sel- | B | 268, 269 |
| 1345 | souff- / souffr- | B | 269, 271 |
| 1348 | Sour- / sour- | B | 270, 273 |
| 2025c | accom- | B | 271, 273 |
| 2408 | Collège | B | 265, 269 |
| 2860 | double | B | 271, 273 |
| 2880 | Dimanche | B | 269, 271, 273 |
| 3062 | emplo- | B | 264, 265 |
| 3100 | enten- | B | 268, 271 |
| 3415 | 14 | B | 266, 272 |

## Key review 3: T values replaced by a guess

35 T groups (21 different codes) were replaced because the tentative value breaks the sense. The last column shows the same code replaced in batch 1.

| group | key value (T) | read here as | times | batch 2 despatches | batch 1 |
|---|---|---|---|---|---|
| 21 | -eu- | heure / heureu- | 4 | 263, 265, 266 | - |
| 75 | immediate | il est | 1 | 273 | - |
| 466 | Mr | muni- | 1 | 270 | - |
| 803 | Pologne | Polonois | 1 | 270 | - |
| 1010 | -cki | Potocki | 7 | 263, 264, 270, 273 | Potocki (262) |
| 1171 | retour | retir- | 2 | 268 | - |
| 1213a | -s | -rôl- | 1 | 273 | - |
| 1266 | con- | Secrét- | 1 | 269 | - |
| 1278 | -z- | sensibi- | 1 | 263 | - |
| 1383 | succède | -vrée | 1 | 264 | - |
| 1473 | -tes | terre | 1 | 268 | - |
| 1612 | vers | vendredi | 1 | 271 | - |
| 1736 | -c | -wi- / Wi- | 2 | 266, 273 | - |
| 2114 | -ge- | argent | 3 | 263, 266, 271 | - |
| 2223 | beau | base | 1 | 272 | - |
| 2242 | -it | bruit / bruits | 2 | 263 | - |
| 2261 | c. | Brze- | 1 | 266 | - |
| 2385 | frère | chiffre | 1 | 269 | - |
| 2712 | curi- | -blo- | 1 | 271 | - |
| 3354 | gouverne- | grâce | 1 | 273 | grâce (259, 260) |
| 3413 | quatorze | 12 | 1 | 268 | 12 (260) |

## Key review 4: other candidates

Each reading file lists its own in section 4. The ones that recur or matter most:

- 1010 "-cki" (T) stands alone as a surname 7 times in this batch (Nos 263, 264, 270, 273) and twice in No 262: the Marshal each time, except in No 270, where it is the Polish envoy at Stockholm. The slot before 1011 Potzdam fits Potocki. In the signature of No 273 a doubtful 1010d closes Zabło-cki, so -cki is right for the lettered form.
- 21 "-eu-" (T) reads as heure / heureu- in three despatches (heures twice, heureusement, malheureuse). 2114 "-ge-" (T) reads as argent in three despatches, once in the set phrase "en argent comptant".
- 2223 "beau" (T) reads as base in No 272 and gives no sense in No 269. 1736 "-c" (T) is taken as -wi- / Wi- in two surnames (Matuszewicz in No 266; an unread name in No 273): low confidence.
- 136 "-mis-" (T) is -is again (Louis seven times, partis, permis, caisse), as in batch 1. 1563 "-us" and 1564 "-venus" (T) are both -us (écus, Alopéus, prévenus, tenus, rendus). 2383 "cher-" (T) is chez three times and ch- / che- in Schlieffen and chevaux. 3413 "quatorze" (T) is 12 again; 3415 (no value) is 14 by the number run and by the sense in No 272.
- S/P values that do not fit: 484 "-né" serves as ne throughout; 2325 "celui" (P) is cent twice more (Nos 263, 270); 3278 "Françoise" (P) is François; 121 "interven-" (P) is inter-; 2134 "augment-" (P) is attenti- in No 263.
- Lettered groups with no line of their own in the key fall back in the decode on the bare number, and then read as the opening syllable of that word, not the word: 868c pro-, 3166c ex-, 388d mécon-, 2460c consi-, 713a pai-, 1613a vér-, 3356b gra-, 1201c réu-, 2708c cré-, 385d Mau-, 1168b résu-, 3061c em-, 2130c atte-, 251d Lan-, 2257e Brü-, 2371a Char-. A rule for the decode script, not a change to single values.
- Groups one digit away from the group the sense wants (not marked doubtful in the transcription): 1383 for 1583 (No 264); 3038 for 3058, 3005 for 3065, 3384 for 3304, 3275 for 2275 (No 266); 2802 for 2852, 3013 for 3015 (No 267); 201 for 301, 78 for 68 (No 268); 1204 for 1207 and 276 for 267 (No 272); 444 for 414, 1057 for 1037 (No 273); 1037 for 1057 twice (Nos 266, 268), and twice more as a doubtful group (Nos 264, 265); 2712 for 2212 in the signature (No 271). With batch 1 this makes a pattern: 3 and 5, 0 and 5, and a dropped or added 0 (121 for 1021, 314 for 3014 or 3114, 3027 for 327). They may be slips in the original or in the transcription; the scans were not looked at for this reading.
- 314 (no value) wants "en" in No 263 and in No 260 of batch 1, and "Envoyé" in No 270. 252 (no value) is open in No 263 and in No 260. 2343, guessed Chambellan twice in batch 1, does not take that word in No 263. 3010 fits -ei- in No 271 and not in No 264. 2408 is Collège in Nos 265 and 269; the doubtful 2408 in No 263 is something else.

## Limits

- The reading was made from the decode and the transcription, not from the images.
- Names are given as the syllables spell them. Where a name rests on a guess or on a replaced T value (Potocki, Wurtemberg, Chreptowicz, Matuszewicz, Brzesc, Lithuanie, Neustadt, Maucler, Sources / Forces, Dannemarc, Aschaffenbourg, Hesse-Cassel) the tag shows it. Zwykowski, Schlieffen, Lindenau, Moellendorff, Simolin, Alopéus, Hohenlohe, Bojanowski and Obniski are spelt out in S/P or T syllables. Who these people were, and the weekday checks (8 July 1792 a Sunday, 10 July a Tuesday, 27 June a Wednesday), are the editor's general knowledge and reckoning and were not looked up.
- Clear passages in the originals of Nos 264, 265, 267, 268, 269, 272 and 273 were not transcribed and are not part of this reading; the transcription headers give their first words, quoted in the notes.
- Punctuation groups are rendered freely (the decode gives most of them as a full stop).
