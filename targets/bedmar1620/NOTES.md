# bedmar1620: two cipher passages in the papers of the Count of Gondomar, Brussels, summer 1620

Status: in progress. View 152 is read in part: 64 of 80 words (80.0%). The letter of the Marquis of Bedmar of 5 August 1620 has its clear translation of the time in the same volume.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Madrid, Biblioteca Nacional de España, MSS/18421, letters received in 1620 by Diego Sarmiento de Acuña, Count of Gondomar, Spanish ambassador in London. Found, copied and read by Carlos Ortega (coforfe) with Claude Code, issue #4580, 28 December 2026; CC BY 4.0. Study and all files: https://github.com/coforfe/cartas-gondomar-1620.

| Text | Where | Signs | State |
|---|---|---|---|
| foot of a letter from Brussels, summer 1620 | [view 152](https://bnedigital.bne.es/bd/es/viewer?id=bf885291-2019-47d3-9417-42ee70347e93&page=152) | 151 | no gloss and no translation found; read in part, [reading](reading_152.md), [English](translation_152.md) |
| copy of a letter of the Marquis of Bedmar to Philip III, 5 August 1620 | [views 177-178](https://bnedigital.bne.es/bd/es/viewer?id=bf885291-2019-47d3-9417-42ee70347e93&page=177) | 820 | [clear translation of the time](contemporary_1620-08-05.txt), views 178-179 |

## What view 152 says

The Duke of Bavaria has come to some arrangement with the Protestants of the Union in Germany. The Union, free of his forces, can now go to resist the army of His Majesty. This fits the treaty of Ulm of July 1620 between the Catholic League and the Union, and Spínola's army, which was to enter the Palatinate. That is an inference of Carlos Ortega; the letter names neither. An earlier version had "resist those of Bohemia"; the printed key gives 401 = *Su Majestad*.

## The cipher and its key

About 300 signs: letters and syllables with several signs each, and numbers and marked signs for words. Syllables are changed by rule (*fan* = sa, *gan* = ta, *san* = ra).

- **The key was already in print.** José Luis Rodríguez Gómez reconstructed this *cifra general* from a letter of the Count of Oñate to Archduke Albert (Vienna, 28 June 1620, RB II/2209, doc. 69) in *Avisos. Noticias de la Real Biblioteca* 28, no. 98 (2022), pp. 6-8.
- Carlos Ortega rebuilt it without that article, from the decipherments that Gondomar's office wrote on about 47 views of the volume ([table_v2.tsv](table_v2.tsv), which also uses the letter of 5 August). He then compared the two: of 185 entries that can be compared, 106 agree, 27 agree in part and 52 differ. Most of the differences are in the word signs, where his table is weak.
- [key_152.tsv](key_152.tsv) has the 70 signs of view 152 with the source of each value: 124 of the 151 signs in the text take the value of the article, 22 that of his table, 5 have none. View 152 was not used for either. Zin is *que* here, as in the glosses (105 uses); the article has *qui*.
- The whole table of the article is not copied here.

## Checks

- `python decode.py --check`: the decryption is the output of the key; 64 of 80 words without a mark.
- By Carlos Ortega's report, not repeated here: with the article and his table together (without view 171, which holds half of the same text), 213 of 342 words (62%) and 81.3% of the letters of the letter of 5 August agree with its translation; 200 shuffled keys reach 24.1% of the letters at the 99th percentile and 24.3% at most (the contributor’s repeated run of 28 December 2026). His table alone gives 196 words (57%). On the 20 glossed views, each read with a table that had not seen it, 894 of 1,678 words come out whole (53%).
- The review compared neither copy with the images, but for the four signs 4 on the contributor’s figure, and the article was not opened. No person has checked the copies or the reading.

## Transcription doubts

- 4 (view 152, four places) - read: 4t = l in *los*, *del* and *dificultará*, plain 4 in *en[t]rada*; checked: image, decode. The contributor looked at the photograph again on 28 December 2026 (version 2 of the copy, [figure](https://github.com/coforfe/cartas-gondomar-1620/blob/main/docs/img/vista152_cuatros.jpg)), and the review sees the same on that figure: the crossbar is there three times and is missing in *en[t]rada*. The plain 4 is o in the article and t in the table of Carlos Ortega; the word stays a hole. *di[?]ficultará* also stays one, for the sign before *fi*
- 8 27 v+ 93 v (line 2) - read: as given; checked: decode; they give *de e de man* and no sense

## Remaining gaps

- five signs with no value (420, 22_, zu+, Z, sel) and 105^, which the article also leaves open - blocker: open-codes
- *[de] [e] [de] [man]*, *[paz]*, *en[t]rada* (plain 4), *nueu[o] [edo]*, *s[e]rá* - blocker: workable; compare the signs with the image and with the glossed views

## Escalation

- [x] siblings - the glossed views of the same volume gave table v2
- [x] clear-pages - views 178-179 hold the translation of the letter of 5 August; none was found for view 152
- [x] known-keys - the printed key of 2022, compared and used
- [ ] print - no edition of the letter of view 152 was looked for
- [ ] key-rebuild - the word signs of table v2 can be aligned again with the article as a guide; the volume has cipher on 90 views
- [ ] retry - the sign 4 was checked on the image (28 December 2026); the other holes were not

## Credit

Carlos Ortega: finding, copies, table, comparison and reading, with Claude Code (CC BY 4.0). José Luis Rodríguez Gómez: the key in print (2022). Gondomar's office: the decipherments and the translation of 1620. Images: Biblioteca Nacional de España, not copied here.
