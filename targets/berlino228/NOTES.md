# Berlin, Ms. or. oct. 228, f. 12r: two lines of figures in a Bohairic hymn book

Status: in progress (27 Dec 2026). Not solved. 32 signs, transcribed from the library's scan; no hypothesis beats its control.

Staatsbibliothek zu Berlin, Ms. or. oct. 228 (Acc. 6658; Stern no. 48), hymns for feasts and fasts, 82 leaves, Coptic (Bohairic) with Arabic headings, 17th century. The catalogue VOHD XXI,6, no. 26
(printed pp. 85-88, photograph of ff. 11v-12r) says "Bl. 12r unten eine Zahlenschrift (s. Abb. oben)" and refers to A. Gacek, *Arabic Manuscripts*, pp. 199 and 245-246, on secret scripts. No reading is given.
Scan: PPN896518736, image 27 = f. 12r (Public Domain Mark; IIIF `https://content.staatsbibliothek-berlin.de/dc/896518736-0027`).

The figures stand under the end of a hymn, below a ruled line, in what looks like the ink and pen of the text. All 82 leaves (images 5 to 168) were looked through on the scan at reduced size: no other line of figures, no scribe's note in clear.

## Transcription

`transcription.txt`, `signs.txt`. Figures ٢ ٣ ٤ ٥ ٦ ٩, strokes like ١, one sign like ط, and a joined group at the end of line 2 that may be plain letters. 2 and 3 are hard to tell apart in two places.

## Tried, all with controls

Word model: the Arabic Bible of Van Dyck (ebible.org, arb-vd), with Coptic names and scribes' words added. Controls are the same signs shuffled.

- **al-Būnī's figure alphabet** (1 = ا ي ق غ, 2 = ب ك ر, 3 = ج ل ش ...), which Vat. copt. 72 f. 51v has as a table with dots for tens and hundreds: right to left as good as 49% of the shuffled lines, left to right 54% (`solve.py`). The same program recovers a planted sentence of 31 letters.
  The figure 2 makes up about a third of the signs; with this alphabet it should be about one in eight.
- **One observation, not a reading.** With that alphabet line 1 begins 2 1 2 5, 3 2 3 6. The second group is جرجس, Jirjis, and the first is كاتبه, "its scribe", with the ت left out. Shuffled lines give some scribe's word (one letter wrong allowed) before some common name in about 0.6% of cases (`fit.py`), so about 1% for the two directions; the word lists were made after the pattern was seen.
  What follows makes no words. Two of the figures read 3 are doubtful.
- **Any one-to-one alphabet**, for full letters and for undotted letter shapes, by hill climbing: nothing that makes sense; the scores lie within or just above those of the shuffled lines, which had fewer restarts (`sub.py`).
- **Pairs of figures as coordinates** (group and place) in ten arrangements of the alphabet, both directions, both orders, strokes counted or taken as dividers: best result no better than 53% of the shuffled lines (`pairs.py`).
- **The alphabet of the other Berlin note**, `targets/berlinq474`, and Wüstenfeld's of 1879: no sense by hand; most figures here do not occur there.

## Transcription doubts

- fifth and seventh figures of l. 1 - read: 3; checked: image; could be 2
- b (l. 1) - read: a sign like ط; checked: image; perhaps a form of 8 or 9
- last group of l. 2 - read: S; checked: image; joined, perhaps صـں, مس or a closing mark

## Remaining gaps

- the whole text - blocker: too-short; 32 signs, no plain text beside it, sign values not known

## Escalation

- [ ] siblings: the manuscript itself is done; other books by the same hand not looked for
- [x] clear-pages: none in the manuscript
- [x] known-keys: al-Būnī, Wüstenfeld 1879, berlinq474
- [ ] print: Gacek pp. 199, 245-246 and Casanova, *Journal asiatique* 1921, pp. 47-50, not seen
- [n/a] key-rebuild: no key yet
- [ ] retry: after Casanova's tables
