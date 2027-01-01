# Paris, BnF Arabe 44, f. 182r: the copyist Irmiya signs a book of Psalms in secret signs, 1635

*Notes of the session that deciphered the same five lines a second time (sweep of Coptic and Christian Arabic books, 27-28 Dec 2026; first published as `targets/bnfarabe44`). Kept here as written; joined with `targets/arabe44` on 28 Dec 2026 by Daniel Bourdeau's decision. The target's own notes are in `../NOTES.md`; `compare.py` compares the two transcriptions and keys.*

Status: read (28 Dec 2026). Five lines, 72 signs, fourteen groups, in Arabic; a simple substitution with invented signs. No earlier decipherment found. The BnF notice calls the copy anonymous and takes f. 182 for magical prayers and an owner's mark.

Bibliothèque nationale de France, Département des Manuscrits, Arabe 44: the Psalms in Arabic, each with a note on its magical use; 182 leaves, paper, Egypt.
Scan: <https://gallica.bnf.fr/ark:/12148/btv1b11000425g>, view 186 (black and white, from a copy on film). Left page = f. 182r; right page = f. 181v. BnF notice: <http://archivesetmanuscrits.bnf.fr/ark:/12148/cc89313n>.

## Text

    l. 1  اذكر : يا رب : عبدك
    l. 2  المسكين : الغارق : في
    l. 3  بحر : الخطايا : والذنوب
    l. 4  الحقير : الذليل : العاجز
    l. 5  ارميا كاتبه   (in clear:) والمجد لله دايما

"Remember, Lord, your poor servant, who is drowning in the sea of faults and sins, the lowly, the wretched, the helpless Irmiya (Jeremiah), its writer." In clear: "And glory to God always."

Below, in plain Arabic: a charm against fever on three slips of paper, and two owners' notes in the margin.

## The cipher

One sign for each letter, written from right to left; two dots stand between the words (`key.tsv`, `signs.txt`; `decode.py` applies the key); between the last two words (ارميا, كاتبه) no dots are seen, and line 1 ends with a short stroke. 22 signs. د and ذ share a sign, and ح, خ, ج are three forms of one sign, as in the Arabic script itself. The signs for ر and ز look like the plain letters.

Two slips of the writer:

- l. 2, word 1: ك was left out and added above the line.
- l. 2, word 2: the signs for غ and ق have changed places (القارغ for الغارق). In l. 4 the pi-shaped sign is ق (الحقير), and the other one looks like an Arabic غ. The word as written makes no sense here; "drowning in the sea of sins" is common in such notes as far as we know (general knowledge, no parallel cited).

## Checks

- Every sign that comes back keeps its value, except for the one swapped pair. ا stands 16 times, ل 9, ي 7.
- The five lines give a well-known form of request without a changed letter.
- The clear words at the end of l. 5 look like the hand of the colophon on f. 181v (an impression from the scan) and finish the sentence. For this reason كاتبه, "its writer", is taken as the copyist of the book.
- The key was first worked out by a helper agent of this session and checked sign by sign against the enlarged scan by the session itself, which found the swapped pair. Another helper agent then read the lines without seeing this reading and got the same text, sign for sign (28 Dec 2026).

## The date

The colophon on f. 181v is in clear: finished on Wednesday, the third of the small month (Nasi), year 1352 of the Martyrs. By the usual count that is 26 August 1636, a Friday. The same day in 1635 was a Wednesday, and the BnF gives 1635. So the copyist probably already counted the new year, which began a few days later.

## Transcription doubts

- none in the reading. The letters below line 5 were not part of the cipher.

## Remaining gaps

- none

## Escalation

- [x] siblings: no other cipher seen in the pages of the scan that were opened (not every page was opened)
- [x] clear-pages: f. 181v has the date in clear, no name
- [x] known-keys: not the usual cipher of the Coptic scribes
- [x] print: see prior art
- [n/a] key-rebuild: every sign has a value
- [n/a] retry: nothing left

## Prior art

- BnF notice (after G. Troupeau, *Catalogue des manuscrits arabes*, I, 1972): "Copie anonyme"; f. 182: magical prayers and owner's mark. Nothing on the cipher.
- Web search, 28 Dec 2026, for the shelfmark with the name and with *cipher*, *cryptographie*: nothing.
- Not seen: the printed catalogues of de Slane (1883-1895) and Troupeau themselves; studies of the Arabic Psalms.
- The key on f. 384v of BnF Arabe 238 ("the secret script of the Church") is another system: letters whose values add up to 10, 100 or 1000 change places.
