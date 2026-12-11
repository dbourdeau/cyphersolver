# Zabłocki, Berlin 1792: reading of twelve newly decoded cipher despatches (batch B3a, Nos 274 to 291)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

**Bottom line.** All twelve despatches (28 July to 9 October 1792: Nos 274, 275, 279, 280, 282, 284, 285, 286, 288, 289, 290, 291) now have a running French text and an English translation. 5498 of 6289 word groups (87.4%) are read from S/P key values. 385 more rest on tentative (T) values. Of the 406 gaps, 326 carry a guess shown in angle brackets and 80 are left open. The guesses are not readings. No clear copy is known to this project, and no person has checked the key or this reading group by group.

Files: `READING_No274.md`, `READING_No275.md`, `READING_No279.md`, `READING_No280.md`, `READING_No282.md`, `READING_No284.md`, `READING_No285.md`, `READING_No286.md`, `READING_No288.md`, `READING_No289.md`, `READING_No290.md`, `READING_No291.md`. Inputs were read only: the decodes in `<workdir>/zablocki1780/stamp_decode_b2_part3/` (Nos 274, 275) and `stamp_decode_b3_fix2_114612/` (the other ten); the transcriptions in `stamp_read_b2_final/` (Nos 274, 275), `stamp_read_b3_279/`, `stamp_read_b3_zab_read_b3_w1_113959/` (280, 282), `w2_114045/` (284, 285), `w3_114132/` (286, 288), `w4_114221/` (289, 290) and `w5_114316/` (291); `key_v6_3.tsv`; and the readings of batches 1 and 2 in `<workdir>/zab_reading_b1/` and `<workdir>/zab_reading_b2/`. No outside source was consulted.

Check tool: `python3 -I build.py` recounts every despatch from the transcription and the key, compares with the two `COVERAGE.tsv` files, and checks that every gap in the decode appears exactly once in the French and once in the English, either as a tagged guess or as an open group, that every T group is either marked ° or replaced by a tagged guess, and that every clear-text mark in the transcription lines appears in both texts. Result: validation: no errors. There is no project checker for a reading of this kind; `_check_writeup.py` and `_check_profile.py` were not run, because no target folder, page or profile was touched.

## Counts per despatch

| despatch | date | groups | marks | word groups | S/P read | T used | gaps | guesses B | guesses W | doubtful D | doubtful D2 | guesses in all | left open | S/P share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No 274 | Berlin, 28 Jul 1792 | 746 | 58 | 688 | 618 | 34 | 36 | 25 | 0 | 5 | 0 | 30 | 6 | 89.8% |
| No 275 | Berlin, 31 Jul 1792 | 575 | 46 | 529 | 458 | 35 | 36 | 25 | 3 | 2 | 0 | 30 | 6 | 86.6% |
| No 279 | Berlin, 14 Aug 1792 | 815 | 59 | 756 | 651 | 58 | 47 | 22 | 2 | 11 | 2 | 37 | 10 | 86.1% |
| No 280 | Berlin, 18 Aug 1792 | 797 | 59 | 738 | 674 | 29 | 35 | 18 | 1 | 9 | 4 | 32 | 3 | 91.3% |
| No 282 | Berlin, 25 Aug 1792 | 68 | 3 | 65 | 57 | 6 | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 87.7% |
| No 284 | Berlin, 4 Sep 1792 | 307 | 22 | 285 | 252 | 17 | 16 | 4 | 0 | 5 | 1 | 10 | 6 | 88.4% |
| No 285 | Berlin, 8 Sep 1792 | 378 | 24 | 354 | 296 | 21 | 37 | 8 | 1 | 12 | 7 | 28 | 9 | 83.6% |
| No 286 | Berlin, 11 Sep 1792 | 609 | 35 | 574 | 480 | 37 | 57 | 26 | 2 | 19 | 1 | 48 | 9 | 83.6% |
| No 288 | Berlin, 18 Sep 1792 | 525 | 30 | 495 | 437 | 31 | 27 | 5 | 0 | 13 | 1 | 19 | 8 | 88.3% |
| No 289 | Berlin, 22 Sep 1792 | 546 | 32 | 514 | 449 | 35 | 30 | 10 | 3 | 12 | 2 | 27 | 3 | 87.4% |
| No 290 | Berlin, 2 Oct 1792 | 341 | 27 | 314 | 269 | 18 | 27 | 9 | 0 | 2 | 1 | 12 | 15 | 85.7% |
| No 291 | Berlin, 9 Oct 1792 | 1042 | 65 | 977 | 857 | 64 | 56 | 20 | 2 | 23 | 6 | 51 | 5 | 87.7% |
| **All twelve** | | 6749 | 460 | 6289 | 5498 | 385 | 406 | 174 | 14 | 113 | 25 | 326 | 80 | 87.4% |

