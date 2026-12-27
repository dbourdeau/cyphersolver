# Second look at the images, 27 Dec 2026 (N.73 and N.34)

Work by Claude Opus 5.6 agents run by Brice Dudout. It re-reads the page images and the photographs of the table; the key is the same
1812 table (SHD "B n° 30", photographs by J.-F. Bouchaudy, not reproduced). No person has checked the signs yet.

## What was wrong
Several gaps of N.73 were put down to the Spanish copyist. Most were **our own misreadings of the image**: this hand writes 1 like a
long s, easily taken for 8 or 5. On the image the copy is good. Read again:

| place | first transcription | image | entry | gives |
|---|---|---|---|---|
| A1 | 839 | 139 | qu'ils | qu'il n'y a |
| A1 | 1036 | 1016 | le | dans le Midi |
| A1 | 934 | 954 (second reader: 954, or 934) | bi | proba-bi-li-tés |
| A1 | 343 | 345 | Simple | does not fit (365 = li is wanted) |
| A3 | 759 | 719 | peu, x, t | ne peu-vent |
| A3 | 1036 | 1096 | re | compa-re-s |
| B1 | 344 | 544 | de | régiments de |
| B5 | 1322 or 1522 | 1122 | ri | maté-ri-el |
| N.34 D2 | 208 | 238 | R | renf[o]rcer, the o missing |
| N.34 D5 | 88 | 58 | aux | au contraire |
| N.34 D8 | 62 | 64 | ser | pas-ser |

Cells of the table read again: 598 is "bas" (we had "en, s"), 349 "les" (we had "le"; read by us, not by the blind reader), 495 "Cen, t"
(we had "car, t"), 1134 "san, s, t", 1085 "ue, s" (we had "nef?"; blotted), 1011 "Fois" (we had "soir"), 1006 "flo" or "slo", 447 "impos".
`../key_1812_entries.tsv` is left as it was frozen; these readings correct it.

## How
1. `CRITERION.md` was written and hashed (`CRITERION.sha256`) before any image was opened in this round. The hash is local, not lodged elsewhere.
   It lists the values we expected from the sense; they were known beforehand, so they are not blind.
2. A separate agent copied every number from the page images, without the first transcription, the table or the purpose
   (`transcription_v2.txt`). It saw the clear text around the runs. It found 176 and 267 numbers, the same counts as before. It gave alternatives at
   N.73 P3 954 or 934, P5 821 or 828, P7 719 or 759, Q3 1153 or 1193, Q7 1279 or 1379; N.34 R1 112 or 113, R7 249 or 259, R10 58, 88 or 18,
   R13 64 or 62, R15 186 or 180, R18 920 or 320.
3. Another agent read 84 cells of the table from their numbers alone, wanted cells and settled ones mixed. The settled entries came out as before, except 495.
   It was unsure of 525, 821, 1011, 1085, 1096, 1134 and 1195.
   Our count follows that preferred reading. 1085 counts as sure by rule b: u is wanted in two words, couvrir and particulière, and "ue" does not contradict it.
4. `count.py` gives `status.tsv` and `result.txt`. Every number not listed in `exceptions.tsv` is counted as sure; that sorting was done by one agent that knew the text.

Both blind readers are the same model as the first reader.

## Result

| | numbers | S, sure by the rule | T, only the opening or the sound of the entry fits | G, gap |
|---|---|---|---|---|
| N.73 | 176 | 157 (89.2') | 15 | 4 |
| N.34 | 267 | 252 (94.4') | 8 | 7 |
| both | 443 | **409 (92.3')** | 23 | 11 |

**This is under 95', by the rule fixed beforehand.** The rule wanted the entry to go straight into the sentence. The writers often use only the
beginning of an entry: "bas" for ba (battre, probabilités), "vis" for vi (environ, San Vicente), "Compagnie" for com (comte, comparés),
"Cheval" for che (tâche, marche). The class T was set up after the cells had been read, so S and T together (432 of 443, 97.5') is an observation,
not the result. The earlier count of N.34 (250 certain) took such uses as certain; the two counts are not made in the same way.
Control on the expected values: 9 of 22 are the opening of the entry read blind in their own cell; dealt at random over the cells 1000 times, mean 0.7,
99th percentile 3, highest 4.

## Gaps
- N.73: 345 (li?), 1186 "ce" (impos-ée?), 436 "Mande" (d'?), 1006 "flo/slo" (le?).
- N.34: 238 (the o of renforcer), 525 three times (d'Erlon: first letter of the cell l, f or s), 266 (flanc), 981 and 372 (mener).
  The figures are clear on the page; it is the number and the table entry that do not agree (for 525, the first letter of the cell is in doubt).
  A second copy, the French minutes or Scovell's papers would.
