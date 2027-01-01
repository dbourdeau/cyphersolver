# Bavarian legation in Vienna, 1718-1719 (BayHStA, Gesandtschaft Wien 129 and 131): code rebuilt and tested; four minutes read in part

Status: in progress; two minutes **read in part**. Four letters from Munich carry their decipherment of the time between the lines; they gave the key. The key was **tested on pages kept out: 92 of 98**. It was then used on two minutes written in Vienna, on which we found no clear text: **331 of 442 enciphered words (0.749) come from glossed values, 100 more rest on a deduced value, 11 are not read**. Another 43 numbers stand for persons or places; with them counted as open, as the read share in `profile.json` does, it is **331 of 485 (0.682)**: 217 of 315 in the express minute, 114 of 170 in that of 29 January. This is below the 80% needed to close a partial reading, so the target stays open.

**Added: a minute of 4 January 1719 from the next volume but one (Wien 131) uses the same code.** The first test of this, fixed in advance, **failed** (-2.008 against -1.977 for the best permuted key); a second test, designed after that failure and run once on five images nobody had opened, **passed** (-2.316 against -2.819). See "The minute of 1719". **168 of 209 enciphered words (0.804) come from glossed values, 40 more are probable, 1 is not read**; 77 code numbers of persons are not counted. With all 77 counted as open, as the review of #3380 did for the two minutes of 1718, it is 168 of 286 (0.587). With only the numbers that have no value from a gloss counted as open (723 the Emperor and 735 the Electoral Prince are glossed, 23 places), it is **191 of 286 (0.668)**, the figure in `profile.json`. The four names from the reply are not counted as read.

**Added: the next minute, 19 January 1719** (Wien 131, images 018-024), with the same key: **154 of 201 enciphered words (0.766) come from glossed values, 44 are probable, 3 are not read**; 58 code numbers of persons or places are not counted. Counted as for the minute of 4 January (723 and 735, 14 places, read; the other names open), it is **168 of 259 (0.649)**, the figure in `profile.json`. A reading only: no new test.

**Added 24 Dec 2026: six glossed letters of 1719** (Wien 132 and 133), already known in clear. **The test planned on them failed**: 61 of 82 grade A values equal to the gloss (0.744, bar 0.80; best permuted key 0.122). Their glosses confirm 19 values that were only probable and add 21, so the counts above, which are those of the first readings, become:

| Minute | Words from glossed values, names left out | All code names counted as open | 723 and 735 counted as read |
|---|---|---|---|
| Express, Jan 1718 | 225 of 281 (0.801) | **225 of 315 (0.714)** | 234 of 315 (0.743) |
| 29 Jan 1718 | 123 of 161 (0.764) | **123 of 170 (0.724)** | 125 of 170 (0.735) |
| 4 Jan 1719 | 174 of 209 (0.833) | 174 of 286 (0.608) | **197 of 286 (0.689)** |
| 19 Jan 1719 | 159 of 201 (0.791) | 159 of 259 (0.614) | **173 of 259 (0.668)** |

In bold the figure in `profile.json`, same convention as before for each text. The answer to the minute of 19 January was found too. None of the persons 757, 727, 728, 733, 736 and 756 has a legible gloss. See "Letters of 1719".

**Added 31 Dec 2026: letters of December 1718 from the volume in between (Wien 130, catalogue entry 12902)**, signed de Wilhelm, no words over the numbers. The key, unchanged, passes the test on them. **208 of 233 enciphered words are sure (0.893)**; without the 40 numbers for persons 186 of 193 (0.964). See "Letters of December 1718". **The rest of the volume** has thirteen more pieces with enciphered words, June to November: 262 of 338 sure (0.775); clear letters name 785 (Count Nesselrot) and 789 (Count Sinzendorf). See "The rest of Wien 130".

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 129**, 321 images: https://www.gda.bayern.de (digital object 8296212a-64d0-4154-b609-ea405f6634f7). 22 images were taken at full size, by hand in a browser.

| Piece | Images | Clear text |
|---|---|---|
| Letters signed de Wilhelm, Munich, 11, 18, 21 and 25 January 1718, with postscripts | 047-050, 029-033, 017-018 left, 011 right-013 | glosses above or below the numbers |
| Minute to de Wilhelm, by express, undated | 040-044 | none found |
| Minute to de Wilhelm, 29 January 1718 | 008-011 left | none found |

**Gesandtschaft Wien 131** (January-April 1719), 258 images, digital object c9782529-5e33-4a23-b405-24d1f59ddb8d. 19 images were viewed at full size in a browser, one at a time; images 018 to 025 later the same day, in the same way.

| Piece | Images | Clear text |
|---|---|---|
| Minute "A S. A. S. E., ce 4 Janvier 1719" | 004-012 left | none between the lines; **its answer, in clear, is in the same volume** |
| Reply of the Elector Max Emanuel, Munich, 11 January 1719 | 014-017 | in clear, not enciphered |
| Minute "à S. A. S. E., ce 19 du mois de Janvier 1719, par une Estaphette" | 018 right-024 right (endorsed on 025 left) | none between the lines on 018-025; **the clear letter of 11 January (images 014-017, row above) gives the orders that this minute carries out** |
| Used for the tests only, no reading given | 154, 183; 054, 056, 077, 223, 243 | no gloss seen on these images |

