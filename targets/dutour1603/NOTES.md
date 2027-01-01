# Henri IV and Villeroy to the baron du Tour, October 1602 to April 1603 (BnF, Français 20651)

**Status: read in part, open avenues.** 3,154 of 3,482 cipher words in five letters (90.6 %). Readings by Joshua Farrow (warrofua) with Claude and
Gemini, issues #3974, #4131, #4132, #4133, #4134, CC BY 4.0. No person has checked them.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

| letter | leaves | cipher signs | cipher words | whole | share | files |
|---|---|---|---|---|---|---|
| Henri IV, Paris, 5 Oct 1602 | ff. 25r-26v | 1,425 | 425 | 385 | 90.6 % | `*_f25.*` |
| Henri IV, Moulins, 13 Mar 1603 | ff. 60r-62r | 3,031 | 1,071 | 1,020 | 95.2 % | `*_f60.*` |
| Henri IV, Nancy, 4 Apr 1603 | ff. 69r-71r | 3,087 | 1,006 | 905 | 90.0 % | `*_f69.*` |
| Villeroy, Nancy, 4 Apr 1603 | ff. 74r-74v | 1,321 | 448 | 375 | 83.7 % | `*_f74.*` |
| the same letter | ff. 75r-75v (f. 76r is in clear) | 937 | 314 | 269 | 85.7 % | `*_f75.*` |
| Henri IV, Monglat, 14 Apr 1603 | f. 81v | 650 | 218 | 200 | 91.7 % | `*_f81v.*` |

State of ff. 60r-62r: read since 29 December 2026 (1,020 of 1,071 cipher words, 95.2%). The folder stays read in part.

## The four letters added on 26 December 2026 (#4131-#4134)

- **5 October 1602.** Du Tour was coldly received in Scotland. He is to be patient, trust few people, and find out what James is negotiating in Spain.
- **13 March 1603.** Beaumont has asked Elizabeth about a league with James; she took no pleasure in it. The Pope wants all Christian princes ("tous les princes crestiens") to join against
  James in the English succession, and Henri says he has resisted this. Du Tour is to watch the quarrel between James and his wife, and to be careful with the bishop of Vaison.
- **4 April 1603, the King.** Elizabeth is ill. Du Tour is to offer James help in the succession, and to go with him if he leaves for England.
- **4 April 1603, Villeroy.** The same with more colour: "Nous avons icy la puce en l'oreille". The Pope's plan against James was refused by the King.

Elizabeth had died on 24 March (3 April new style). Neither letter of 4 April knows it.

**Key.** The same cipher as f. 81v, written by other clerks, so each letter has its own list of signs with its values and their source: `key_f25.tsv`, `key_f60.tsv`,
`key_f69.tsv` (NEW = a sign name of the second transcription), `key_f74.tsv`, `key_f75.tsv`. G82 = the value stands over the sign on ff. 82r-82v; O81 = from the sense on ff. 81v-82v;
GL = a letter of 1603 over the sign in this letter; OWN = from the words of this letter; TOM = Tomokiyo's table. Sign names are not the same from list to list.
By the lists, G82 covers 1,148 of 1,425 signs on ff. 25-26, 2,559 of 3,031 on ff. 60-62, 2,016 of 3,088 on ff. 69-71, 1,045 of 1,321 on f. 74 and about 800 of 937 on f. 75.
`python3 decode_letters.py transcription_f25.txt key_f25.tsv` gives `raw_f25.txt`, and so on.

**Numbers for names and words** are in `names.tsv` with the reason for each. New in the review of 26 December 2026:

- 26 = *ambassadeur*, 27 = *catholique*, 49 = *ayant*: all three are in [Tomokiyo's table](https://cryptiana.web.fc2.com/code/henryiv.htm#Tour), made from other letters
  (fr. 15972), and fit: "en qualité d'26 ordinaire" (f. 60r), "les 27 de son pays" (f. 70r), "les roys et potentatz 27" (f. 74r), "xxij 49 tousjours favorisé xxvj" (f. 74v).
- lj = *Escosse*. It was "probable" from f. 25. The image shows the same number in four places where the transcription had *ij*, *j*, *L i* or *L 1*:
  "en Angleterre et en lj" (ff. 70r line 9, 74r line 8), "avec Angleterre et l'lj" (f. 74v line 16), "audit pays d'lj" (f. 75v line 5).
- f. 74r line 23: the number is xxj, the Pope, not *ij*: "que le Pape desesperé de la conversion ... pretendoit unir les roys et potentatz catholiques".
  The letter of 13 March says the same of xxj.
- f. 75v line 16: the sign is 20 (*x*), not 2 and *o*: "l'advis de l'extremité de maladie".
- f. 74r line 1: "la [p]uce en l'oreille [f]ort" is the review's reading; two of the signs give another letter.

These places are changed in the transcriptions; on ff. 60r (lines 6 and 20) the contributor's own later reading xxxiiij is put in.

**Second look at the images, 26 December 2026.** The contributor went back to the scans (views 72-74, 87-89), and the review checked each proposed change on the same scans (an AI agent, enlarged crops).

- Taken in, ff. 60-62: *prince* (60r16, the sign LETA), *degrez* (60r31, a cancel sign with two bars), *foy* (60v17), *veulx* (61r28). *Demonstrant* (61r26) and *balencer* (60v33) follow from the signs as they stand; the reading had changed their spelling.
- Not taken in: 60r17/29 (*mefyance*). The sign is a closed 8 with a flat top, not the open 8 of 60r22. 61v19/17 (*apres*): the sign has the tail to the left, as in *premier* on the same line, so it is *p* and not *a*.
- Left open: 60v25/28 (*causes*). It is not 15. A tall stroke runs into the gutter; Bu (*u*) fits, but half of the sign is hidden. With this word the letter would stand at 1,018 of 1,071 (95.05 %).
- The sign 15 where the word needs *u* or *v* (60r18, 60r25, 60r26, 60v26, 61v05, 62r16) is the same 15 as elsewhere (contributor; the review saw it at 62r16 only). These are slips of the clerk and stay holes.
- Taken in, f. 74: *tous* (74r25), *quoy* (74v25). At 74v05 the sign is OU, not EN, so *en* is now a hole. 74r24/3 is probably a hurried LA; it stays a hole.
- Taken in, f. 75v: *a* (line 4), *premieres* (line 7; the sign is the long-tailed m of the list of ff. 60-62, not pq as proposed), *tousjours* (line 12), *grand* (line 13), *moyens* (line 15), *lequel* (line 19).
  In line 13 the number is xxij and not xxj: the King speaks about the Lord Treasurer, not the Pope.

**The number 46** (open on f. 81v) stands again on f. 25r: "ministres dudit 46 d'Escosse". *Royaume* fits both places. It is in no table, so it stays open.
The other 17 open words of f. 81v are slips, blots and unclear signs of that page. These letters do not settle them.

**How the words were counted.** `check_words.py` counts from the markup of the readings; the brackets were set by a script that lays the reading on the raw decode.
A word with one letter that the signs do not give is a hole, also where the word is plain (*ca[u]se*). A passage not read counts as its letters divided by 4.5.
The contributor proposed "read" (about 99 %) for ff. 25-26 and 60-62: that counts plain slips of the clerk as read.

**Fourth look at ff. 60r-61v, 29 December 2026 (Brice Dudout with Claude agents).** The holes were listed and the list hashed before the image was opened. Native scans of views 72-74; f. 62r was not looked at. A second reader (AI agent) saw crops only, without key or reading.

- *Banderoit* (61r20, sign 5). On the image the sign has the square head and short bar of ga (*a*), not the loop of g (*r*). The sign lists had g; they now have ga. The letters of 1603 over the word give *a* as well, and the second reader found that *a* too, "likely"; the shape itself was not put to the second reader. One hole closed.
- *L'avancement* (61r05, signs 14-19). The passage had been set aside. The six signs LA 11 ga mj 57 MENT are plain and not cancelled, and each has its usual value: *lauancement*. The clerk writes the word a second time, after "en procurer l'avancement" one line above. The words are read; the repetition is his. Two holes closed.
- So 1,020 of 1,071 words are whole (95.2 %), and 51 holes are left.
- Looked at and left as holes: 60v09, 60v18, 60v21 (gutter), 60v24, 61r01 *cel[l]e*, 61r05 *[m]on*, 61r26, 61v02, 61v12 and 61v19. The sign gives another letter than the word needs, or cannot be read. The person xxxiiij stays open.
- Not changed: the last sign of 61v22 looks more like 12 (*p*) than a2 (*y*); *partant* follows in clear.

**Ff. 69r-71r, second transcription (27 December 2026).** In the first one eleven sign names each stood for two or three shapes that look alike (399 signs), and only 738 of 1,011 words were whole.
Joshua Farrow, with Gemini, copied the five pages again from the scan (issue #4133) and gave each shape its own name: 144 signs, one value each, 14 signs not named. It replaces the first one, which is in the history of the repository with its table of choices.
What the review did (AI agent):
- The key was put on the signs again: the words marked as whole follow from the output, with two exceptions, now holes: *o[n]t* (70v line 3) and *inpressi[on]s* (70r line 21), where the sign OU gives *ou*.
- Lines 11-21 of f. 69r and lines 5-10 of f. 70v were looked at on the Gallica image. The pairs of shapes are really different: g with a flat top (*a*) and with a loop (*r*); y plain (*r*) and with a wide bowl (*u*); the "repeat" sign with one bar and the "cancel" sign with two. The letters of 1603 written over these lines agree (*favorable*, *congnoistra*, *dignes de nostre amit[ee]*, *d'acquerir*).
- Two names were wrong there. 69r line 21, sign 13, is the cross with two bars, OU: "dure encorres ou dieu en avoyt ... disposé" (changed). 69r line 11, sign 17, has one bar, like the repeat sign, but *conseilz* needs a cancel sign: the word is now a hole.
- So 892 of 1,008 words were whole at that point, where the contributor counted 895. The other lines were not compared.

**Third look, 27 December 2026, evening (Joshua Farrow with Gemini, issue #4133).** All 23 "repeat" and "cancel" signs were judged by the number of bars only: 21 stay, 69r11 is now REP3 (one bar) and 70v06 DEL2 (two bars).
On f. 69r: *lj* (Escosse), *preparatifz*, *effectz* and *que* in lines 8, 11 and 18, and four places where the key already gave the word (*en*, *esmeu*, *voz*, *son endroict*). The review ran the key again and looked at f. 69r lines 6-8, 10-13, 17-18 and 20-22 on the scan: nothing against the changes. The sign 77 (*u* in *ouverture*, *e* in *lettre*) stays as it was. That gives 901 of 1,006.

## The decipherments of 1603 on ff. 72r-73v and 77r (found in the review, 27 December 2026)

Nobody had noted that the volume holds the plain text of both letters of 4 April. Ff. 72r-73v ([Gallica views 85-87](https://gallica.bnf.fr/ark:/12148/btv1b9062224p/f85.item)) are a decipherment of the time of the King's letter, from "Monsieur du Tour la maladie de la Royne d'Angleterre" to "De Nancy le iiij avril 603".
F. 77r (view 90) begins that of Villeroy's letter: "Monsieur nous avons icy la puce en l'aureille fort avant". So the contents of these two letters were deciphered in 1603. The readings here were made without these leaves, which makes them an outside test:

- they have *preparatifz* and *effectz*, *esmeu en Angleterre et en Escosse*, *voz premieres lettres*, *en son endroict*, *ce que je veulx*: every change of the third look that was compared.
- 55 = *besoing* (three places: "qu'il en aura besoing", "avoir besoing", "plus grand besoing de eulx") and 52 = *ainsy* ("ainsy qu'il est advenu"). Both are now in `names.tsv` and in the readings: 905 of 1,006 and 269 of 314 words.
- passages that the signs leave open have these words there: "quil mesadvienne de sa personne", "nayt esmeu", "dont je m'attendz", "suivant les arrestz de commandement", "cordiallement en mon nom", "mon intention est de prester la main". They are not put into the reading, and they stay holes in the count.

Only the pages 72r-73v and 77r were seen, by an AI agent, in a quick reading. They are not transcribed, and f. 77v and the following leaves were not opened.
- The King's news here: du Tour's letter of the last of February came on 27 March; Henri protects "certains prestres Angloix, seculiers contre les Yesuistes"; and somebody has written "en divers lieux" that they trust wholly in him, to make Elizabeth and James suspicious.

**Second transcriptions** (contributor's counts, not repeated here): ff. 25-26 whole, 1,364 of 1,423 signs agree; ff. 60-62, 36 of 157 lines, 819 of 833; ff. 69-71, see above; f. 74r lines 13-18, 154 of 166; f. 75r whole. The copies and difference lists are in the issues.
F. 74v and f. 75v were copied a second time on 26 December 2026 ([second_f74v.txt](second_f74v.txt), [second_f75v.txt](second_f75v.txt)). Compared by script with the first copies, 703 of 708 and 496 of 506 signs agree;
with the corrected copies, 705 and 503.

**Checked with the image in the review** (an AI agent): f. 25v lines 2-5, 7 and 8 against the transcription (about 130 signs, no difference in value), and the places listed above on ff. 60-62 and 74-75. The rest was not compared.

## The letter of 14 April 1603 (f. 81v)

The King writes to his ambassador with James VI of Scotland, eleven days after the death of Elizabeth I. The baron du Tour is to find out, if the
moment is right, whether James still wants a marriage of his eldest son with Henri's daughter, and to ask the sieur de Beaumont first.

### Document

- BnF, Français 20651, ff. 81r-82v; the cipher read here is f. 81v, lines 7-29: [Gallica view 95](https://gallica.bnf.fr/ark:/12148/btv1b9062224p/f95.item), left page.
- Our sweep of 22 Dec 2026 listed the letters of Henri IV and Villeroy to du Tour in this volume as "known key" (views 12-13, 33-35, 72-74, 82-84, 87-89, 96). View 95 was not named.
- 650 signs, 91 shapes ([transcription](transcription_f81v.tsv); [signs only](signs_f81v.txt), for the count); passages in clear stand between the cipher.

### Key

[key_f81v.tsv](key_f81v.tsv): signs for letters (several for each common letter), for syllables and for words, numbers and Roman numerals for words and names;
one kind of sign cancels the sign before it, another repeats it.

The values come from the words written over the cipher in 1603 on the next pages, ff. 82r-82v (76 shapes, 619 signs), and on f. 81v itself (4 shapes, 10 signs).
Ten shapes (20 signs) have a value from the sense only: *luy* (six places), *f*, *tant*, *comme*, *occasion*, and *il, quand, nous, rien, i* once each; 46 (one sign) is open.
Satoshi Tomokiyo had already reconstructed this cipher ("Maupas du Tour 1602-1603", from fr. 15972). The contributor did not use his table.
**Compared on 26 Dec 2026** (his picture henryiv_Tour.png on [henryiv.htm](https://cryptiana.web.fc2.com/code/henryiv.htm#Tour), by an AI agent): it is the same cipher.

- 46 is not in his table, so it stays open.
- Four of the ten values taken from the sense are in it: *luy*, *comme* (60), *il* (W) and, with his question mark, *tant*. They cover 11 of the 20 signs.
- Not in it: *rien, nous, occasion, i*, and the figure 5 for *f*. For the inverted T he has "grand?", here it is *quand*.
- Small differences: the double cross is *faire* in his table and *faict* here; the sign like a pi is *se* there and *si* here; the figure 9 is *c* there and *d* here;
  he takes the 8 with an open top for a null, here it is *y* (one place). The words of 1603 over this letter support the values used here for the first three signs. No count changes.

170 of the 650 signs of f. 81v carry a letter of 1603 ([glosses_f81v.tsv](glosses_f81v.tsv)); 154 agree with the key. The other places are explained in that file and in the reading.

### Reading

[reading.md](reading.md), [English](translation.md). `python3 decode.py` puts the key on the transcription and gives [raw_f81v.txt](raw_f81v.txt); the 29 places where the
reading differs are in [corrections_f81v.tsv](corrections_f81v.tsv).

### What was checked

- The review ran `decode.py`: the output is `raw_f81v.txt`. It counted 650 signs and 91 shapes.
- Lines 14-17, 28 and 29 of the transcription were compared with the Gallica image (about 150 signs): no difference in value.
- Words counted by script: 218 cipher words, 18 with a letter the signs do not give (slip, blot, unclear or empty place) or without a value; 200 are whole, 91.7 %.
  The contributor proposed "read"; under the 95 % bar it is "read in part".
- The contributor made two transcriptions in separate runs: 631 of 650 signs agree ([differences.tsv](differences.tsv)).

No person has checked the signs or the reading.

## Prior work

The decipherments of 1603 on ff. 72r-73v and 77r give the two letters of 4 April in clear (see above). No printing of these letters found by the contributor (Berger de Xivrey VI, Guadet VIII-IX, Kermaingant, Teulet IV-V, CSP Venetian X, the BnF catalogue).
The King's letter to Beaumont of the same day gives the same instruction in short (Laffleur de Kermaingant, *Mission de Beaumont*, 1895, pièces justificatives, p. 109).
Not checked: Teulet's lists under "Maupas" or "Thour", the index of Guadet IX, HMC Salisbury XV, CSP Scotland XIII, BnF fr. 15972-15976, DECODE.

## Transcription doubts

F. 81v (for the other letters see the issues and the marks ? in the transcriptions):

- s29 or s20 (line 9, sign 5) - read: s29 "s"; checked: image, decode, transcription; the top is like s29, the tail is a blotted loop; second reader s20 "r"; "soit" needs s; counted as a hole.
- s77 or s39 (line 9, sign 32) - read: s77 "de"; checked: image, decode, transcription; half lost in the gutter; second reader s39 "l"; "desire" needs de; counted as a hole.
- blot (line 14, sign 27) - read: s13 "o"; checked: image, decode, transcription; second reader nothing; "filz" follows; counted as a hole.
- s88 (line 15, sign 2) - read: a blotted sign taken for "is"; checked: image, decode, transcription; second reader nothing; "filz aisné" stands in the King's letter to Beaumont of the same day; counted as a hole.
- s21 or s40 (line 15, sign 10) - read: s21 "re"; checked: image, decode, transcription; second reader s40 "l", which "fille" needs; counted as a hole.
- s28 (line 17, sign 1) - read: s28 "t"; checked: image, decode, transcription; a single letter, no word found; counted as a hole.
- s04 (line 23, sign 20) - read: s04 "n"; checked: image, decode, transcription; in the gutter, second reader nothing; "personnes"; counted as a hole.
- s35 or s33 (line 25, sign 9) - read: s35 "f"; checked: image, decode, transcription; second reader s33 "c", which "indiscretion" needs; counted as a hole.

All other places where the two transcriptions differ give the same value (`differences.tsv`).

## Remaining gaps

- 46 (ff. 25r, 81v; *royaume* would fit), 24, 23 (*duc* would fit) and the person xxxiiij - blocker: no-key-material
- single letter at line 17, sign 1, and the blots in lines 14 and 15 - blocker: illegible
- ff. 69r-71r: 19 passages not read, 15 signs not named (three of them hidden in the gutter) and single letters - blocker: workable (compare with the decipherment of 1603 on ff. 72r-73v)
- ff. 74r-75v: 27 passages not read - blocker: workable (compare with the decipherment of 1603 from f. 77r on)
- ff. 25r-26v and 60r-62r: about 100 words with a slip of the clerk or a missing sign - blocker: workable (a second copy of the letters)
- f. 81v: 14 words where the clerk's sign gives another letter than the word needs, or none - blocker: workable (a second copy of the letter, if one is in fr. 15972-15976)

## Open avenues

- A second copy of this letter, for the fourteen words with a wrong or missing sign and for 46.
- The decipherments of 1603 on ff. 72r-73v and from f. 77r on, copied line by line: they should settle most of the 46 open passages of ff. 69r-71r and 74r-75v, and the values of the signs there.
- The letters of 1602-1603 in cipher on views 12-13 and 96 of this volume, not read.
- Du Tour's own letters in fr. 15972, with words over the cipher, for 46, 24 and xxxiiij.

## Escalation

- [x] siblings: ff. 82r-82v, with the words of 1603, gave the key; ff. 25-26, 60-62, 69-71 and 74-76 read in part on 26 Dec 2026; views 12-13 and 96 not read (open avenue)
- [x] clear-pages: ff. 81r-82v and the clear parts of the other letters
- [x] known-keys: Tomokiyo's table compared on 26 Dec 2026: same cipher, 46, 52, 55, 24, 23 and lj not in it (52 and 55 since from f. 72v), four of the ten values from the sense confirmed; 26, 27 and 49 taken from it
- [x] print: see Prior work
- [x] key-rebuild: f. 81v 90 of 91 shapes have a value; the other lists say "open" where none is proved
- [x] retry: f. 81v second transcription, 19 differences, none changes a word that is counted as whole; ff. 60-62 and 74-75 looked at again on 26 Dec 2026, 13 words more; ff. 69-71 copied again on 27 Dec 2026, 154 words more; the other letters in part, see above

## Provenance and licence

Transcription, key, glosses, script, reading and English: Joshua Farrow (warrofua) with Claude (Anthropic) and Gemini (Google), issues #3974 and #4131-#4134, CC BY 4.0. Word counts, brackets, `names.tsv` and the changes listed above: review for the maintainers (AI agent). No image in the repository.