Classes: B = bounded guess, key order and sentence agree. W = sentence guess, key order only approximate. D = doubtful group in the transcription whose key value, digits as read, fits. D2 = doubtful group read with one digit changed. Left open includes the opening and closing groups that have no place in the sentence.

Sums, written out:

- Groups: 746 + 575 + 815 + 797 + 68 + 307 + 378 + 609 + 525 + 546 + 341 + 1042 = **6749**. Marks: 58 + 46 + 59 + 59 + 3 + 22 + 24 + 35 + 30 + 32 + 27 + 65 = **460**.
- Word groups: 688 + 529 + 756 + 738 + 65 + 285 + 354 + 574 + 495 + 514 + 314 + 977 = **6289** (= 6749 - 460).
- Read from S/P: 618 + 458 + 651 + 674 + 57 + 252 + 296 + 480 + 437 + 449 + 269 + 857 = **5498** = 87.4% of 6289.
- T used: 34 + 35 + 58 + 29 + 6 + 17 + 21 + 37 + 31 + 35 + 18 + 64 = **385** (36 of them replaced by a guess because the T value breaks the sense).
- Gaps: 36 + 36 + 47 + 35 + 2 + 16 + 37 + 57 + 27 + 30 + 27 + 56 = **406**.
- Guesses: B 174 + W 14 + D 113 + D2 25 = **326**. None is counted as read.
- Left open: 6 + 6 + 10 + 3 + 0 + 6 + 9 + 9 + 8 + 3 + 15 + 5 = **80** (39 inside a sentence, 41 opening/closing groups).
- Check: 5498 + 385 + 326 + 80 = 6289 (= 6289).

"S/P share" is the same figure as `SP_share` in the decode's `COVERAGE.tsv`. It is a count of groups with a strong or probable key value, not a measure of how much reads as sense: 54 places in the French texts carry ‡, where an S/P value breaks the sense. The project's read bar (95% of tokens read as sense, measured) was not measured here.

Four of the 39 groups left open inside a sentence are not cipher groups: a dash written in the line in Nos 279, 285, 286 and 290 is counted as a group by the decode, and is carried as `[--]` so that the counts agree with `COVERAGE.tsv`.

## Gist of each despatch

