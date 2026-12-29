# Paris, BnF Arabe 63: the copyist Ahmad ibn Ali signs the Epistles seventeen times in secret signs, 1340

Status: read (28 Dec 2026). Seventeen signatures in cipher, 431 signs, 103 words, in Arabic; a substitution with invented signs, several for some letters. 418 of 431 signs read (97.0 %); the other 13 are rubbed out or lost. No earlier decipherment found. The BnF notice calls the copy anonymous.

Bibliothèque nationale de France, Département des Manuscrits, Arabe 63: the letters of St Paul, the Catholic epistles and the Acts of the Apostles in Arabic; 188 leaves, paper, Egypt. Finished on 29 Abib 1056 of the Martyrs (23 July 1340), from a book dated 1016 (1299/1300), for Yuhanna ibn Ishaq (f. 184v-185).
Scan: <https://gallica.bnf.fr/ark:/12148/btv1b11000396f> (black and white, from a copy on film). View = folio + 6 for a recto (left page), folio + 7 for a verso (right page). BnF notice: <http://archivesetmanuscrits.bnf.fr/ark:/12148/cc89332t>.

## Text

At the end of nearly every epistle the copyist asks in plain Arabic for forgiveness for "your poor servant, the copyist of these epistles", and then puts his name in secret signs. One of the longest, f. 133v, after the Second Epistle of John:

    clear:  يا رب ارحم عبدك المسكين الخاطي الناسخ لهذه الرسايل
    cipher: العبد الفقي[ر] الى رحمه رب[ه] احمد ابن علي الشطوري عفا الله عنه
    clear:  وللقاري والمستمع ولمن دعا له بالتوبه والمغفره امين

"(Lord, have mercy on your poor, sinful servant, the copyist of these epistles,) the servant in need of the mercy of his Lord, Ahmad ibn Ali al-Shatturi, may God pardon him, (and on the reader and the listener and whoever prays that he may have repentance and forgiveness. Amen.)"

All seventeen: `decryption.txt` (f. 29r, 48v, 60v, 67r, 73r, 78r, 82r, 85v, 87v, 93r, 96v, 119v, 128r, 132v, 133v, 134v, 136r). The name varies a little: Ali is also written علا; f. 87v begins with وهو ("and he is") and adds "ibn Nasr"; f. 85v adds, probably, "ibn Abu al-Futuh" (a kunya, so perhaps the same grandfather). On f. 133v the scribe left out two letters (the last of الفقير and of ربه).

## The cipher

One sign for a letter, right to left, no fixed gap between words (`key.tsv`, `signs.txt`; `decode.py` compares every sign with the reading). 28 signs for 20 letters (د and ذ counted as two):

- several signs for one letter: ا (2), ع (3), ل (2), م (2), ن (2), ط (2), و (2), ه (2), ت (2, one of them only on f. 85v)
- one sign for two letters: X is د and ذ; the 8 is ن in "ibn" and ه at the end of a word
- dots as in Arabic: the sign for ح with a dot is ف, the one for ب with two dots is ت

Some shapes are used mostly in the first three signatures (V for ع, also f. 93r; a 9 for ط; a 6 for و, also ff. 85v and 87v). From f. 78r on the 9 is ل. On f. 48v some signs were added later above the line in the newer shapes.

## Checks

- **A clear text with the surname.** On f. 114v, after the letter to the Hebrews, a note in Coptic letters and in clear speaks of the wretched sinner "who wrote", and then has ⲁϣϣⲁⲑⲑⲟⲩⲣⲓ: al-Shatturi in Coptic letters. The set phrases and the name Ahmad ibn Ali were read from the signatures alone. In the surname, ل, ط, ر and ي were known from other words; و and ش were settled with the help of this note (و also by وهو on f. 87v and "Abu" on f. 85v; ش stands only in the surname).
- The signs are fixed by several different phrases: الفقير (5 times, once without its last letter), المذنب, الخاطي, المعترف بذنبه, الى رحمه ربه, الى الله تعلى, عفا الله عنه.
- The words come where the plain text calls for a name.
- `decode.py`: every sign read has a value in the key; no exception.
- A second, separate reading by a helper agent that had not seen this one gave the same name, phrases and surname (28 Dec 2026). It also found وهو on f. 87v, ابو الفتوح on f. 85v and the two letters missing on f. 133v; these were then compared with the scan at full size and accepted.
- A first try read the name as As'ad; المعترف and رحمه showed that the sign is م and the name Ahmad.