The envoy in Vienna is taken to be Count Törring: the volume is listed under that name in our survey, and the undated minute sends a letter to "Madame de Thering". The minutes are not signed. The rest of the volume was left aside (about 60 more images with glosses or numbers).

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 Dec 2026). They say nothing about AI analysis or text mining. No image is copied here.

## What the minutes say

See `reading/minutes_en.md`. The subject is the marriage of the Electoral Prince of Bavaria. In the express minute the envoy is relieved at a counter-order from Munich, reports that the Emperor "could not declare for" the Electoral Prince without declaring also about the Prince of Saxony, and passes on talk about Counts Sinzendorf and Flemming and the peace with the Turks. On 29 January he tells his correspondent not to take alarm, says the Saxons are as weary of the uncertainty as the Bavarians, and complains that at so haughty a court one must be feared, not loved.

## The minute of 1719

See `reading/minute-1719_en.md`. The envoy reports two talks on the marriage of the Electoral Prince with an archduchess: Prince Eugene thinks the Emperor must be pressed in the end, Count Starhemberg fears to press him; both speak of the rival Saxon match, and the envoy also asks for support at Münster, where the bishop has just died.

**The answer confirms the sense.** The Elector's clear letter of 11 January answers "vôtre relation du 4 de ce mois" and repeats it almost word for word: "voyant, que l'on n'insiste point sur le temps, il ne s'imagine, qu'on n'est pas pressé, et qu'ainsy jl n'a que faire de se presser non plus pour donner sa resolution"; in the minute *temps*, *pressé*, *se presser*, *donner sa resolution* are in code. It also names the two speakers, Prince Eugene (761) and Count Starhemberg (764), and quotes the Emperor's German answer to the Empress Amalie (725). Prince Eugene (761) and Count Starhemberg (764) also stand in the express minute of 1718, where they were open numbers; `decryption/` shows them, the counts of 1718 are left as they were. These names, and 776 for the Elector as addressee, are given as probable. The reply was read by the coordinating agent before the words were divided, so it is a check of sense, not a blind test. The second reader did not see it.

**Is it the same code? Two tests, in this order** (`verification/wien131-1719/`, protocol hashed locally before any image was opened by the coordinating agent; key of 1718 unchanged, grades A and B):

| Test | Images | Result | Best of 5,000 permuted keys | |
|---|---|---|---|---|
| 1. All letter triples | 154, 183 | -2.008 | -1.977 | **failed** |
| 3. Only triples that straddle two numbers | 054, 056, 077, 223, 243 | -2.316 (244 junctions, 60 required) | -2.819 | passed |

After the failure we looked at the text, saw French, and supposed that test 1 is weak because triples inside long values (*prince*, *ministre*) stay good French when the key is shuffled. Test 3 leaves them out. It was tried on pages already seen (`CALIBRAGE.txt`), written down and hashed (`AMENDEMENT-2.md`), then run once on five images chosen by number. Test 2, on glossed letters of volumes 132 and 133, was planned and not done. 407 of the 533 numbers on which both copies agree have a value in the key of 1718; with the key of the Mörmann reports of 1730-35 (row 582), 45.

**Second reader.** Another agent received the numbers and glossed values, not our reading nor the reply. It gave the same value for all 24 unknown numbers, 17 as sure and 7 as probable. We count them all as probable.

**Doubtful places.** Slips of the writer, or so we think: 466.679 and 565.679 for 566.679 *Saxe*; 472 for 427 in Father Salerno's name (006 left), left as a gap. The gloss *gra* of 290 (one place, 1718) does not fit *gr-as* and *gr-o-s*: now *gr*, grade C. 757 (father of an only son, "of return to Saxony") should be the King of Poland, Elector of Saxony; 727 and 728 should be the two archduchesses; not put in the key. The German words on image 010 are not all legible. In seven places a number was settled from the second copy or the context; they are marked in the transcription.

## The minute of 19 January 1719

See `reading/minute-19jan1719_en.md`. The envoy is about to ask the Emperor for an audience on the marriage of the Electoral Prince (735) with 727. Prince Eugene (761) coaches him: mention the letter, do not ask for a secret assurance, since what the Emperor had written two years before was hardly less. They talk of who may safely inform the Empress Amalie (725), of secret negotiations of 742 and Cardinal Alberoni, and of the two bishoprics of Münster and Paderborn. Count Starhemberg (764) blames the Emperor's irresolution; his wife "is accused of not having so much delicacy" about presents. A lady, 780, with great credit with Prince Eugene, must be humoured "in every way imaginable"; a chimney-piece is on its way to her.

