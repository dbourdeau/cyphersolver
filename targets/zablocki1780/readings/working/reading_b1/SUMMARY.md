# Zabłocki, Berlin 1792: reading of seven newly decoded cipher despatches (batch B1)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

**Bottom line.** All seven despatches now have a running French text and an English translation. 4020 of 4544 word groups (88.5%) are read from S/P key values. 263 more rest on tentative (T) values. Of the 261 gaps, 208 carry a guess shown in angle brackets and 53 are left open. The guesses are not readings. No clear copy is known to this project, and no person has checked the key or this reading group by group.

Files: `READING_No248.md`, `READING_No249annex.md`, `READING_No258.md`, `READING_No259.md`, `READING_No260.md`, `READING_No261.md`, `READING_No262.md`. Inputs were read only: the decodes in `<workdir>/zab_decode_b1/`, the transcriptions in `<workdir>/zab_read_b1/`, and `key_v6_3.tsv`. No outside source was consulted.

Check tool: `python3 -I build.py` recounts every despatch from the transcription and the key, compares with `COVERAGE.tsv`, and checks that every gap in the decode appears exactly once in the French and once in the English, either as a tagged guess or as an open group. Result: validation: no errors. There is no project checker for a reading of this kind; `_check_writeup.py` and `_check_profile.py` were not run, because no target folder, page or profile was touched.

## Counts per despatch

| despatch | date | groups | marks | word groups | S/P read | T used | gaps | guesses B | guesses W | doubtful D | doubtful D2 | guesses in all | left open | S/P share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No 248 | Berlin, 4 Feb 1792 | 989 | 84 | 905 | 805 | 55 | 45 | 29 | 4 | 5 | 1 | 39 | 6 | 89.0% |
| Annex to No 249 | no date on the sheet; follows No 248 (4 Feb 1792) | 172 | 13 | 159 | 142 | 10 | 7 | 3 | 1 | 1 | 0 | 5 | 2 | 89.3% |
| No 258 | Berlin, 5 May 1792 | 509 | 34 | 475 | 418 | 25 | 32 | 19 | 0 | 10 | 0 | 29 | 3 | 88.0% |
| No 259 | Berlin, 26 May 1792 | 838 | 60 | 778 | 680 | 59 | 39 | 15 | 3 | 10 | 3 | 31 | 8 | 87.4% |
| No 260 | Berlin, 2 Jun 1792 | 1291 | 99 | 1192 | 1063 | 64 | 65 | 47 | 1 | 9 | 2 | 59 | 6 | 89.2% |
| No 261 | Berlin, 5 Jun 1792 | 413 | 30 | 383 | 337 | 20 | 26 | 12 | 2 | 3 | 0 | 17 | 9 | 88.0% |
| No 262 | Berlin, 9 Jun 1792 | 698 | 46 | 652 | 575 | 30 | 47 | 17 | 2 | 9 | 0 | 28 | 19 | 88.2% |
| **All seven** | | 4910 | 366 | 4544 | 4020 | 263 | 261 | 142 | 13 | 47 | 6 | 208 | 53 | 88.5% |

Classes: B = bounded guess, key order and sentence agree. W = sentence guess, key order only approximate. D = doubtful group in the transcription whose key value, digits as read, fits. D2 = doubtful group read with one digit changed. Left open includes the opening and closing groups that have no place in the sentence.

Sums, written out:

- Word groups: 905 + 159 + 475 + 778 + 1192 + 383 + 652 = **4544**.
- Read from S/P: 805 + 142 + 418 + 680 + 1063 + 337 + 575 = **4020** = 88.5% of 4544.
- T used: 55 + 10 + 25 + 59 + 64 + 20 + 30 = **263** (7 of them replaced by a guess because the T value breaks the sense).
- Gaps: 45 + 7 + 32 + 39 + 65 + 26 + 47 = **261**.
- Guesses: B 142 + W 13 + D 47 + D2 6 = **208**. None is counted as read.
- Left open: 6 + 2 + 3 + 8 + 6 + 9 + 19 = **53** (15 inside a sentence, 38 opening/closing groups).
- Check: 4020 + 263 + 208 + 53 = 4544 (= 4544).

