# BnF Arabe 44, f. 182r: a scribe's prayer in invented letters, after an Arabic Psalter (1635 or 1636)

Status: read (13 of 14 cipher words given by the key; in one word two signs stand in each other's place). Not checked by a reader of Arabic.

## What it is

- Paris, Bibliothèque nationale de France, Arabe 44 (Ancien fonds arabe 19 A). Gallica btv1b11000425g, from microfilm. A Psalter in Arabic, made in Egypt, each psalm preceded by a note on its magical use (BnF notice).
  Bought in the East by (Benoît) de Maillet, with a Latin note by Ascari in front (view 5) that gives the contents and the year 1352 of the Martyrs and says nothing of a cipher.
- The BnF calls the copy anonymous and describes f. 182 as "prières magiques et marque de possession de Yūsuf ʿAṭiyya". It does not mention a cipher.
- F. 181v (view 186, right page): the colophon, in clear. "Finished on Wednesday, the third of al-nasi, in the year one thousand three hundred and fifty-two of the pure Martyrs." Then the Lord's Prayer.
- F. 182r (view 186, left page): five lines of invented letters, words parted by two dots. The fifth line goes on in clear: والمجد لله دائما, "and glory be to God always". Below, in other writing, a charm against fever and notes of owners.

## The cipher

One sign for each letter, 22 shapes, 72 signs, 14 words (`signs.tsv`, `words.tsv`). The leaf stands for both د and ذ, as undotted Arabic script would; every other sign has one value. The signs for ز and غ look like those ordinary letters with their dots; the other shapes are invented, or borrowed with another value (one like a 9 for س, one like a 2 for ف).
A left-out ك in المسكين was added above the line by the writer. That also shows the prayer was checked against its sense.

## How the key was found (26 Dec 2026)

- Found by the page-by-page sweep of the BnF's Arabic manuscripts. No key on the page or in the volume.
- The same two signs open six of the 14 words: ال, "the". The place, straight after a colophon and before "and glory be to God", suggested a scribe's prayer, and the common opening اذكر يارب عبدك, "remember, O Lord, your servant", fits the first three words
  sign for sign. Its values read on: "the poor one", "in the sea of sins and faults", and the name.
- The formula is a guess at the plain text, not a plain text found anywhere, so the outcome is entered as key recovered from ciphertext-only (the key was rebuilt from the cipher with a guessed formula as crib).

## Outside check: the same prayer in clear, signed by the same name

After the reading was finished, the BnF notice of Arabe 210 ("Copie exécutée par Irmiyā (f. 10)") was followed up. BnF Arabe 210 (Gallica btv1b10884523s) is the *Durr al-thamin* of Severus ibn al-Muqaffaʿ, finished on Tuesday 29 Baramhat 1350 of the Martyrs
(25 March 1634, Julian). At the end of its second chapter, f. 10 (view 12, left page), the scribe wrote in clear (`parallel_210.md`):
"Remember, O Lord, your servant who hopes for your pardon, the poor copyist, drowned in the seas of sins and faults, Armiya son of Sayyid al-Ahl".

- Nine of the 14 cipher words stand there in the same form and in the same order, the name included; a tenth differs only as singular and plural (sea, seas). The nine hold 46 of the 72 signs and 17 of the 22 shapes.
- Eight of the nine come straight from the key (40 signs, 15 shapes); the ninth is الغارق, where the slip has to be allowed for, so it does not test ق and غ directly. ق also stands in الحقير, and the sign for غ has the form of the ordinary letter.
- The five shapes not covered are ح, ج, ز, ت and ه. ح is supported by the owner's note lower on the same leaf, which reads in clear ملك العبد الحقير الذليل البايس الفقير مفتاح ..., "property of the servant, the lowly, the abject ...":
  the same two words in the same order as in the cipher, by another writer. ج, ز, ت and ه rest on "the helpless" and "its writer".
- الغارق, "drowned", stands there in full, so the swap of غ and ق in the cipher is a slip.
- The writer of Arabe 44's prayer is probably the same man, and then his father's name was Sayyid al-Ahl. The two books are about one and a half or two and a half years apart, by the date taken, and both came through de Maillet with a note by Ascari, which says little: his name stands in 27 of the library's notices of Arabic manuscripts.
- Handwriting (by eye, not a palaeographer's judgement): the colophon of Arabe 44 and f. 10 of Arabe 210 look like one hand: the small v over the س, the open lam-alif, the leaning alif of امين. Arabe 44 is written larger. The cipher itself cannot be compared.
- "Its writer" (كاتبه) is most simply the copyist of the volume: the clear words that end the cipher are in the same pen as the colophon before it.

## Deciphered twice

A second session of the same AI model (sweep of Coptic and Christian Arabic books, `research/sweep_2026-12-27_coptic`) found this page by itself on 27 Dec 2026, one day after the first reading. Its notes do not mention the first reading, which was then only in an open pull request, nor the prayer in Arabe 210. It published the result as `bnfarabe44`; on 28 Dec 2026 the two were joined here. Its files are in `second_reading/`.

- `second_reading/compare.py`: the two transcriptions have the same 14 words and 72 signs, shape for shape, the two stacked pairs included, and every one of the 22 shapes has the same letter in both keys.
- It found the same slip (غ and ق in each other's place) and corrected it from the sense alone, without the clear prayer in Arabe 210.
- It also saw that ج, ح and خ are three forms of one shape, as they are in Arabic script.
- It counted all 72 signs as read; here the word with the slip stays counted as the one the key does not give.
- Both sessions started from the usual words of a copyist's prayer and are the same AI model, so this is a repetition, not the check by a person that is still missing.

## The date

The colophon says Wednesday, 3 al-nasi 1352. That day (26 August 1636, Julian) was a Friday. In 1351 the same day (26 August 1635, Julian) was a Wednesday. The BnF gives 1635 without saying why. Either the weekday is wrong, or the writer already used the number of the year that began a few days later.
Not settled: 1635 or 1636. The colophon of Arabe 210 has the right weekday for its date, which was used to test the calculation.

## Tests

- The key gives 13 of 14 words and 70 of 72 signs exactly as read (`counts.txt`). The other word has two signs in each other's place.
- A separate AI agent copied the signs without knowing the reading (`blind_copy.md`): 72 signs in the same order, but for two pairs of signs written one above the other, where either order is possible on the page. The first copy took the signs for ج and خ as one; they were parted after the second.
- docs/_validate.py: too short (69 letters). The evidence is the prayer in Arabe 210, not a score.

## Already published?

No mention of a cipher in Arabe 44 was found: not in the BnF notice, not in Ascari's note, not in five web searches (26 Dec 2026). The BnF names Irmiyā as the copyist of Arabe 210 but calls Arabe 44 anonymous. Not seen: Troupeau's printed catalogue (1972).
Not on DECODE. BnF Arabe 51 (1413) has another scribe of that name, Irmiyā ibn Ṣadaqa.

## Transcription doubts

- corner and tick, end of يارب (line 1) - read: tick first; checked: image, decode, transcription; written one above the other, the blind copy has them the other way round and allows both
- corner and stem, end of والذنوب (line 3) - read: stem first; checked: image, decode, transcription; written one above the other, as above
- gate and dotted in الغارق (line 2) - read: swapped by the writer; checked: image, decode, transcription; the gate is ق in الحقير, and Arabe 210 has الغارق in clear
- H without a foot, ج (line 4) - read: j; checked: image, decode, transcription; taken as one shape with خ at first, kept apart by the blind copy (70% sure)
- cup in الحقير and الذليل (line 4) - read: y; checked: image, decode, transcription; the foot is short, 75% in the blind copy
- short stroke after عبدك (line 1) - read: a word mark; checked: image, decode; it stands where the two dots stand after other words

## Reviews

- 26 Dec 2026, Claude (the model that made the reading): not independent.
- 26 Dec 2026, a separate AI agent (claims review of the page): applied the key again from the image, line by line, with the same result; grade A; no word read differently. Its corrections (the second Irmiyā, the scope of the check in Arabe 210, the owner's note) are taken in.
- 27-28 Dec 2026, a second session of the same AI model: deciphered the page again, with the same signs, key and words (see "Deciphered twice").
- No person who reads Arabic has checked the reading.

## Remaining gaps

- one word, الغارق (line 2) - blocker: no-key-material; a slip of the writer, two signs in each other's place, marked in the reading; the clear prayer in Arabe 210 has the word

## Escalation

- [x] siblings: Arabe 210, of 1634, has nearly the same prayer in clear on f. 10; the sweep's screening program flagged no cipher in its 169 images
- [x] clear-pages: the end leaves of Arabe 44 (views 4, 5, 186, 187) looked at; no key
- [n/a] known-keys: the key was rebuilt from the text; it was not compared with other alphabets
- [x] print: BnF notice, Ascari's note, web searches; Troupeau 1972 not seen
- [x] key-rebuild: every sign has a value
- [x] retry: signs copied a second time, blind

## Files

`words.tsv` (one row per word), `signs.tsv` (shapes and letters), `build.py` (writes `transcription.txt`, `decryption.txt`, `key.tsv`, `validation.tsv`, `counts.txt`), `reading.md`, `translation.md`, `parallel_210.md`, `blind_copy.md`, `replay.py`, `second_reading/` (signs, key, reading and notes of the second session; `compare.py`).
