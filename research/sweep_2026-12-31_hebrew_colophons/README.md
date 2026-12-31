# Hebrew books outside the Geniza sweep (31 Dec 2026)

By Claude Code. Aim: scribes' names and notes in atbash or another letter cipher in Hebrew books, and the eight Paris volumes that the 25 December sweep left unopened.

**Result: no enciphered text in the material below, so `candidates.json` is empty; three pages hold keys: letter-swap alphabets in Hébreu 1456 and Hébreu 633, and the ring-letter Alphabet of Metatron in Hébreu 394.** The other finds of this kind came from the machine transcription of the National Library of Israel's images, which
also covers Firkovich books: four rows in `sweep_2026-12-31_geniza_text`.

## Paris, BnF (images at 700 px, viewed as contact sheets)

| Volume | Views seen | What is there |
|---|---|---|
| Hébreu 633 | 6-579, the whole book but view 44, which would not load | prayers, poems, lists of readings and calendar tables; divine names in prayers on ff. 211 and 222-224, the 42-letter name among them. View 513 is upside down: an order of poems for New Year and a remedy. **View 535 is a page of cipher keys**, see below; f. 263r beside it (view 536) is a damaged leaf, written sideways, with rhyming magic words of the kind אטופה קטופה (not tried). No enciphered text |
| Hébreu 326 | 270-310, all (ff. 133-153) | f. 143r, the charm against a thief: **a Latin prayer in vowelled Hebrew letters** ("omnipotens sempiterne Deus, qui ..."), not a cipher. The rest is law and chronicle |
| Hébreu 763 | 45-75 (ff. 19-34) | kabbalah; the letter circles of ff. 26v-28r are Abulafia's permutations, labelled by the author |
| Hébreu 394 | 1-535, the whole book | lists of tractates, law and Talmud in ordinary cursive, blank leaves at the end. **F. 175r is a ring-letter alphabet**; ff. 179r-180v divine names, see below |
| Hébreu 851 | 1-187, the whole book but one view | kabbalah, the 42- and 72-letter names, sefirot tables, amulets and recipes. Rows of ring-letter signs on ff. 9r, 23v and 24r, given as charms to copy. Shrinking triangles of letters; an amulet against Lilith on f. 75 (view 158). View 159: 39 three-letter names, see below |
| Hébreu 1165 | 300 to the binding, all (from f. 130; writing ends about f. 171) | surgery, then recipes in ordinary script, some in the vernacular in Hebrew letters; late notes in a Latin hand |
| Hébreu 1456 | 270-330, all but 310 (ff. 131-161) | sermons; **f. 136r is a table of eight substitution alphabets**, see below |
| Hébreu 632 | 1-315, 310 views loaded | festival prayers, ordinary Hebrew; Latin pen trials upside down on ff. 120r and 125v |
| Hébreu 1103 | 1-237, the whole book but views 203, 205 and 226; the last four, after the binding, would not load | geomancy in Judaeo-Arabic. The dots are the sixteen geomantic figures, not a cipher |
| Hébreu 1421 | 1-173, the whole book; the last four, after blank leaves, would not load | amulets and recipes in Judaeo-Arabic. Ring-letter signs given as charms to copy (among them views 17, 25-29, 48-51, 77, 96, 100, 113), shrinking words, and squares of number-like signs (views 74, 78, 102, 120). No running text in signs. Not tried |
| Hébreu 1443 | 1-72, all | a pocket book in cursive: recipes, notes and accounts, all in ordinary letters |
| Hébreu 1479 | 1-47, all but 30-33 | only its pieces 6 and 7 are online here: rules for a school in Italy, and a printed menorah amulet with the 42-letter name. No signs |

2,360 images. A name in atbash would look like ordinary Hebrew at this size: the pages were screened for signs and for odd passages, not read.

**Key table, Hébreu 1456 f. 136r (view 280):** neighbour pairs (א-ב, ג-ד), atbash, albam, az-bu (א-ז, ב-ו), atbah, ayak-bakhar, ahas-beta, ar-bak (א-ר, ב-ק). The writer uses them to derive the 42-letter
name from the first verses of Genesis and cites Rav Hai Gaon. Three of the eight were not in our scan; they were added to `sweep_2026-12-31_geniza_text/scripts/fastscan.cpp` and run on both text sets.
Nothing above chance: single short lines, no sense, no manuscript with a run of hits.