"S/P share" is the same figure as `SP_share` in the decode's `COVERAGE.tsv`. It is a count of groups with a strong or probable key value, not a measure of how much reads as sense. The project's read bar (95% of tokens read as sense, measured) was not measured here.

## Gist of each despatch

**No 248 (Berlin, 4 Feb 1792).** Zabłocki answers the King's question about the two Frenchmen in Berlin, Ségur and Maisonneuve. Ségur is ill (fainting fits and, on a bounded guess, spitting blood) and is thought to be waiting only for his courier before leaving. Their plan, agreed with the mayor of Strasbourg, Dietrich, was overheard through a door in an inn and reached the King of Prussia before they did. As reported, it was to work on Countess Dönhoff, with the promise of French money, to detach the King of Prussia from the Emperor and keep him out of a war against France. Maisonneuve was refused everywhere and left two days after his audience. Bischoffwerder is about to leave for Vienna, and a guarantee of the Polish constitution is expected from the alliance between the Emperor and Prussia.

**Annex to No 249 (no date on the sheet; follows No 248 (4 Feb 1792)).** A short annex. General Heymann thanks the King of Poland; he says he is not in Prussian service but draws a Prussian pension of two thousand écus. Bischoffwerder left that morning for Vienna. Heymann reports that Potsdam has decided on serious measures against France, with the Duke of Brunswick in command and in concert with the Emperor and Russia, and that Russia is to be asked to leave Poland in peace. Zabłocki's reply: that consoles a little, but it will not be enough.

**No 258 (Berlin, 5 May 1792).** A Russian proclamation that Zabłocki had reported earlier has been withdrawn as false by the Berlin gazette that printed it. He traced it: a word-for-word translation from the Moniteur, taken from a Frankfurt paper; sale of the issue has been forbidden. Heymann, back from Potsdam, says war is inevitable but the Prussian troops will not get their marching orders before about the end of the month. A count just back from Coblentz describes great activity among the Princes and the French émigrés there.

**No 259 (Berlin, 26 May 1792).** Zabłocki keeps up his link with General Heymann, now in Prussian service, and must settle how a gift from the King of Poland is to reach Heymann's wife. He means to sound Heymann on how the King of Prussia took the Russian declaration of the 18th. Most of the despatch is about Madame Ritz: a portrait of the King of Poland was not sent to her; Charles Brühl approves that, but advises a quiet gift of printed cotton to keep her well disposed. Prince Jabłonowski has shown him a letter from Trenck and a memoir from Chamberlain de Keith, both addressed to the King; a report on the two men is promised.

**No 260 (Berlin, 2 Jun 1792).** The promised report. Trenck left Berlin in haste and may turn up in Warsaw unasked; the King of Prussia would not see him. Zabłocki paints him as importunate and ungrateful: Hertzberg got him a pension and a ten-year advance on it, and Trenck blackened Hertzberg in return. A Mr Brodowski may demand satisfaction from him for a passage in his memoirs. Baron de Keith is odd, full of chimeras, Hertzberg's nephew and well off. The Berlin Ministry read the Russian declaration with indignation. Heymann leaves with the King in mid-June, by Bayreuth for the homage and on to Coblentz; his wife has been arrested at Metz. Countess Dönhoff is disgraced and gone, it is said to Switzerland, accused of a French correspondence and of taking Jacobin money.

