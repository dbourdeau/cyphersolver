# Five minutes of the Bavarian legation in Vienna, 1718-1719, read with the code table in The Hague

Status: **read in part** (four minutes raised, one new): 4 January 1719 stands at 272 of 286 words (0.951), but three of these rest on a number with a doubtful figure in both copies (without them 269, 0.941), so it stays read in part until those numbers are checked on the images; the other four stand between 0.927 and 0.943. Added to [torring1718](../NOTES.md), which Brice Dudout found, copied, tested and read in part; nothing in his files is changed. By Andrew Beling (ajbeling), with AI agents, 25 December 2026. No person has checked the readings against the images.

**What is new.** The code of these letters stands, almost whole, on a sheet in The Hague on which d'Alonne rebuilt it in 1707 (Nationaal Archief 1.02.20 inv. 17, scan 94; see [dalonne1712keys](../../dalonne1712keys/NOTES.md)). Its number is the number of 1718-1719 plus 27. With it the words that rested on a deduced value now rest on a second, independent witness, and most open numbers get a value. The minute of 25 January 1719, copied by Brice Dudout's agents but "not read, not published", is read here for the first time as far as we know: [French](minute-25jan1719/reading_fr.md), [English](minute-25jan1719/reading_en.md).

## Counts

One word = the numbers written for one word. A person's number counts as a word.

| Minute | Words without the persons | Read | All, with the persons | Read, persons named by a gloss or a clear document | Read, with persons known from the context | Share in `../profile.json` |
|---|---|---|---|---|---|---|
| Express, January 1718 | 281 | 275 (0.979) | 315 | 292 (0.927) | 300 (0.952) | 0.714 |
| 29 January 1718 | 159 | 156 (0.981) | 170 | 159 (0.935) | 163 (0.959) | 0.724 |
| 4 January 1719 | 209 | 206 (0.986) | 286 | 272 (0.951) | 281 (0.983) | 0.689 |
| 19 January 1719 | 200 | 196 (0.980) | 259 | 242 (0.934) | 249 (0.961) | 0.668 |
| 25 January 1719 (new) | 119 | 115 (0.966) | 174 | 164 (0.943) | 169 (0.971) | - |

`python count.py` gives the first four, `python decode.py` the last. Slips of the writer count as not read even where the meant word is plain. `words_added.tsv` lists every word that did not already rest on glossed values, with both witnesses. The word division of the four older minutes is Brice Dudout's; two groups fewer than in his count of 29 January and one fewer in that of 19 January come from the way we join and drop struck groups.

**Independent recount.** A second agent counted all six texts with a script of its own, wrote down which words it held to be unread before it saw our list, and compared afterwards. It took two words back that we had counted (371.692 on 29 January, 68.47 on 19 January); its other classes agree after it had corrected its own list in six places. It also checked the readings of 25 January and of the leaf against transcription and key, and nine lines on images 031 and 032; its corrections are in.