**Key page, Hébreu 633 f. 262v (view 535):** a page headed with two lines I cannot read safely, then one letter-swap system to a line. I recognise ayak-bakhar (with a second line of the same letters tripled), atbash
(with the note "turn the pairs round", הפוך התיבות), ahas-beta, albam, the alphabet backwards, and atbah with its sums (10, 100, 1000) written under the pairs. Between them stand **three sentences that use every
letter once**: "אגריפס המלך צחק בדת ושעטנז" (22 letters), "הקץ עצל דיך מנום גרש כזב פן תסף חטא" and "הצל נפשי מן כף חטא תעבזך גם קץ וסדר" (27, with the final letters; a few letters of the third are doubtful).
The second is the key sentence of Cambridge Or.1080 J277 with two words exchanged; the other two were not in our notes. The page does not say how they are used. **Not used here to decipher anything**, see "Left for George Lasry".

**Ring-letter alphabet, Hébreu 394 f. 175r (view 392):** "the alphabet of Metatron, prince of the Presence, with its tradition": each Hebrew letter with its sign made of rings and strokes, and a remark on its shape.
This is a known text (I. Weinstock, "The Alphabet of Metatron and its interpretations", *Temirin* 2, 1981, pp. 51-76, in Hebrew; not seen here, cited from a 2023 article on Oxford, MS Michael 473). Key material, not a message.
The rows on ff. 179r-v (views 402-403) are not written with it: they are the letters of **YHWH in their ordinary shapes, drawn with rings**, each beside a magic name and its use. As I read it, the text counts the
crowns drawn on the points up to the name of 72. Ff. 180r-v: tables of the 72 names and words of the 42-letter name.

**Three-letter names, Hébreu 851 view 159:** 39 names in three sets of 13, for a round amulet; the page names no source. Written as three runs of 39 letters they are **the first letters of the words of
Psalm 91**: the first set matches in 34 of 39 letters from verse 1, the second in 30 from verse 6, the third in 23 from verse 12. The best match anywhere in the Bible for the same letters shuffled is 12 or 13
(`scripts/verse_initials.py`). Some of the misses are my doubtful readings of the page. A shortened psalm, not a cipher.

## Catalogues

- **Bodleian Hebrew catalogue files** (`bodleian/hebrew-mss` on GitHub, 1,737 records): 40,271 Hebrew letters and 117 colophons, scanned with the systems of the Geniza sweep. No cipher.
- **Printed catalogues on archive.org** (British Museum I-III, Bodleian 1886 and 1906, Cambridge 1876, Adler, Trinity, Columbia, Berlin, Munich, Paris): the scan text holds **no Hebrew letters
  at all**, so the colophons cannot be scanned from it. English and German words for cipher gave only numerals and "decipher". This route is closed until someone reads the pages or makes a new OCR.
- **SfarData** (the database of dated Hebrew manuscripts) refused access. In the literature searched, only the known T-S NS 246.26.2 (903/4) came up.

## Left for George Lasry

Daniel Bourdeau asked on 31 Dec 2026 that unsolved Hebrew ciphers be recorded, not solved, and left for George Lasry. That covers leads 13183 and 13184 (what is not read of them) and 13185 (Samaritan). A trial of the
Hébreu 633 sentences on the machine transcriptions of `sweep_2026-12-31_geniza_text` was stopped before it finished and its output was not used. The Metatron alphabet was not compared with the ring-letter ciphers of the
Geniza (catalogue 3757 and its family). The full list, with links, is in
`research/hebrew_for_lasry_2026-12-31/`.

## What is left

1. The nine written or possibly written views that would not load after four tries: Hébreu 633 view 44, 1103 views 203, 205 and 226, 1456 view 310, 1479 views 30-33.
2. (Closed: Hébreu 1103, 1421, 1443 and 1479 were paged, see the table.)
3. Colophons of dated books: SfarData or the National Library of Israel's catalogue, by a person.