**No 274 (Berlin, 28 Jul 1792).** Rumours of a Prussian cordon on the Polish frontier go on. Zabłocki had denied them on 16 June; he can no longer be as sure, but thinks more is said than is true, and gives two examples of harmless orders blown up into a Polish expedition (General Möllendorf's equipage, a remount of horses in Silesia). Prince Louis of Württemberg is little esteemed in Berlin and is to be made to account for the sums he left unsettled in Poland. The Emperor and the King of Prussia met at Mainz, not Aschaffenburg. Postscript: Lucchesini reported a troop movement towards Mława; the Cabinet Ministry was surprised and knows of no cordon.

**No 275 (Berlin, 31 Jul 1792).** Danzig. The Prussian Resident demands duty-free passage for 2,500 measures of grain to be shipped to Holland for the Prussian armies. The Magistrat holds that the convention with Berlin does not cover it. Asked for advice, Zabłocki told the Danzig agent to state the town's rights, grant the passage, and insist that the requisition come under the Cabinet Ministry's own signature, so that the commissioners cannot trade on it. The King of Prussia is expected back from the army by the 6th; Zabłocki thinks the Duke of Brunswick wants him away.

**No 279 (Berlin, 14 Aug 1792).** The renewal of the Russo-Prussian alliance is held up, and by the Empress, who proposed it. The new draft is said to bind Berlin to stay out of Polish affairs and leave Russia a free hand, which would explain Prussia's indifference to Polish appeals. Count Bernstorff (name on two guesses) is trying to learn whether Danzig is again in play. The Prince de Sacken, back from Frankfurt, sends the King his good wishes. At Leipzig he found three Potocki and Mr Sołtan, who have taken a house together; Stanislas speaks harshly of the King. Lucchesini is leaving Warsaw and Buchholtz is about to go there.

**No 280 (Berlin, 18 Aug 1792).** Why the Duke of Brunswick's declaration renounces conquests: the French Princes at Coblenz were asked to consent to the cession of Alsace and Lorraine and refused, saying they would rather throw themselves into the arms of the National Assembly. England would not allow a conquest in any case. A letter from Prince Jabłonowski for the King, said to ask for his recall, is forwarded. Zabłocki asks that the change not harm him and that his long service earn him a better salary. Buchholtz's pay for the Warsaw post: twelve thousand écus and four thousand more for equipages.

**No 282 (Berlin, 25 Aug 1792).** Four lines. Lucchesini left Berlin last Tuesday after a stop of 24 hours. Buchholtz says he is going to Pyrmont; Zabłocki thinks he has gone straight to the King of Prussia.

**No 284 (Berlin, 4 Sep 1792).** Schulenburg has denied the report that he asked to resign, but his quarrel with Bischoffwerder will break out sooner or later. The Russo-Prussian treaty is concluded: the article on Poland stipulates the integrity of its provinces and possessions and, Zabłocki is assured, an increase of the Polish army. A second short cipher passage, set inside clear text on La Fayette's arrest, gives the supposed reasons for a step taken by the Duke of Brunswick towards the officers of La Fayette's staff; the step itself is in the clear text, which was not transcribed.

**No 285 (Berlin, 8 Sep 1792).** Talk of a Russian corps against France continues, without substance. Twenty-two wagons left for the army with a million and a half écus; the Berlin public resents the cost. Zabłocki refers to his official report on the ratification of the Russo-Prussian treaty and on the answer of England and Holland to the invitation to join the Vienna-Berlin alliance.

**No 286 (Berlin, 11 Sep 1792).** The King's letter for General Heymann goes through Madame Charles Brühl. Vienna and Berlin are undecided how to proceed after 10 August in Paris; the King of Prussia is said to have called Breteuil to his camp and to favour an English-style constitution with two chambers. Alopeus has sent a courier to Petersburg. Mr Grabowski and the Starost Radziszewski are in Berlin with their wives and a Princess; Grabowski spoke with moderation of the King's accession to the confederation of Targowica, the women did not. They go on to Leipzig, where Ignace Potocki is waiting.

**No 288 (Berlin, 18 Sep 1792).** The Empress means to marry her grandson Alexander to one of the twin Princesses of Baden; both are to go to Riga. Schulenburg left the army on the 8th because of Bischoffwerder. A French dentist named Lévêque was arrested at the King's army and confessed he had been engaged to poison the King of Prussia. Postscript: the National Assembly has sent a deputation to the Prussian camp to ask for peace; talks are to open on Breteuil's two-chamber plan, and Spielmann is on his way there.

**No 289 (Berlin, 22 Sep 1792).** Zabłocki has translated the first article of the Lithuanian confederation's act and the oath prescribed to the palatinates, to correct false ideas in Berlin about the royal authority; the Prince de Sacken will have it read at court. A soldier of distinction told him a Russian corps of 16 to 20 thousand could be fed from magazines once it reached Silesia. Berlin still expects Paris to fall, but the military speak of ill feeling between the Austrian and Prussian commanders. Lucchesini has been summoned in haste by the King and is expected to become Prussian ambassador in France.

**No 290 (Berlin, 2 Oct 1792).** Zabłocki asks the King to read his full report to the Vice-Chancellor on the affair of a Mr Oko..w (one syllable open) and the municipal judge Buchholtz, brother of the Prussian envoy. Berlin expects no further attempt on the life of Louis XVI. Count Nesselrode, less hostile to Poland than Alopeus, asks for a file of the French gazette of Warsaw. La Fayette's flag and sword have been brought to Berlin and are much mocked. Zabłocki is without money.

**No 291 (Berlin, 9 Oct 1792).** Why Schulenburg really left the King's camp: he learnt from a Frankfurt banker of an order to pay 600,000 écus to the French Princes, of which he knew nothing; Bischoffwerder denied knowing of it, and the order turned out to be countersigned by Bischoffwerder. A man named Pontarrier, posing as an émigré, was caught at the Princes' quarters with poison and sent to the fortress of Luxembourg. The allied commanders have negotiated with the French generals. Zabłocki pleads for his post: the Berlin mission is the hardest and the cheapest, but the brother of Mr Szwykowski is commissioner-examiner in the Department of Foreign Affairs, so he expects difficulties.

## Key review 1: groups without a key value guessed here and in an earlier batch

52 groups that have no key value carry a bounded or sentence guess in batch 1 or batch 2 and again here. In 50 the guesses are the same word or syllable; in 2 they differ. The agreeing ones are the first candidates for a key update, after a check against the scans. These guesses were made with the earlier lists in hand, so the batches are not independent witnesses: what counts is whether the earlier value makes sense in the new sentence.

| group | batch 1 | batch 2 | batch 3a | despatches in 3a | same? |
|---|---|---|---|---|---|
| 85a | - | inclus- (273) | inclus- | 286 | yes |
| 274 | Lithuanie (262) | Lithuanie (266) | Lithuanie | 286, 289 | yes |
| 376 | - | mardi (270) | mardi | 274, 282 | yes |
| 437 | - | modér- (264) | modér- | 286 | yes |
| 513 | néglig- (259) | - | néglig- | 279, 291 | yes |
| 516 | net- (260) | - | net- | 275 | yes |
| 545 | -ns (260) | - | -ns | 279 | yes |
| 548 | numéro (258, 261) | numéro (273) | numéro | 289 | yes |
| 625 | offici- / officier (248, 260) | officier / officiers (266, 273) | officiers | 284 | yes |
| 682 | pla- (260) | -pla- (268) | pla- | 280 | yes |
| 754 | perm- (260, 262) | perm- (264, 272) | perm- | 274, 291 | yes |
| 845 | - | -prè- / prêt- (263, 268, 272) | prêt / prêt / -prét- | 274, 279 | yes |
| 862 | procur- (259) | - | procur- | 280, 290 | yes |
| 1031 | quatre (260) | quatre (264) | quatre | 280 | yes |
| 1073 | - | rappel (264) | rappel | 280 | yes |
| 1111 | réflexions (262) | - | réflexions | 290 | yes |
| 1134 | ren- (248, 259) | ren- (263, 265, 266, 269, 270) | ren- | 291 | yes |
| 1172 | - | retraite (268) | retraite | 291 | yes |
| 1251 | sang (248) | - | sang- | 286 | yes |
| 1300 | serment (262) | - | serment | 289 | yes |
| 1333e | Sol- (260) | - | sol- | 274 | yes |
| 1336 | somme (248, 260) | - | somme | 274, 286, 291 | yes |
| 1345 | - | souff- / souffr- (269, 271) | souffr- | 275, 291 | yes |
| 1374d | Sta- / sta- (261, 262) | -sta- (266, 270) | Sta- | 279, 286 | yes |
| 1374e | -st- / St- (248, 260) | st- (263) | St- | 291 | yes |
| 1432 | -ski (259) | - | -ski | 275 | yes |
| 1476 | - | -tesse (271) | -tesse | 275 | yes |
| 1580 | - | vœ- (273) | vœ- | 279 | yes |
| 1581 | vu (258, 260) | vu (266) | vu | 279, 285 | yes |
| 1584 | - | -vri- (263) | -vri- | 275 | yes |
| 1617 | veuille (260) | - | veuille | 290 | yes |
| 1622 | Vice (248) | Vice (270, 271) | Vice | 274, 290, 291 | yes |
| 1752 | Wurtemberg (261) | Wurtemberg (266, 267) | Wurtemberg | 274 | yes |
| 1775 | yeux (248) | - | yeux | 291 | yes |
| 2025b | accomp- (259) | accomp- (269) | accomp- | 286 | yes |
| 2084 | année (260) | - | année | 290 | yes |
| 2215 | - | brè- (271) | Bre- | 286 | no |
| 2276 | -cla- (258) | -cla- (263) | cla- | 291 | yes |
| 2277 | -cle- (258) | -cle- (271) | Clè- | 280 | no |
| 2328 | -cer (260) | - | -cer | 279 | yes |
| 2408 | - | Collège (265, 269) | Collège | 274 | yes |
| 2415 | commande- (249annex, 262) | commande- (263, 268) | commande- | 275, 279 | yes |
| 2427 | compt- (248, 258) | compt- (266, 273) | compt- | 274, 275, 280 | yes |
| 2717 | Chreptowicz (248) | Chreptowicz (270, 271) | Chreptowicz | 274, 290, 291 | yes |
| 2873 | - | Dannemarc (269) | Dannemarc | 279 | yes |
| 3062 | - | emplo- (264, 265) | emplo- | 279 | yes |
| 3100 | - | enten- (268, 271) | enten- | 275, 279, 284 | yes |
| 3140 | étoient (248) | étoient (273) | étoient | 279, 291 | yes |
| 3214 | facile- (258) | facile- (271) | facile- | 289 | yes |
| 3236 | femme (260) | femme (263) | femme | 286, 291 | yes |
| 3263 | fonction (261) | - | fonction | 291 | yes |
| 3426 | 24 (248) | 24 (265) | 24 | 282 | yes |

Groups left open in one batch that occur in another:

| group | batch 1 | batch 2 | batch 3a |
|---|---|---|---|
| 35 | - | huit- (270) | open (279, 291) |
| 252 | open (260) | open (263) | lent- / -lent (279) |
| 583 | -on (260) | - | open (286) |
| 1081 | - | recevoir (270) | open (274) |
| 1348 | - | Sour- / sour- (270, 273) | open (291) |
| 1357 | open (248) | - | open (286) |
| 2378 | chemin (260) | - | open (274) |
| 2408 | - | Collège (265, 269); open (263) | Collège (274) |
| 2767 | défi- (248) | - | open (291) |
| 3275 | - | open (266) | open (290) |

## Key review 2: new guesses that recur inside this batch

4 further groups without a key value take the same guess in two or more despatches of this batch.

| group | guess | class | despatches |
|---|---|---|---|
| 535 | n'ont | B | 274, 291 |
| 1315 | sistème | W | 279, 286 |
| 1628 | vingt | W | 280, 285, 289 |
| 2787 | dépense | B | 275, 285 |

## Key review 3: T values replaced by a guess

36 T groups (25 different codes) were replaced because the tentative value breaks the sense. The last two columns show the same code replaced in batches 1 and 2. The batch 2 values for 21, 1010, 1171, 1736 and 2114 were known when this batch was read. Those for 466 (muni-), 1266 (secrét-) and 2242 (bruit) were not looked at beforehand, and the same word was reached here from the sentence and the slot.

| group | key value (T) | read here as | times | batch 3a despatches | batch 1 | batch 2 |
|---|---|---|---|---|---|---|
| 21 | -eu- | heure / heures | 2 | 279, 282 | - | heure / heureu- (263, 265, 266) |
| 171 | o- | jusque | 1 | 289 | - | - |
| 326 | nomm- | magasins | 3 | 285, 289 | - | - |
| 326d | nomm- | Mag- | 1 | 275 | - | - |
| 466 | Mr | muni- | 1 | 290 | - | muni- (270) |
| 582 | -noi- | -oi- | 1 | 288 | - | - |
| 744 | promi- | patriot- | 2 | 291 | - | - |
| 765 | peu | peuple | 1 | 286 | - | - |
| 1010 | -cki | Potock- / Potocki | 3 | 279, 286 | Potocki (262) | Potocki (263, 264, 270, 273) |
| 1155 | -eu | résist- | 1 | 291 | - | - |
| 1171 | retour | retir- | 1 | 291 | - | retir- (268) |
| 1242 | -ti- | sacr- / sacri- | 2 | 279, 289 | - | - |
| 1262a | tant | Sc- | 1 | 291 | - | - |
| 1266 | con- | secrét- | 1 | 280 | - | Secrét- (269) |
| 1351 | très | -u- | 1 | 285 | - | - |
| 1736 | -c | Wi- | 2 | 275, 288 | - | -wi- / Wi- (266, 273) |
| 2114 | -ge- | argent | 2 | 285, 290 | - | argent (263, 266, 271) |
| 2232 | -bon- | bien | 2 | 280 | - | - |
| 2242 | -it | bruits | 2 | 274 | - | bruit / bruits (263) |
| 2375 | avoir | Château | 1 | 275 | - | - |
| 2375c | avoir | -chat | 1 | 274 | - | - |
| 2377a | Chefs | -che- | 1 | 279 | - | - |
| 3158e | exceptions | exce- | 1 | 274 | - | - |
| 3235h | flatt- | Feld- | 1 | 286 | - | - |
| 3354 | gouverne- | grâce | 1 | 279 | grâce (259, 260) | grâce (273) |

## Key review 4: doubtful groups read with one digit changed (D2)

23 different groups in 25 places (two of them stand twice in No 285). Each needs a look at the scan.

| despatch | group as read | read as | remark |
|---|---|---|---|
| No 279 | ?1031 | jours | second digit written over; without it 131 = jour (S); as read 1031 has no key value (quatre in batch 1) |
| No 279 | ?1035 | -ra- | if the doubtful third digit is 5: 1055 = -ra (S); as read = -quelle |
| No 280 | ?362 | mais | last digit written over, 2 and 1 superposed: 361 = mais (S); as read = maison |
| No 280 | ?164 | venu | 164 or 1611: 1611 = -ven- (P); 164 itself has no key value |
| No 280 | ?2835 | donné | third digit 3 or 5: 2855 = donn- (S); as read = difficulté (T) |
| No 280 | ?243 | lo- | last digit 3 or 5: 245 = -lo- (P); 243 has status N |
| No 284 | ?2240 | La | low confidence: second digit doubtful (2 or 1); without the first digit 240 = la (S); 2240 itself has no key value |
| No 285 | ?874 | pour | twice; middle digit 7 or 1: 814 = pour (S); 874 itself has no key value |
| No 285 | ?2113 | arm- | twice (arm-ée); last digit 3 or 5: 2115 = arm- (P); as read = après |
| No 285 | ?2853 | donn- | last digit 3 or 5: 2855 = donn- (S); 2853 itself has no key value (don in batch 1) |
| No 285 | ?3033 | elle | third digit 3 or 5: 3053 = elle (S); as read = éclate- (T) |
| No 285 | ?1305 | tous | second digit 3 or 5: 1505 = tous (S); as read = seul |
| No 286 | ?53 | ici | last digit read as 3: 55 = ici (S); as read = j'ai |
| No 288 | ?2103 | appren- | if the last digit is 5: 2105 = appren- (P); 2103 itself has no key value (applanir in batch 1) |
| No 289 | ?2835 | devien- | third digit written over: 2825 = devien- (P); as read = difficulté (T) |
| No 289 | ?2470 | de la | first digits doubtful: 2770 = de_la (S); as read = continu- |
| No 290 | ?613 | observ- | if the last digit is 5: 615 = observ- (P); as read = objet |
| No 291 | ?93 | j'ai | no digit 9 is used in this hand: 53 = j'ai (S); 93 itself has no key value |
| No 291 | ?2016 | détail | second digit 0 or 8: 2816 = détail (P); 2016 itself has no key value |
| No 291 | ?1327 | -sign- | third digit a loop, 2, 0 or 9: 1307 = -sign- (P); as read = soit |
| No 291 | ?1543 | sort | if the second digit is 3: 1343 = e_sort (T); as read = Thorn (T) |
| No 291 | ?436 | Mr | if the middle digit is 5: 456 = Mr (S); as read = mission |
| No 291 | ?1753 | -wski | if the last digit is 5: 1755 = -wski (P); 1753 itself has no key value |

## Key review 5: groups left open inside a sentence

39 places.

| despatch | group | remark |
|---|---|---|
| No 274 | 2378 | "devenoit nécessaire .. pour faire une remonte"; batch 1 guessed chemin (No 260) |
| No 274 | 3387 | lies in the punctuation run, above 3385; "au bout du compte .. on ne trouve pas bon" |
| No 274 | 749 | sense wants "pas" (741); the slot lies between peine (746) and -pens- (750) |
| No 274 | 1081 | sense wants "que" (1021); batch 2 guessed recevoir (No 270) |
| No 275 | 1555d | before -it after "libre": sense "transit"; 1555 = uniforme in No 267 of batch 2 |
| No 275 | ?1525d | same place as 1555d two lines above; third digit looks like a 2 |
| No 279 | 3470 | a number above quarante (3434a), after "le 3 Mars": the year? |
| No 279 | 35 | after emplo-: an ending or a short word; batch 2 guessed huit- (No 270); status N in the key |
| No 279 | ?2054 | first two digits heavily written over; stands between -che- and cher- |
| No 279 | 218r | 218 = l'; letters p, q, r under three groups in a row; status N in the key |
| No 279 | -- | a long dash written in the line between contre and projet (transcription note); counted as a group by the decode, not a cipher group |
| No 284 | 3468 | a number above quarante (3434a), after "l'an": the year |
| No 285 | 874 | sense wants "pour" (814), as at the two doubtful places |
| No 285 | ?3173 | as read = expos- (P), no sense; last digit 3 or 5, and 3175 has no key value |
| No 285 | 2471 | "..-ri-ot-s à six chevaux": sense "cha-"; the slot lies between continu- (2470) and contre (2472) |
| No 285 | -- | a dash written in the line inside mil-li-on (transcription note); counted as a group by the decode, not a cipher group |
| No 285 | 1806x | 1806 = a; an x under the last digit, possibly a cancelled group |
| No 286 | 3387 | lies in the punctuation run, above 3385; also open in No 274 |
| No 286 | 1357 | sense wants "un" (1557); status N in the key; open in No 248 of batch 1 |
| No 286 | -- | a long dash written in the line after 3235h (transcription note); counted as a group by the decode, not a cipher group |
| No 286 | 3182 | "grand .. de Lithuanie": an office; the slot lies after extreme (3178), before -f (3183) |
| No 286 | 1224 (x2) | twice; the Princess's name: an R proper name after Russ- (1222) |
| No 286 | 583 | with "on or-" the name of the Englishman; batch 1 guessed -on (No 260) |
| No 289 | 3441b | a number above quarante (3434a), after "page" and before 19 |
| No 289 | 1306 | "parce que .. le contenu en est exprimé"; the slot (seul 1305, -sign- 1307) would give seulement |
| No 289 | ?136 | after "remis"; as read = -mis- (T) |
| No 290 | ?2414 | "suppos- .. -er": sense "supplier"; as read = combat (T); third digit uncertain |
| No 290 | 313 | a syllable of the surname o-ko-..-w; end of the L run |
| No 290 | 212 | a K proper name before Kiciński (216): the town of the municipal judge |
| No 290 | -- | a short dash on the line after the paragraph mark (transcription note); counted as a group by the decode, not a cipher group |
| No 290 | 3275 | "son existence ..-t encore le seul moyen": a verb; the slot lies between fourni- (3274) and fra- (3276b); open in No 266 of batch 2 |
| No 290 | 3471a | a number above quarante (3434a), after "année": the year |
| No 290 | 106 | sa-ti-..-que-ment: sense "-ri-" (1060); the slot lies between inform- (105) and ingrat- (107) |
| No 291 | 2767 | "celui .. lui a répondu"; batch 1 guessed défi- (No 248) |
| No 291 | 1348 | "c'est .. donc ces dernières disputes"; batch 2 guessed sour- (Nos 270, 273) |
| No 291 | 3223 | "-em- -i- ..": sense "-gré" (3323); first digit written over; in No 290 the same code fits famille |
| No 291 | 35 | "je remarque .. que"; also open in No 279; sense "ici" (55); batch 2 guessed huit- (No 270) |
| No 291 | 2403 | "dans ces ..": sense "circonstances" (2405); the slot lies between cinq (2402) and circonspection (2404); status N in the key |

## Key review 6: other candidates

Each reading file lists its own in section 5. The ones that recur or matter most:

- 326 / 326d "nomm-" (T): Mag- in Magistrat (No 275) and magasins three times (Nos 285, 289 twice). With batch 1 (magnanime, Magdebourg) the value mag- looks settled for both forms.
- 2114 "-ge-" (T): argent in Nos 285 (twice, once doubtful) and 290, as in batch 2. 21 "-eu-" (T): heure(s) in Nos 279 and 282, as in batch 2.
- 1242 "-ti-" (T): sacri- / sacr- (sacrifices in No 279, sacrée in No 289). 1736 "-c" (T): Wi- (Winspel in No 275, Wintzingerode in No 288); batch 2 had -wi- with low confidence.
- 2375 / 2375c "avoir" (T): Château and -chat (Nos 275, 274). 2242 "-it" (T): bruit twice (No 274). 744 "promi-" (T): patriot- twice (No 291). 1155 "-eu" (T): résist- (No 291). 171 "o-" (T): jusque (No 289). 466 "Mr" (T): muni- (No 290). 582 "-noi-" (T): -oi- (No 288). 1266 "con-" (T): secrét- (No 280). 765 "peu" (T): peuple (No 286).
- 1010 "-cki" (T): Potocki three times as a surname standing alone (No 279; No 286 twice, the second with -a for Potocka); in the signatures of Nos 288 and 290 it is plain -cki.
- 136 "-mis-" (T) is -is again throughout (Louis, marquis, permis, surpris, dentiste, patriotisme). 1564 "-venus" (T) is -us (Alopeus, Sartorius, revenus).
- S/P values that do not fit: 2325 "celui" (P) is cent in Nos 274, 275, 280 (as -cen-) and 291, as in batches 1 and 2; 365 "mal" (P) is mais four times in No 291; 2302d "campagne" (P) is camp six times (Nos 286, 288, 291); 2706 "crain-" (P) stands for cours in No 280; 2703 "Courier" (S) is cou- / coû- (Nos 285, 291); 1044 "quoi" and 1034 "quel" (S) stand for -r- (No 288); 2826 "devoit" is devoir (No 291).
- 1628 (no value): vingt in three despatches (long service of .. years, No 280; .. deux chariots, No 285; 16 jusqu'à .. mille hommes, No 289). The sense is strong; the slot lies before Ville (1634, T), so the order is only approximate.
- 1315 (no value): sistème in Nos 279 and 286 on the sentence; 1315d closes a-ma-nu-en-sis in No 291, which supports sis- for the number.
- 3276 frais (No 280, twice), 2484 cordon (No 274, three times) with 2484c cor- (No 288), 3117 équipage and 3116 épargne (Nos 274, 275), 2787 dépense (Nos 275, 285), 252 lent- / -lent (No 279 twice; open in batches 1 and 2), 535 n'ont (Nos 274 twice, 291), 87r / 87h indé- (Nos 274, 286), 1712 vous (No 286, three times).
- 874 stands three times in No 285 where pour (814) is wanted, twice as a doubtful group. 3033 stands for elle (3053) in Nos 280 and 285 and for éclat in No 288. 2835, doubtful twice, wants donn- (2855) in No 280 and devien- (2825) in No 289. 1037 is -re / ré- in Nos 284, 285 and 291, as in batch 2: the 3 and the 5 are confused in this hand.
- 3078, a closing group everywhere else, stands inside a sentence in No 280 after appar-, in the slot after 3077 -ent: -ente. 1350 "Her-" (T) stands in a closing run in No 284 as in No 261.
- 3382 and 3383 are opening and closing quotation marks (Nos 286, 289); the decode script prints them as ":" and "?". 3374 and 3375 work as brackets in No 291. 3387 (no value, Nos 274, 286) lies in the same run.
- The numbers 3441b, 3468, 3470 and 3471a (page, year, year, year) are left open; 3401 is 1 by the run.

## Limits

- The reading was made from the decode and the transcription, not from the images.
- Names are given as the syllables spell them. Where a name rests on a guess or on a replaced T value (Wurtemberg, Chreptowicz, Lindenowski, Bernstorff, Dannemarc, Potocki, Reitzenstein, Brühl, Breteuil, Małachowski, Wintzingerode, Lithuanie, Clèves, Mława, Buchholtz in No 279, Staroste Radziszewski) the tag shows it. Möllendorf, Lucchesini, Schulenbourg, Bischofwerder, Heymann, Alopeus, Nesselrode, Sartorius, Szwykowski, Grabowski, Sołtan, Elmpt, Spielmann, Lévêque and Pontarrier are spelt out in S/P or T syllables. Who these people were, and the weekday reckoning for "mardi dernier", are the editor's general knowledge and were not looked up.
- Clear passages stand in the originals of Nos 275, 279, 280, 282, 284, 286, 288, 289, 290 and 291. They were not transcribed and are not part of this reading; section 4 of each file gives their opening words as recorded in the transcription header. Nos 274 and 285 are wholly in cipher. In Nos 284, 286, 288 and 289 the cipher depends on the clear text around it.
- Nos 276 to 278, 281, 283 and 287 are not in this batch; the transcription headers record that no header for Nos 276 to 278 or 287 stands in the unit.
- Punctuation groups are rendered freely.
