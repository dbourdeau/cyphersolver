# Vatican Library, Vat. ar. 168: a farewell verse in secret signs under the note of Akhijan of Mardin, 1632/33

Status: read (28 Dec 2026). Nine lines, 94 signs of 19 kinds, all read. One invented sign for each Arabic letter. Not checked by a person who reads Arabic.

Biblioteca Apostolica Vaticana, Vat. ar. 168: the first part of the world chronicle of al-Makin (from the Creation to the time of Heraclius); 426 pages by the count of A. Mai, *Scriptorum veterum nova collectio* IV (1831),
codices arabici no. CLXVIII, pp. 308-309; formerly no. 7 of the eastern books from Aleppo. The signs are at the foot of a page near the end of the book, right page of digital view 215 (<https://digi.vatlib.it/view/MSS_Vat.ar.168/0215>), Mai's p. 423 of 426 (p. 424 has the gates of Constantinople).
The library's scan is black and white, 1648 x 1267 px for the opening. Images are copyright of the library: linked, not kept here. docs/vatar168_key.png is our own drawing of the signs.

## Text

    1  سيبقا الخط مني في الكتابي
    2  وتبلا اليد مني في الترابي
    3  يا ليت من يقرا كتابي
    4  ويدعوا لي الخلاص من ال
    5  عدابي
    6  كمل
    7  بعون
    8  الله
    9  تم
    (below, in plain letters) تم

"The writing of my hand will remain in the book, and my hand will perish in the dust. Would that whoever reads my book might pray for my release from the torment. Completed with the help of God. Finished."

Spelling as in the note above: final ا for ى, ي for the rhyme vowel -i, د for ذ in عدابي, يدعوا with an extra ا.

## The note above the signs

In plain Arabic: "Looked into this blessed book, which is the book of the beginning of Creation and the book of History, the lowly, the poor Akhijan son of Abd al-Ghal, of Mardin, the Syrian (al-suryani), in the year 1944 of the Greeks",
which is October 1632 to September 1633. Mai gives the note ("Achigian fil. Abdalgial mardinensis syrus") with the year 1621, which does not agree with the usual count, and takes it as a note of ownership. He says nothing about the signs.

On the facing page another reader wrote, in plain Arabic, that "a boy of fourteen years" had looked into the book, Hanna son of the priest Ni'mat Allah (our reading).

**Who was Akhijan?** Andrew (Andreas) Akhijan, the first patriarch of the Syrian Catholic Church (1662-1677), came from Mardin; the patriarchate's website names his father Abd al-Ghal, says that he was born in 1622, moved to Aleppo when young, liked books from
childhood and practised alchemy. The book came from Aleppo. So he is probably the writer of the note. Then he was about ten years old, if 1622 is right. No source seen makes the link. The signs stand directly under
his note and we take them to be his; that is likely, not proved.

## The cipher

`key.tsv`, `signs.txt`, `decode.py`. One sign for a letter, from right to left, no word breaks. ق is ف with a dot added. ك and د have the same shape, long and short. No name, date or place is in the cipher.

How it was found: line 8 has the pattern A B B C near the end of the text, "Allah"; then "bi-awn Allah", "kamal", "tamm" and the article *al-*. The remaining signs follow from the verse, which is common among copyists.

## Checks

- Every sign keeps one value wherever it comes; 94 of 94 give a letter of the text (`decode.py`). س, ط, ص and ه come once each; they are fixed by the words سيبقى, الخط, الخلاص and الله.
- A second model instance was given only two crops of the signs, not the solution. It transcribed 94 signs of 19 kinds, found the same key and the same text.
- The verse is known. A. C. McCollum, Hugoye 18.1 (2015), pp. 86-89, prints copyists' verses from Syriac manuscripts; his no. 42 (St Mark's Monastery, Jerusalem, 143, dated 1891) has nearly the same four lines, in Syriac letters. This was found after the reading.

## Transcription doubts

- line 4, fifth sign - read: و; checked: image, decode, independent transcription (partly under the library stamp)
- lines 2, 4, 5, short hook - read: د, not the long hook ك; checked: image, decode, independent transcription (in line 4 it touches the next sign)
- lines 1 and 2, q without a dot - read: ف; checked: image, decode, independent transcription (a first reading took it for ذ)

## Remaining gaps

- none

## Escalation

- [x] siblings: the other pages of view 215 looked at; no other signs of this kind seen in the pages of the scan that were opened (not every page was)
- [x] clear-pages: the note above the signs and the facing page
- [n/a] known-keys: not needed
- [x] print: Mai 1831; web search for the shelfmark, the name and the verse. Not seen: Graf, Diez 2013, Levi Della Vida, the article of P. Dib on Akhijan
- [n/a] key-rebuild: complete
- [n/a] retry: nothing unread