**Proposed texts of the four older minutes** (26 December 2026, asked for in the review of #3983): [readings_proposed](readings_proposed/CHANGES.md) has Brice Dudout's French and English with the words the table adds, a list of every change, and `check_texts.py`, which compares the texts with the numbers and with `count.py`. They are for Brice Dudout to accept, change or refuse; `../reading/` is as it was.

## How the cipher works

A one-part French code: numbers rise with the alphabet, each for a letter, a syllable or a word; persons stand from 722 on. In the minute of 25 January, 264.214.326.278 is *fl* + *em* + *in* + *g*, Count Fleming; 264, 278 and 326 have glosses of 1718, and 214 is *em* because the table in The Hague has *em* at 241 = 214 + 27.

## What the table adds

- Of the 87 values that Brice Dudout had deduced (grade C), 66 stand in the table letter for letter, and most of the rest differ only in spelling or ending (162 *cote*, table *costé*; 212 *el*, table *elec*; 451 *oit*, table *oient*). Not confirmed: 734, a person, for which the table has nothing; 595 (*souvent*; the table is written over there, *souvent* or *souverainet*); 667 (*vos*, table *voye*); 670 (*vous*, table *voul*). In the last two the table has the wanted word one number on, and the glossed key of 1721 has *vous* at 697 = 670 + 27, so near *vos* and *vous* the Munich list and the table seem to be one number apart. 670 counts as read, by the gloss of 1721; 595 and 667 count as not read.
- Open or doubtful numbers now read: 185 *depuis*, 505 *pretexte* ("je pris le pretexte de lui dire"; the last letter of the clear word *pris* is written over), 335.565 *intentions*, 502 *premier*, 518 *puis*, 537 *ray*, 233 *Espagne*, 112.212 *Buel*, with "premier referendaire" (Baron Buol); 426 *nir*, 610 *temps*, 517 *public*.
- 186 is *derniere* ("dans la derniere audiance", 25 January). `../key.tsv` has *demi*, from one gloss in Wien 132-133; perhaps *derni*. The table has no *demi*, and *derniere* stands in alphabetical place between *depuis* and *des*.

## Persons

`names.tsv` gives every number with its basis: gloss (723 the Emperor, 735 the Electoral Prince), clear document, or context. Most were found by Brice Dudout. New here: 722 the Pope, because the writer of 19 January first wrote "le Pape", struck it out and put 722 (image 021 right). 733 as the Elector was his proposal; the minute of 25 January supports it ("dequoi vous pouves asseurer 733") and the place in the list too, before 734 the Electress and 735 the Electoral Prince. 784 is Countess Prunner: the envoy's draft in clear (image 027 right) says of her what this minute says of 784.

## What was happening

Max Emanuel of Bavaria wanted an archduchess for his heir. In January 1719 his envoy, who names himself "comte Terring" in this minute, had an audience of Emperor Charles VI and got an answer that promised nothing but "his own time". On the 25th he reports how Prince Eugene took it ("as good as an assurance, and what does he always mean with his time?"), that Fleming, for Saxony, had heard much the same, and how Countess Prunner carried the news to the Empress Amalie. The bishoprics of Münster and Paderborn were also at stake for a Bavarian prince. The marriage came in October 1722, with the archduchess Maria Amalia. Sources: the minutes themselves; the Elector's clear letter of 11 January 1719 and de Wilhelm's of 24 and 31 January (see `../NOTES.md`); for the marriage, *Allgemeine Deutsche Biographie*, article Karl VII.

The first words of the Emperor's answer are quoted in German in the minute, "daß es Ihn erfreuen würde, zu seiner Zeit etc." The envoy's draft of the answer in German stands in the margin of image 026 left and has the same words, *erfreuen* and *wann die Zeit darzu kommen wirdt*; we read only so much of it.

## Transcription

Images 029 right to 033 left of Gesandtschaft Wien 131 were copied twice from the archive's full-size images by agents that did not see each other's work. Of 235 numbers that stand (not struck out) 223 agree at once; ten of the others are two lines struck lightly and dotted for restoration, which one copyist left out. `minute-25jan1719/transcription.txt` has the clear words, the struck words and the additions.

## Transcription doubts

- 030 left, line 5, 67.171.47: both copies differed (191, 171); the image has 171. *au-di-ance* is written 67.191.47 everywhere else. Checked: image. A slip; counted as not read.
- 030 left, line 2, 278: one copy 279. Checked: image and the same word eight lines on, 278.
- 030 left, line 17, 667: last figure written over; both copies 667. The table has *voye* there; *vos* is wanted, as in the express of 1718. Not read.
- 031 left, line 4, 727: elsewhere the archduchess; here "la reponse 727 en a eu". 527 *qu'il* would fit. Not read.
- 032 right, line 9, 529 *quoi*: "ou de 529 ministres"; *ses* is wanted. Not read.
- 4 minutes of 1718-1719: places settled on the image are in `FIX` in `count.py`, each with its image.

## Remaining gaps

- The names behind 736, 763, 767, 768, 770, 780, 786, 787, 789 - blocker: no-key-material; the table in The Hague has the persons of 1707, not those of 1718. The name list of the Munich code, or a glossed letter that uses them, would settle it; none has turned up in Wien 129, 131-133, 140 and 143.
- The writer's slips, struck or doubtful numbers (20 words in the five minutes) - blocker: no-key-material; only the fair copies received in Munich would show the right number. We do not know that they survive.
- Persons known only from the context (733, 727, 737, 742, 757, 785) - blocker: no-key-material; as above.

## Credits

The clerk in Vienna who wrote the decipherment over the letters of January 1718; Abel Tasien d'Alonne (table of 1707); Karl de Leeuw, who found and described the table; Brice Dudout, who found the letters, rebuilt and tested the key, and read the four minutes first; Andrew Beling, with AI agents (table copied, code matched, gaps closed, minute of 25 January read).

Images: Bayerisches Hauptstaatsarchiv, Gesandtschaft Wien 129 and 131, https://www.gda.bayern.de (CC0 or Public Domain Mark); no image is copied here.