## Who he was

The nisba al-Shatturi (or al-Shaturi: ط is once doubled, in the Coptic note) may point to Shatura (شطورة) near Tahta in Upper Egypt; this is a guess from the name. Ahmad ibn Ali is a usual name among Muslims (general knowledge). The book does not say why a man of this name copied the epistles, or why he hid it. His prayers include "all children of baptism" (f. 60v). No other source for him was looked for beyond a web search.

On f. 134v another person wrote in Coptic letters, in clear: "the least, Gabriel, son of the priest Simeon".

## Verification, 29 December 2026
Brice Dudout, with a Claude agent, copied six of the seventeen signatures blind from the images (ff. 29r, 119v, 128r, 132v, 133v, 136r) and then applied `key.tsv` ([issue #4988](https://github.com/dbourdeau/cyphersolver/issues/4988)): 174 of the 178 signs read here agree, and 37 of 42 words. Two differences are errors of the blind copy. On f. 133v no clear dot is seen on the ف of عفا, which rests on the phrase; on f. 136r sign 6 shows no bar, but the letter is the same (ا). They also note one dot, not two, on the ت of f. 132v (sign 5), and a dot above the ل on ff. 119v, 128r, 132v and 133v. No key value and no count changes; the older sign forms of ff. 48-60 were not checked.

## Transcription doubts

- f. 29r, signs 1-2; f. 60v, signs 1-7; f. 136r, signs 8-11 - read: no letters (rubbed or lost); checked: image at full size, decode (no value given), independent transcription; rubbed out or lost in the gutter; the other signatures show what stood there
- f. 85v, six signs after "ibn Abu" - read: الفتوح, probable; checked: image at full size, rotated, decode, independent transcription. ا ل ف stand above the line, ف without a visible dot; ت has the shape of the second م with two dots, and is known only from them (elsewhere ت is another sign); و and ح are clear
- f. 87v, start - read: وهو; checked: image at full size, decode, independent transcription. An earlier transcription had two signs before it (specks) and took it for خ, ل and a ring
- f. 87v, ring in "Nasr" - read: ص; checked: image, decode; the only one in the book, from the word
- ff. 67r, 82r, second sign of Ahmad - read: ح; checked: image, decode; an open hook, not a caret; from the word
- f. 73r, sign 14 - read: ل has only two teeth here and looks like م; checked: image, decode

## Remaining gaps

- f. 29r, two signs, f. 60v, seven, and f. 136r, four - blocker: illegible (rubbed out or lost in the gutter; the other signatures show what stood there)
- f. 185r, final colophon: a group after "and the servant" is cut by worm holes - blocker: illegible

## Escalation

- [x] siblings: all pages of the scan looked at in small images, the ends of the epistles then enlarged
- [x] clear-pages: f. 114v gives the surname
- [x] known-keys: not the usual cipher of the Coptic scribes, not an alphabet recognised in Ibn Wahshiyya's book (Hammer 1806)
- [x] print: see prior art
- [x] key-rebuild: done from the phrases
- [x] retry: faint places read again at full size

Not cipher of this copyist and not read: a line of Coptic letters and monograms below a later note on f. 185v.

## Prior art

- BnF notice (after G. Troupeau, *Catalogue des manuscrits arabes*, I, 1972): "Copie anonyme".
- Web searches, 28 Dec 2026, for the shelfmark with the name, *cryptic* and *colophon*: nothing.
- Not seen: V. Zaki, *The Pauline Epistles in Arabic* (Brill 2021), which may describe this book; the printed catalogues of de Slane and Troupeau.