**Copies.** Two blind copies: 349 of 365 numbers agree without a doubtful figure (the two numbers of image 025 included). A word that rests on one of the others is never counted as sure. Most of the clear text is the second copy; three clear words were settled on the image (*recevrai*, *s'entretenoit*, *extremement*).

**Second reader.** Another agent, given the numbers and the values of the key (grade C included), without our reading, has the same word, as sure, for every word we count as sure. For the 13 numbers without a value that we had filled in before seeing its answer, it gives the same 13 values, 10 as sure: 51 *ant*, 53 *apres*, 77 *aupres*, 99 *be*, 294 *h*, 365 *lo*, 500 *pouvoir*, 517 *publi*, 553 *ro*, 642 *va*. Each falls in its alphabetical place. These ten are now in `key.tsv` as grade C. The other three, 233 *Espagne*, 518 *pui* and 537 *rai*, and its own 502 *premier* and 112 *bu*, are proposed here only.

**Doubtful places.** 561 (019 right) is probably a slip for 761, "lui, Prince Eugene": the image has a clear 5, unlike the 7 of 761 two lines below, but the letter of 11 January has the same sentence with his name (next section). 260 *fau* closes *referendaire*, where 206 *e* is expected; 575 *sen* follows 336 *interet*, where 565 *s* is expected; "l'appui le fort" lacks *plus*: slips of the writer, we think. "Louant sa maison" can be "praising" or "renting" her house. 23 and 77? (018 right) end a passage only partly struck out. 72? "gives you hope of that" and "will not give a second benefice any more": the line first written there, struck out, has "le Pape 722", so 722 may be the Pope; not put in the key. 727 is the intended bride, so one of the two archduchesses. 742 and 785 have a probable name (next section), 784 a proposed one ("Letters of 1719"); 780, 787 and 789 are open. 780, a woman close to Prince Eugene, makes one think of Countess Batthyány; that is general knowledge, not in the text.

**Added on 24 December 2026, after the review of #3435** (suggestions of the maintainers' agent, checked by us against the image and the clear letter). The Elector's letter of 11 January, which the courier had brought, helps with this minute:

| Number | Proposed | Ground |
|---|---|---|
| 742 | the Duke of Savoy, **probable** | the letter: "Vous Scauez les intrigues du Duc de Sauoye", then Cardinal Alberoni's proposal; the minute: the secret negotiations of 742 and {Alberoni}, the minister of 742, and "Mr de {St} {Thomas}" |
| 785 | M. de Nesselrot, **probable, less firm** | the letter: "Mr. de Nesselrot?, par quj j'ay toujours fait faire mes instances aupres de cette Imperatrice"; the minute: 725 will be told "par le Canal de 785 comme auparavant". The name is itself doubtful in our copy of the letter |
| 561 | 761, Prince Eugene, **probable** | the letter: "Si Mr. le Prince Eugene trouue convenir de faire auertir l'Imperatrice Amalie"; the minute: "si lui 561 trouve convenir de faire avertir aussi 725" |

These come from the context, not from a gloss: they are not in `key.tsv`, and no count changes. The letter of 24 January, the answer to this minute, calls 784 "bien plus seur" than 785 but names neither. On 020 left, line 23, "1391" is **139 and a comma**: every 1 of the line has a dot, the last stroke has none. 139 is *ci* (grade A), so the text is "à celle-ci qu'à un autre"; 121 *celle* is still grade C with the glosses of 1719, so the word stays probable. Counted again with the corrected number and the key of 24 December: 159 of 201, 39 probable, 3 not read, as in the table at the head of this page. The transcription is corrected; the two blind copies are left as made.

Image 025 right begins another draft, almost all in clear ("Je fus hier à l'audience de ..."): the audience itself. It has two numbers. It is copied in `verification/wien131-19jan1719/copies/`, not published as a reading; its continuation was not looked at.

## Letters of 1719 (added 24 Dec 2026)

All from de Wilhelm to the envoy, with the decipherment of the time over most numbers: **already known in clear**, no new reading. Folder `verification/wien131-133-1719/`.

| Letter | Volume and images | Use |
|---|---|---|
| Nymphenburg, 2 June 1719, and a note endorsed 10 June | Wien 132, 112-115 | values |
| Nymphenburg, 7 July 1719; 1 July 1719 (first page, no gloss) | Wien 132, 128-130 | test, then values |
| Nymphenburg, 12 [.]ber 1719 | Wien 133, 035-036 | test, then values |
| Munich, 24, 27 and 31 January 1719, almost all in clear | Wien 131, 040-047 | sense, no gloss |

**The test failed.** It was the second test planned on 23 December; protocol, copies and programs were hashed before the single run. 61 of 82 grade A places have exactly the gloss (0.744); 0.80 was required. Best of 5 times 1,000 permuted keys: 0.122. The 21 misses are in `MESURES.txt`. In about a dozen the clerk wrote the finished word over the first number (*chancelier* over 130 *ch*, *fief* over 262 *fi*), or left out a letter; others are plain disagreements (565 *s* under *de* and *l*). The bar was set for equality and is not moved. The tests passed earlier stand; this one does not add to them.

**Values.** A deduced value (grade C) becomes B or A only when both copies have the same gloss: 38 *al*, 53 *apres*, 89 *autre*, 106 *bon*, 109 *br*, 117 *car*, 146 *comme*, 238 *etat*, 290 *gr*, 423 *nes*, 427 *no*, 432 *nous*, 462 *ou*, 501 *pre*, 553 *ro*, 591 *sont*, 631 *tr*, 642 *va*, 669 *vouloir*. 21 numbers are new, from 33 *ait* to 628 *traité*; each falls in its alphabetical place, which the program does not know. Other glosses that differ from the key are not used (`gloses-1719.tsv`). The copyists saw words and numbers on the same image, and the pencil is very pale, above all on image 130.

**The answer to the minute of 19 January** is de Wilhelm's letter of 24 January 1719 (Wien 131, 040-043): the Elector has seen with pleasure the report on the talk with 761 [Prince Eugene] and with 764 [Count Starhemberg] and awaits the audience; the envoy did well not to give the secret to 785, since "le canal de 784 est bien plus seur"; the Elector is obliged to 780, and "la cheminée" (354 130 206 398 418 206) will leave next week. All of this is in our reading of the minute. The letter of 31 January has it in plain words: "La Cheminée 499 780 part encore cette Semaine", so the chimney-piece for 780 is confirmed. No German fair copy of the minute was found on images 026-047.

**Persons, proposed and not in the key** (no gloss, the sense only):

- 733, the Elector of Bavaria: on 2 June the minister "de 733" at Ratisbon is asked for the marriage treaty, and it is Count Königsfeld who is asked to obtain it "de 733".
- 757, the King of Poland, Elector of Saxony, and 727, the archduchess he wants for his son: same letter, the minister of 757 at Ratisbon complains of the conditions the Emperor put in the marriage treaty with 727.
- 784, Countess Prunner: the envoy's own draft in clear (Wien 131, 027 right) says he charged "la Comtesse Prunnerin" with informing the Empress Amalie, which the minutes say of 784.
- 737, Duke Ferdinand of Bavaria: on 31 January 1719, "la Consumation du mariage se fera le 5 du mois prochain" in a matter touching 737; the draft on 027 right announces the marriage of "S. A. le Duc Ferdinand".
- 728, 736, 756: nothing new.

The minute of 25 January 1719 (Wien 131, 029 right to 033 left) was copied twice, but only 277 of 361 numbers agree: not read, not published.

**How the images were taken.** On the night of 23 to 24 December 2026 (UTC 01:20 to 01:38 for this series) Claude agents drove Brice Dudout's own Chrome: ordinary browser identity, no login, nothing told the site an agent was at work. One tab, one stream; each image was opened by navigating to its IIIF address (`/full/max/0/default.jpg`), one call per image, then photographed as screenshots. No JavaScript loop, no script, no curl. It was still an automated series: 36 images listed in advance, 39 page loads, at least 17 seconds apart, 28 in the median, nobody watching each one. No refusal. The survey pictures at 900 pixels came from another run, a serial download inside a tab, one image about every 4 seconds.

## Letters of December 1718 (Wien 130, added 31 Dec 2026)

BayHStA, **Gesandtschaft Wien 130**, views 104 to 132 of the digitised volume, seen at 2000 pixels. View 105 right is the title slip of the bundle: originals of October to December 1718 written to Count Törring by the late Elector and de Wilhelm. Text: [French](reading/letters-dec1718_fr.md), [English](reading/letters-dec1718_en.md).

| Piece | Views | Numbers | Enciphered words | Sure | Probable | Restored | Not read | Share | Without the persons |
|---|---|---|---|---|---|---|---|---|---|
| 2 December | 125R-127L | 120 | 70 | 65 | 0 | 1 | 4 | 0.929 | 59 of 60 |
| 6 December (two) and 13 December | 123R, 124R, 117R-118R | 15 | 15 | 10 | 0 | 0 | 5 | 0.667 | 6 of 6 |
| 16 December | 115R-117L | 13 | 10 | 8 | 1 | 0 | 1 | 0.800 | 6 of 7 |
| 20 December, postscript | 114R | 61 | 36 | 32 | 1 | 0 | 3 | 0.889 | 30 of 31 |
| 23 December | 110R-112L | 72 | 34 | 33 | 0 | 0 | 1 | **0.971** | 31 of 31 |
| 30 December | 106R-109L | 138 | 68 | 60 | 1 | 3 | 4 | 0.882 | 54 of 58 |
| All | | 419 | 233 | 208 | 3 | 4 | 18 | 0.893 | 186 of 193 |

"Sure" = both copies agree and the values of the glossed key (grades A and B), of the table in The Hague (number + 27) or of the glossed key of 1721 (grade A) spell the word; 155 words need the glossed key alone. All 18 words not read are numbers for persons without a gloss or a clear document. `verification/wien130-1718/count.py` checks the word division against the copy and the keys. The letter of 23 December stands above 95% by less than one word, so one mistake would bring it under; it is filed "read". The letter of 16 December has two holes in 10 words and is "read" by the rule for texts under 40 cipher words.

All in clear: the letter of 20 December itself (112R-113L), de Wilhelm's letters of 8 December (119R-121L) and 29 November (131R, cut off after 132), an undated postscript (127R), and two letters of the Elector, 29 November and 8 December, copied in `transcription/wien130-clear-letters-1718.txt`. Views 104 and 105 left are drafts of 1 June 1718, very pale, without numbers as far as we can see. The catalogue estimates 1,300 groups for the volume; these views hold 419, and the other pages read since 496 (next section).

**Test.** Protocol and key hashed before any image was opened (`verification/wien130-1718/`). View 107 had been tried before (81 of 87 groups, catalogue entry), so it is left out. Letter triples across two neighbouring numbers: **-2.494 against -2.889 for the best of 5,000 permuted keys, 199 junctions (60 required): passed.** A first run is void and kept in `TEST.txt`: the second copy stood in the reverse order of views, so the script lined up only 78 numbers (59 junctions; its score, -2.349, was also above every permuted key).

**Copies.** The two copies of the numbers have no difference. They are by the same agent, who had also seen the key, so they are not independent.

**What they say.** On 2 December Munich is alarmed by a report that the Emperor has declared himself and that an archduchess goes to the Saxons; Count Flemming is to be spied upon. By the 13th Prince Eugene's assurances have calmed the Elector. The later letters turn on Münster: the Pope's decision is late, the bishop is ill, a minister who was "not bought" wants the fiefs of Tilly, and on the 30th comes the news that the bishop is dead. The envoy is told that he praises the Electoral Prince too much and the ministry too little.

**Doubtful places**

- 116L, 177.?53: a 3 and a 7 one over the other. 353 gives *de l'eveque*; 753 would be a person. Counted as probable.
- 107R, 264.415.414.119.565 *fl-na-n-ce-s*: slip for 262 *fi*, *finances*. 126L, 354 *la* before *Saxons*: slip for 357 *les*. 107R, 354.246.206.522 *la eueque*: slip for 353 *l*.
- 108L, 153: the table has *condui*; *conduite* is wanted. 114R, 609.287.206: *temoign* + *gn* + *e*.
- 108L, 104.641.392.38 *Blumental*: 104 *bl* is only grade C; the table has *ble, able*. The man is named in clear on 13 and 16 December.
- 124R, margin: the number of days is blotted, perhaps 10.

**A stroke under a number** takes off the end of the value: 163 is *cour* without the stroke (116L, "la cour de Vienne") and *cou* with it (*coup*, *coûte*: 110R, 126R); so also 104 (*ble*: *bl*) and 631 on 107R and 108L. That explains why the key has *cou* where the table has *cour*.

**Persons, proposed and not counted**

- **733, the Elector.** 6 December: the Elector orders de Wilhelm to leave for Heidelberg, and the margin says "c'est l'ordre expres de 733". 13 December: "733 a repris sa premiere tranquilité, et S. A. S. E. m'a ordonné ...". 2 December: the alarm is that of S. A. S. E., and it is 733 who decides to tell nobody. No sheet writes the name for the number, so it stays open here: 12 places. Counted as read, it would give 68 of 70 (2 December), 35 of 36 (postscript), 63 of 68 (30 December).
- **727, the elder daughter of the Emperor Joseph.** 2 December: "727 a eté donnée aux Saxons"; the Elector's clear letter of 29 November has the same fear, that the Emperor would declare "pour le mariage du dit Prince Electoral avec l'Ainée des ArchiDuchesses Josephines". One place.
- 761 and 764: the same clear letter names "Prince Eugene" and "Comte de Starenberg", "ces deux Amys", from whom such a decision could not be hidden; on 2 December 761 and 764 are "ces deux amis". This agrees with `contributor_beling/names.tsv`.
- 742 asks for an archduchess (30 December), which fits the Duke of Savoy. 785 "a parlé à 723", was not bought and wants the fiefs of Tilly; 769, 772 and 789 stay unknown.

**For the minutes already here.** No open word of theirs is closed for certain, and no count is changed. 733 stands there in 12 places (6 in the express minute, 4 on 29 January 1718, 1 on 4 January and 1 on 25 January 1719) and 727 in 2 as the archduchess (4 and 19 January 1719): the evidence above is new for them. No line is added to `key.tsv`: every value used here is in it, in the table or in the key of 1721.

**Prior art.** 31 December 2026: this repository, its pull requests and issues; the searches of 23 to 26 December below cover the same correspondence. No edition of these letters found; we have not looked in print again.

## The rest of Wien 130 (June to November 1718, added 31 Dec 2026)

All 195 views were looked at: `verification/wien130-1718/suite/INVENTORY.md`. **No page has a decipherment of the time and none is a list of names.** Outside views 104-132, thirteen pieces have enciphered words; the others are in clear or have single numbers for persons only. Passages: [French](reading/wien130-jun-nov1718_fr.md), [English](reading/wien130-jun-nov1718_en.md).

| Piece | Views | Numbers | Enciphered words | Sure | Probable | Restored | Not read | Share | Without the persons |
|---|---|---|---|---|---|---|---|---|---|
| Draft to de Wilhelm, June | 91L-94L | 57 | 39 | 21 | 14 | 1 | 3 | 0.538 | 12 of 27 |
| De Wilhelm, 7 June | 82R, 83L | 20 | 10 | 7 | 2 | 0 | 1 | 0.700 | 3 of 5 |
| Draft to the Elector, 9 June | 86R-88L | 59 | 46 | 35 | 2 | 0 | 9 | 0.761 | 27 of 29 |
| Draft to de Wilhelm, 11 June | 78R-81L | 125 | 84 | 70 | 3 | 4 | 7 | 0.833 | 56 of 63 |
| De Wilhelm, 14 June | 66R, 67L | 11 | 7 | 6 | 0 | 0 | 1 | 0.857 | 3 of 3 |
| Draft to de Wilhelm, 22 June | 63 | 41 | 26 | 20 | 3 | 1 | 2 | 0.769 | 20 of 24 |
| De Wilhelm, 23 August | 27R, 28L | 17 | 11 | 11 | 0 | 0 | 0 | **1.000** | 6 of 6 |
| Draft to de Wilhelm, September | 11R, 12R | 24 | 22 | 20 | 1 | 0 | 1 | 0.909 | 14 of 15 |
| De Wilhelm, 27 September | 24L-25L | 36 | 22 | 17 | 2 | 0 | 3 | 0.773 | 10 of 12 |
| Draft to the Electoral Prince, 9 November | 189 | 33 | 21 | 18 | 2 | 0 | 1 | 0.857 | 15 of 17 |
| De Wilhelm, 11 November | 145L-146L | 22 | 19 | 13 | 0 | 0 | 6 | 0.684 | 8 of 8 |
| De Wilhelm, 17 November | 135R, 136L | 32 | 17 | 14 | 0 | 0 | 3 | 0.824 | 11 of 11 |
| De Wilhelm, 25 November | 134 | 19 | 14 | 10 | 0 | 0 | 4 | 0.714 | 6 of 6 |
| All |  | 496 | 338 | 262 | 29 | 6 | 41 | 0.775 | 191 of 226 |

Same key and same classes as for December. All the words not read are numbers for persons. These are passages: persons on other pages of the same pieces are not counted. Only the short letter of 23 August is above 95%, with all its 11 enciphered words; we leave its state open.

**Test.** Second protocol and both copies hashed first (`suite/PROTOCOLE-2.md`, `suite/GEL.txt`), one run: **-2.499 against -2.808 for the best of 5,000 permuted keys, 185 junctions (60 required): passed.**

**Copies.** Two, by one agent who knew the key; the envoy's drafts are hastily written and some are very pale. They differ, or one of them is in doubt, in 20 numbers: 24R 247, 538; 63L 468; 63R 387, 499; 78R 309; 79L 312; 80R 38; 87R 648, 677; 88L 626; 91L 407 three times, 177 and 98; 189L 764; 189R 611, 108, 278. A word that rests on one of them is at best probable. The settled copy is `suite/copies/final.txt`, written by `mkfinal.py`, which holds the list. A last look, after the test, found five numbers that both copies had left out (92L 764, 67, 789; 12R 764; 28L 761) and one that is not legible (11R). Only 761 is counted as sure, since a blind copy confirmed it (below); the others are not.

**What they say.** In June the envoy prepares the visit of the Electoral Prince, who travels incognito to the war in Hungary: a garden, a town house to be rented from 780 to please her, a chimney-piece for her, and four rivals to be compared, the Electoral Prince, Duke Ferdinand, the Prince of Saxony and the one of Sulzbach. In August Munich hopes for "a secret assurance" from the Emperor. In November the declaration is put off as long as the Emperor has no archduke, and Munich fears that it will go to Saxony with the Polish crown.

**Persons**

| Number | Person | Basis | Proof |
|---|---|---|---|
| 789 | Count Sinzendorf | **clear document of the same exchange** | De Wilhelm, 3 June (98L), orders "la proposition à Mr le Comte de Synzendorf". The answer (92L-93L): "j'ay fait au 789 la proposition suivant l'ordre de S. A. S. E.", at Laxenburg. The same talk is told to the Elector on 9 June (85R-86L) with "le Comte de Sinzendorf" in clear, and de Wilhelm's letter of 14 June (66R) acknowledges it with "Mr le Comte de Synzendorf" |
| 785 | Count Nesselrot | **clear document of the same exchange** | De Wilhelm, 3 June (99R-100L), writes in clear that Nesselrot wants to come back to Vienna, that one has news of the court of 725 only "par des femmes", that 772 will write to him. The answer (93R-94L) takes up "l'article de 785 contenu aussi dans votre lettre" with the same three points |
| 737 | Duke Ferdinand | **clear document** | 87R: the writer first put "avec 737", struck it out, and wrote "avec le Duc Ferdinand" in clear |
| 733 | the Elector | context, not counted | Strongest passage: de Wilhelm, 25 November (133R-134R), "733 est bien en peine d'une nouvelle" that the Emperor will marry 727 to the Electoral Prince of Saxony after the Diet of Grodno. Four days later the Elector himself writes in clear (129L-130L) of the same report, the same Diet and the same marriage: "une pareille nouvelle ... me doit donner bien de la peine". Not the same letter, so it stays open |
| 727 | the elder daughter of the Emperor Joseph | context, not counted | The same two letters: 727 in one, "l'Ainée des ArchiDuchesses Josephines" in the other |
| 726 | the reigning Empress | context, not counted | 78R: "l'accouchement de 726"; 12R, in clear: "l'accouchement de l'Imperatrice" |
| 728 | the other archduchess | context, not counted | 145R: "marier 727 et 728" |
| 765 | Count Althann? | worn gloss, not counted | `key.tsv` has a worn gloss "Alth..."; 24L: the credit of 761 and 765 must bring the Emperor to decide. The number also gave a dinner (63L) |
| 772 | an informant paid by Munich, not named | open | 25L: "à 772 et au Conseiller, ils sont tous deux tres exactes à ecrire"; 145R-146L: first among "les persones, quj nous ont deja servj". So 772 is not the Councillor |
| 780 | a lady with a coterie | open | builds a house, wants a chimney-piece (79L-81L) |

The first three are in `suite/persons.tsv` and count as read here. The names 785 (probable) and 737 (context) stood already in this file and in `contributor_beling/names.tsv`. 733 = the Elector was already given there from the context by Andrew Beling. 742 and 769 do not occur on these pages. 766, 770, 782, 786 and 787 stay unknown. From general knowledge, to be checked: a Count Nesselrode was then bishop of Pécs, which would fit "l'envie, qu'il a de quitter son {eveché}".

**For the texts already here** (no count is changed): with 785 and 789 read, the letter of 23 December would have 34 of 34 words, that of 16 December 9 of 10, and all of December 210 of 233. 785 also stands in the express minute (1) and in the minute of 19 January 1719 (2), 789 in the latter (2).

**Doubtful places**

- 80L, 217.527 *en* + *qu'il*: "le jardin en question" is meant; de Wilhelm writes it in clear on 7 June (82R). 80R, 115.466.297.106: *campagne* is meant. 81L, 268.603 *fo* + *t*: *faut*. 79L, 353.376.142...: *l'incognito*, 376 for 326. 63R, 538.119.663: *recevoir* without its end. 94L, 505.565.570: *princesse*, 505 for 508.
- 80R, 171.38.603.297.371 *d'Althaim*: on 9 June (86R) the draft has "d'Altheimb" in clear for the neighbouring garden.
- 88L, 626: the table has *tous*, which gives no sense; 726 is wanted. Left open.
- 78R, 309 *Hongrie*, and 91L, 98 *Baviere*: only in the table, and the figures are doubtful.

**Blind copy of the letter of 23 December.** Another Claude agent, without the key, the text or our copy, copied its 72 numbers: **72 of 72 the same** (`verification/wien130-1718/blind-23dec/`). Three last figures were marked doubtful (163, 403, 683); an agent who knew the values looked at them again on the image and kept the 3.

**Blind copy of the letter of 23 August.** Made in the same way by another Claude agent: **17 of 17 numbers the same**, 761 without a doubt mark (`suite/blind-23aug/`). No rule was hashed before this one. It marked three numbers "?" (206 twice, 572); an agent who knew the values looked at them again on the image and kept them. No person has checked it.

## The code

A **one-part code in French alphabetical order**: 23 *a*, 67 *au*, 119 *ce*, 177 *de*, 217 *en*, 354 *la*, 499 *pour*, 522 *que*, 565 *s*, 607 *te*, 649 *ve*, 692 *un*; then a few numerals, and persons and places from 723 on (723 the Emperor, 734 the Electress, 735 the Electoral Prince, 775 Munich; 765, 786 and others have worn glosses). The program that made the key knew nothing of the order: it is a check of its own.

`key.tsv`, 358 lines since 24 Dec 2026 (337 before; the lines changed say "gloss, Wien 132-133"): 123 of grade A (same gloss in both copies, two places at least), 139 of grade B, **87 of grade C** (deduced from the context and the alphabetical place, or read from a worn gloss) and 9 names (N: 5 from worn glosses, 4 from the clear reply of 1719). It is not the syllabary of 1723 used by the same court in Gesandtschaft Wien 144 (pull request 3366).

## Test

Protocol hashed before any transcription (`verification/PROTOCOLE.md`). Held out: the letter of 21 January and a postscript slip (images 017-018 left, 013 right).

| | Result | Best permuted key (5 seeds of 1,000) | Required |
|---|---|---|---|
| Grade A values equal to the gloss | **92 of 98 (0.939)** | 0.163 | 0.80, 60 places, 0.30 above |
| Letter triples of the two minutes | -1.970 | -2.045 | above every permuted key |

One measure each. The second margin is small: the copies used for it still had the misread sign described below. With the sign read as 8 it is -1.959 against -2.110; that second figure was not a test.

## The open 8

Both copyists of the undated minute wrote 539, 469, 592 where the key has 538 *re*, 468 *par*, 582 *si*. The hand makes one sign in two strokes, a small c and a short bar, unlike its closed 9. **This was noticed after the key had been applied** (`verification/AMENDEMENT-1.md`). Two new agents copied the numbers by shape alone, without being told what was expected: 486 of 489 groups agree. Read as 8, 54 of the 71 numbers with this sign are in the key; read as 9, 21. It is taken as 8 everywhere.

## Second readings

- **Clear text, copied again.** An agent masked every number, others copied the glosses and clear words from the masked images. Against the first copy: 122 differences in about 2,900 letters of gloss (mostly worn letters and word ends), 16 in about 7,700 letters of clear text.
- **Second reader.** Another agent received the numbers of the minutes with only the glossed values, not our reading. Of 82 deduced values it reached the same one for 76, another for one, and none for five. The differing value (185, *depuis* or *dernierement*) and 505 (*pretexte*?) were put back as gaps. We still count every deduced value as probable, never as sure.

## Doubtful places

- 40 *allemand*, 338-683-206 *joye*: the number replaces that very word, struck out but legible on the sheet.
- Written 772 (044 left): we read 372 *ma*, for *mariage*.
- 458 (044 right): "is not yet ‹458›"; 548 *retour* would fit, a slip of the writer. 331 (041 left): 381 would fit, for *manqué*. 599 (042 left): *sujet* does not fit; 499 *pour* would. All three are left as gaps.
- 008 right, line 13: 371 and 69 give no sense.
- "Father Tenman" and "Father Salerno" may be the Jesuits Tönnemann and Salerno; not checked.

## Prior art (23 Dec 2026)

No key and no edition found. Searched: this repository, its pull requests and issues (catalogue row 582 is another Bavarian envoy in Vienna, 1730-1735); DECODE's public search ("Törring", "Bayerisches Hauptstaatsarchiv": no record; "Gesandtschaft": Saxon ones only); two web searches. The life of Törring in the *Allgemeine Deutsche Biographie* tells of the mission of 1717 and the marriage talks but quotes no letter. **Not done:** printed studies of the marriage talks. We do not claim that these minutes are unknown.

For 1719, searched the same day: this repository, pull requests and issues (only this folder); DECODE's public search ("Bayerisches Hauptstaatsarchiv": no record); one web search for an edition of Törring's reports (none found). For the minute of 19 January: the pull requests and issues again and one more web search (none found); DECODE was not asked again.

On 24 Dec 2026, for the letters of 1718 and 1719 together, no key or edition found:

- DECODE, public search without an account: no record for "Törring", "Max Emanuel", "Bayerisches Hauptstaatsarchiv" or "Gesandtschaft Wien". "Bavaria" gives 154 records. The archive stands there as "Bavaria Main State Archive"; sorted by place, its records are all from one volume, Kurbayern Äußeres Archiv 4591 (1475-1625); so the search of 23 December under the German name could not find them. Others that are Bavarian: a key in Brussels (R940, 1553-1729) and keys in British Library Add MS 32270, the earliest dated 1741 (R7998); R8003 carries only the dates of the whole volume, 1719-1839. Judged by their dates and titles: **not compared with this key**.
- Cryptiana (its index, read in a saved copy, and the pages "Some German Ciphers: 1540-1815" and "Habsburg Codes and Ciphers", read online; the other pages not one by one): nothing on Törring or on 1718-1719.
- HCPortal (our copy of 23 Sept 2026: metadata of 1,493 cryptograms and an index of keys, not the live site): nothing on Törring, Max Emanuel or this archive.

## Remaining gaps

- Minute of 19 January 1719: 39 words that rest on a deduced value or on one copy, three not read (561 among them: now probable, still counted as not read), persons 727, 780, 784, 787, 789; 742 and 785 have only a probable name - blocker: workable; the minutes that follow it in the volume may name them.
- Minute of 4 January 1719: 34 words that rest on a deduced value, one not read, persons 757, 727, 728, 733, 736 and 756 - blocker: workable; volume 131 holds many more minutes in this code; the glossed letters of volumes 132 and 133 taken on 24 Dec 2026 do not name them; those of volumes 140 and 143 use another table.
- Letters of December 1718 (Wien 130): 733 in 12 places, 727, 742, 769, 772 - blocker: no-key-material; a glossed letter or the name list of the Munich code would settle them. 785 and 789 are now named by clear letters of June 1718, the December counts are left as made.
- June to November 1718 (Wien 130): 726, 727, 728, 733, 765, 766, 770, 772, 780, 782, 786, 787 - blocker: no-key-material; the whole volume has now been looked at. Pages with single persons only are listed, not copied.
- Persons and places from 723 on - blocker: workable; only a few carry a gloss, mostly worn; other letters of the volume may name them.
- 11 words of 1718 not read and 83 that rest on a deduced value - blocker: workable; about 60 more images of the volume carry glossed letters or minutes, not taken at full size.

## Escalation

- [ ] siblings: about 60 more images of the same volume with glosses or numbers, not used.
- [x] clear-pages: four letters with the decipherment of the time; none found for the two minutes.
- [x] known-keys: not the syllabary of 1723 (`mirandola1723`); catalogue row 582 is another envoy, 1730-1735.
- [x] print: 26 Dec 2026. DECODE public search (Törring, Max Emanuel, Karl Albrecht, Gesandtschaft Wien, Alonne and others), Cryptiana (German page, Habsburg page, code index) and the AI register of HCPortal: nothing on these letters. In print the marriage talks are known in outline: the *Allgemeine Deutsche Biographie* article on Törring, and A. Philipp, *August der Starke und die pragmatische Sanktion* (1907), pp. 11-12. Neither quotes these letters. Not seen: Hüttl, *Max Emanuel* (1976); Braubach, *Prinz Eugen von Savoyen*; De Leeuw on the d'Alonne keys was used through `dalonne1712keys` only.
- [x] key-rebuild: 81 values deduced from the context and the alphabetical place, grade C.
- [ ] retry: once more glossed letters are copied.

## Limits

- Volume 131 holds many more enciphered minutes (our survey guessed 8,000 to 10,000 numbers). Only the minutes of 4 and 19 January 1719 are read here. Neighbouring images 003-026 were looked at in small size and the images listed above at full size; we do not say that the volume has no clear text elsewhere.

- All copyists and readers are Claude agents; blind copies are not fully independent.
- Before the protocol was written, the coordinating agent had seen all images reduced to about 1,000 pixels, held-out pages included, to know the layout.
- Hashes are local only (`verification/GEL.txt`). Instructions to the copyists are hashed there but not included, because they name local folders.
- Protocol, programs and copies are in French or carry French comments.