**No 261 (Berlin, 5 Jun 1792).** Prince Louis (of Württemberg, on a bounded guess) did not want to resign when the Empress of Russia demanded it and pleaded his engagement to Poland. A letter from his brother-in-law, the Grand Duke of Russia, changed his mind: the policy towards Poland was the whole Empire's, not the Empress's alone. The source is a minister of the country. A second item sets two newspaper reports against each other on who is to succeed in Courland: a son of the Stadholder marrying the Duke's eldest daughter, or the eldest son of Prince Charles Biron.

**No 262 (Berlin, 9 Jun 1792).** A Marshal newly arrived (name read as Potocki, see notes) says the Prince never resigned and keeps the command in Lithuania, which contradicts what Prince Jabłonowski had said. Zabłocki concludes the Russian letters were sent but did not move the Prince. He then passes on a story from an old man once in Russian service: Bestuzhev said that Peter the Great's testament ordered his successors to be friendly to Poland but never to allow a hereditary Polish throne. So the hereditary succession in the Constitution of 3 May will be the hardest point in any talks with Russia. Last, the Russian envoy Alopeus tried to follow the King of Prussia on his journey, so far without success.

## Guesses that recur across despatches

20 groups without a key value take the same guess in two or more despatches. These are the first candidates for a key update, after a check against the scans.

| group | guess | class | despatches |
|---|---|---|---|
| 138 | -ission | B | 260, 262 |
| 548 | numéro | B | 258, 261 |
| 625 | offici- / officier | B | 248, 260 |
| 721 | parce | B | 248, 258 |
| 754 | perm- | B | 260, 262 |
| 1134 | ren- | B | 248, 259 |
| 1206 | risque | B | 248, 258 |
| 1336 | somme | B | 248, 260 |
| 1374d | Sta- / sta- | B | 261, 262 |
| 1374e | -st- / St- | B | 248, 260 |
| 1581 | vu | B | 258, 260 |
| 1616 | vers | B | 258, 262 |
| 1635 | -vit- / vite | B | 248, 258 |
| 1733 | w- | B | 248, 249annex |
| 2225 | beau / beau- | B | 248, 260, 261 |
| 2415 | commande- | B | 249annex, 262 |
| 2427 | compt- | B | 248, 258 |
| 2473 | contraire | B | 258, 259 |
| 2753 | dat- | B | 248, 259, 260 |
| 3246 | fils | B | 260, 261 |

## Main candidates for key review

Each reading file lists its own in section 4. The ones that recur or matter most:

- 326d "nomm-" (T) reads as Mag- three times (magnanime, Magdebourg twice).
- 3354 "gouverne-" (T) reads as grâce twice (grâce, dis-grâce).
- 1010 "-cki" (T) stands alone as a surname twice in No 262; the slot before 1011 Potzdam fits Potocki.
- 1338 "trouppes" (T) reads as sond- (sonder). 1146 "répon-" (T) reads as repos. 3413 "quatorze" (T) is 12 by the number run.
- 181 "-kel" (T) reads as Ke- twice. 136 "-mis-" (T) reads as -is three times. 1564 "-venus" (T) reads as -us twice.
- 2826 "devoit" (S) reads as devoir throughout. 2325 "celui" (P) reads as cent in No 260.
- One-digit differences worth a look on the scans: 1252 for 1222 and 2778 3124 for 2768 3134 in No 258; 3138 for 3183 in No 259; 3383 for 3183 in the annex; 1531 for 1551, 2862 for 2802, 3847 for 2847, 3001 for 301 (twice) and 1381 for 3381 in No 262. These may be slips in the original or in the transcription; the scans were not looked at for this reading.

## Limits

- The reading was made from the decode and the transcription, not from the images.
- Names are given as the text spells them. Where a name rests on a guess (Chreptowicz, Wurtemberg, Courlande, Potocki, Ogiński, Oborski, Maucler, Soldin, Bestuchef, Stadhouder, la Haye), the tag shows it. These identifications lean on general knowledge of the period and were not looked up.
- Clear passages in the originals of Nos 248, 258 and 262 were not transcribed and are not part of this reading.
