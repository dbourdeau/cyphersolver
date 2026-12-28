# Vienna, P.Vindob. G. HT 3: a wooden tablet with words that make no sense

Status: in progress (27 Dec 2026). Not solved. Tested and probably not a cipher of Greek or Latin prose; probably invented words, which is not proved.

Austrian National Library, Papyrus Collection, P.Vindob. G. HT 3 ("Zaubertäfelchen"; PERF 41; LDAB 5838; TM 64608). Wood, 7.2 x 13 x 0.8 cm, 4th-5th century, ink, Greek cursive; side A 12 lines, side B 11 lines.
The library's record (http://data.onb.ac.at/rec/RZ00008187) says "Inhalt unklar ... Geheimschrift(?); Magischer Inhalt(?)". Photographs: https://viewer.onb.ac.at/1020149D . Image rights were not cleared: no image is in this folder.

## Prior art

- C. Wessely, MPER V (1889 on the scan used; the library gives 1892), pp. 19-20, no. 8: prints the text and compares the play with number words in PGM IV 2957. `wessely1889.txt` is typed from the scan (archive.org, `mittheilungenausoste_0`).
- Cited by the library and **not opened**: Preisendanz-Henrichs, PGM II (1974), p. 236, T 1; Karabacek, Führer (1894), no. 41; Brashear and Hoogendijk, Enchoria 17 (1990), p. 41; Cauderlier (1992), no. 299; Worp (2012), no. 326. The Heidelberg scan of PGM II is behind a check against robots. One of these may explain the text.
- DCLP 64608 has metadata only. Two web searches found no reading.

## What the wood shows

- The letters are ordinary Greek cursive letters, not signs. A second reading was made from the photographs by an agent that had not seen Wessely (`blind_reading.md`). It has the same frame: `και σεν` / `και σενδε-` (A 2, 3, 4, B 4), `ονσενδε-` (A 5), `δεκα` and `ονδεκα` (A 6), `ικαρον.ικαιονκρον` (A 7), `και.ικαρ` (A 10), `και` at the head of B 4, 7, 8, 11.
- The letters between are often unsure (ε/σ, ο/ε, ι/τ/ρ, α/ω, δ/λ). A 12, B 1-3 and B 9-11 are too worn to test an idea on. In A 5 small high strokes, perhaps a letter, stand over the line; Wessely does not print them.
- Side A has a ruled column at the right with one group of looped strokes on each line. Wessely prints the same four strokes throughout; the groups at lines 1 and 10 look different from those at 11 and 12.
- Side B has a group at the left and another at the right of each line. Left, `κη` (l. 1) and `υκη` or `γκη` (l. 4) are the clear ones. They are not a regular series of numbers.

## Tests (`tests/`, on Wessely's 584 letters)

| Test | Tablet | Comparison |
|---|---|---|
| share of the 7 commonest letters | 77% | Greek papyri: median 63%, 1 in 20,000 windows as high; Latin prose: 65%, none of 20,000 |
| index of coincidence x 24 | 2.20 | Greek: median 1.68, 2 of 4,000 as high; Latin: 1.82, none of 20,000 |
| π | 1 | Greek: median 21, 1st percentile 9 |
| λ, υ | 3, 8 | Greek: medians 17 and 27 |
| four-letter Greek model, as written | -3.59 | real Greek -3.90 to -2.62 (1-99%); same letters shuffled -4.96 |
| best one-to-one key found by hill climbing | -3.69, no sense | enciphered Greek of the same length: -3.14 to -3.96; shuffled -4.42 to -4.55 |

- **Exchanging letters one for one or changing their order leaves the first two rows as they are.** So the tablet is not running Greek or Latin prose under a simple substitution or a transposition, as far as Wessely's letters can be trusted.
  The six best lines alone (173 letters) give 84% for the first row.
- The solver found no key that does better than the text as it stands. The text is Greek-like as written because of `και`, `σεν`, `δεκα`, `καρ` and the endings.
- `τριβικατον`, `ονδεκα`, `ενδεκατον`, `δεκα` look like number words; `καρδια(σ)`, `χειρος`, `κερδω` like nouns. No line makes a sentence.

## Ideas left

- **Invented words**, for a charm or as play, built from a few syllables (και, σεν, δε, κα, καρ, κον). This fits the counts best. It is the likeliest answer and is not proved.
- `ορχισκω σι` in l. 1 as ὁρκίζω σε, "I adjure you", followed by `και σε(ν)`, "and you": **not supported**. The second reading has nothing like it in l. 1, whose middle is worn.
- A list with shorthand signs beside it, as in the Greek shorthand manuals: the column at the right would suit it. The tetrads of the manual use real words, and these are not.
- Another language in Greek letters: not tested. `και` in nearly every line speaks for Greek or play with Greek.

## Remaining gaps

- The whole text. Blocker: about half the letters are not sure on the photographs; needs infrared images or the wood itself.
- PGM II, T 1, and the studies of 1990-2012. Blocker: not open online to this project.

## Escalation

- Siblings: none known. Clear pages: none on the tablet. Known keys: the usual Greek number-letter cipher would not leave `και` standing. Print: Wessely read, later works not reached.
- Next: PGM II p. 236 and Worp no. 326, then new photographs.
