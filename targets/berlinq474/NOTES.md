# Berlin, Ms. or. quart. 474, f. 1r: an owner's note in cipher in a Coptic psalmody

Status: finished (27 Dec 2026): all 48 signs deciphered with the plain text on the page, key of 17 letters. The language is Arabic; the book is Coptic (Bohairic) and Arabic.

Staatsbibliothek zu Berlin, Ms. or. quart. 474 (Acc. 6656), a psalmody for the month of Choiak, 247 leaves, Coptic and Arabic. L. Störk, *Koptische Handschriften 4: Die Handschriften der Staatsbibliothek zu Berlin, Teil 1: Liturgische Handschriften 1*
(VOHD XXI,4, 2002), pp. 146-147 and following, dates it 1760/61 (hand I, up to f. 51) and 16th/17th century (hand II). The page has six lines of plain Arabic verse on the birth and work of Christ,
then two lines of cipher, the word تفسيره, "its explanation", a line of plain Arabic, and a few small words at the left.

- Scan: Staatsbibliothek zu Berlin, digital collections, PPN87614802X, image 5 = f. 1r (Public Domain Mark; IIIF `https://content.staatsbibliothek-berlin.de/dc/87614802X-0005`)
- Catalogue: VOHD XXI,4 is open at the Göttingen Academy repository (rep.adw-goe.de, handle 11858/2336); photograph of the page on p. 262

## What the catalogue says

"1r-7v: Kolophon (6v) Vgl. die Abb. Zur Kryptographie vgl. F. Wüstenfeld, in: Nachrichten von der Königlichen Akademie der Wissenschaften zu Göttingen 1879, 349-355."
It prints a photograph but no transcription, no reading and no key. Wüstenfeld's article (read here, with its plate) is about the military manuscript Gotha 258. His alphabet is another one: there ا is a branched sign, ل is like ٣ and ر is a plain ر.

## Decipherment

The plain line explains the first six words of the cipher; the small words at the left give the other four. The signs run letter for letter with them (`signs.txt`, `clear.txt`, `key.tsv`):

    هذه . الكتاب . المبارك . تعلق . العريف .
    بقطر . كاتبه . جرجس . عبد . الملاك .

"This blessed book belongs to the cantor Buqṭur (Victor). Its scribe: Jirjis ʿAbd al-Malāk."

- 48 signs of 16 kinds, 17 letters, dots counted. A dot on the line divides the words.
- The dots of ب ت ي ف ق ج are kept as in ordinary Arabic: ت and ي share a caret and differ only in their dots, and so do ق and ف.
- د and ذ share the small wave. The writer leaves the dot of ذ out in the plain line too (هده).
- Not in the text: ث ح خ ز ش ص ض ظ غ ن و.
- The cipher corrects the plain text. تعلق seems to have one dot in clear, but two in cipher, so ق. And the scribe's name, badly dotted in clear (جرجس could be taken for حسين with something before it), is certain from the cipher.
- عريف is the title of the leader of the singers in a Coptic church (background, not checked here in a source).
- "Its scribe" may mean the writer of this note or of a part of the book. The page does not say which.

**The date.** After a bracket the plain line ends ٢٦, a stroke like ل, and ١٢٦٤. If ل stands for Shawwāl, as in Ottoman dates (from general knowledge, no handbook seen), this is 26 Shawwāl 1264, about 25 September 1848 (calculated).
The year alone, taken as Hijri, runs from 9 December 1847 to 26 November 1848. A year of the Martyrs, 1264 = 1547/48, would be earlier than hand I, which the catalogue dates 1760/61. The note is then an owner's or dealer's entry some 90 years younger than the first leaves.

## Checks

- `key_test.py` (output `key_test.txt`): with each sign at its commonest value, 47 of 48 agree with the plain text; the one that does not is ذ/د. With the letters shuffled 100,000 times: 20.1 on average, 27 at most.
- A second reader (a separate model session, not told the result) transcribed the cipher and the plain text from the scan: the same 48 signs, 10 words and names. It pointed out that ذ and د are one sign, which corrected the first table here.

## Not read

Under the scribe's name stand two more marks and a dash. The first looks like the cipher sign for ر, the second may be a closing flourish. Not read; they may not be writing in cipher at all.

## Transcription doubts

- knot with two dots (word 4) - read: ق; checked: image, decode, transcription; it has an extra arm that the ق of word 6 lacks; the word needs ق
- dot beside the X (word 8) - read: part of the sign, ج; checked: image, decode, transcription; it stands beside both X signs and apart from the word dot
- wave (words 1 and 9) - read: ذ and د; checked: image, decode, transcription; one shape, no dot in either
- slanting strokes over some signs - read: vowel marks; checked: image, decode; the plain line has the same strokes in the same hand

## Remaining gaps

- two marks and a dash under the scribe's name - blocker: too-short; perhaps a flourish
- signs for eleven letters that the text does not use - blocker: no-key-material

## Escalation

- [x] siblings: Ms. or. oct. 228 f. 12r, the other cipher note in the Berlin Coptic catalogues, tried with this table: no sense, and most of its signs are figures not used here. In quart. 474 itself images 3-6, 16-18, 106-108 and 497-503 were looked at (flyleaves, first and last leaves): no other cipher and none of the names. The catalogue puts a colophon on f. 6v; that page is hymn text on the scan. The other leaves were not looked through
- [x] clear-pages: the explanation stands under the cipher
- [x] known-keys: Wüstenfeld 1879 compared, a different alphabet; al-Būnī's figure alphabet does not fit
- [x] print: Störk 2002 has no reading; a web search for the shelfmark with "Kryptographie" and "Geheimschrift" found nothing; Qalamos was offline
- [n/a] key-rebuild: complete for the letters used
- [x] retry: every sign gone through again at full size

## Prior work

No published decipherment found. DECODE was not searched: the note is not a letter or a diplomatic cipher, and no DECODE record is known. Qalamos (offline on 27 Dec 2026) may carry a description.

## Images

Figures cut from the library's scan (Public Domain Mark).
