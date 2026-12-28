# Cairo, Coptic Orthodox Patriarchate, Bible 218, f. 247b: three lines of Ge'ez in numbers, 1831

Status: read in part (28 Dec 2026). All 28 numbers that can be seen are read; about seven signs at the start are inked out. Key recovered from the cipher alone. Not checked by a person who reads Ge'ez.

Black-and-white microfilm of Brigham Young University (project number EGPT 0001 A-17-13), Internet Archive COP17-13, image n256, left page: <https://archive.org/details/COP17-13/page/n256>. The film is linked, not reproduced (CC BY-NC-ND).
The book: Luke and John in Amharic and Arabic in two columns, paper, 247 leaves, 22 x 17 cm, 19 lines (W. F. Macomber, *Final Inventory of the Microfilmed Manuscripts of the Coptic Orthodox Patriarchate, al-Azbakiyah, Cairo*, volume II, roll A-17, item 13).
Macomber gives the date and does not mention the three lines. The title on f. 1a is in Ge'ez.

## What is on the page

After the end of John, between ruled lines:

1. **three lines of signs**, the first half of line 1 inked out;
2. in Arabic: "Completed with the help of God Most High on the blessed Friday, the 20th of the month of Bashans [1547, in cursive Coptic numerals], Coptic; peace from the Lord" (our reading from the film; the last words are probable);
3. two seal impressions, not read.

20 Bashans 1547 of the Martyrs is 27 May 1831, a Friday (computed; Macomber has the same).

## The cipher

The signs are Ethiopic numerals without the bars that they usually have above and below. Each number is the place of a letter in the usual order of the Ethiopic letters (ሀ ለ ሐ መ ...), counted 1 to 10, 20 to 100, 200 to 800, as Greek and Coptic letters count.
Vowels are not shown; words are not divided. Table: `key.tsv`. Program: `decode.py`.

    80 4 500 3 700                              z m ṣ ḥ f                 ዝመጽሐፍ            this book
    80 40 4 | 400 300 6 7 | 2 8 300 300         z ʾ m | p̣ ṭ r s | l q ṭ ṭ   ዘእም ጴጥሮስ ሊቀ ጳጳ-   which is from Peter, chief of the bi-
    7 10 | 80 100 9 400 | 60 40 10 90 400 90    s t | z d b p̣ | w ʾ t y p̣ y  -ሳት ዘግብጽ ወኢትዮጵያ   shops, of Egypt and Ethiopia

**First copy.** The copy made before any reading had 20 signs exact and 4 one step low; four signs were changed with the sense in hand (Peter's s from 7 to 6, the w of "and Ethiopia" from 8 to 60, the two y of "Ethiopia" from 6 to 90). The claims reviewer, who copied the film before seeing the transcription, had 24 of 28 as now given; its differences were in the blurred signs listed under Remaining gaps.
Tried before the alphabet order and failed: direct values, reversed nines, atbash, shifts and decade swaps into Arabic and Coptic letters.

**First word.** z-m-ṣ-ḥ-f can be ዝመጽሐፍ, "this book", or ዘመጽሐፍ, "of the book". The colophon of Bible 220 opens with ዝመጽሐፍ ተጽሕፈ, "this book was written", and with "this" the visible words are a whole sentence, so "this" is preferred (proposed by the claims review of 28 Dec 2026).
With the words before it lost, "of the book" stays possible.

24 of 28 numbers are exact. Four are one step too low: 300 for 400 twice (the two p̣ of ጳጳሳት), 100 for 200 (g of ግብጽ), 400 for 500 (ṣ of ግብጽ).
The same letters are right elsewhere: p̣ is 400 in Peter and in Ethiopia, ṣ is 500 in "book". So they are taken as slips of counting in the hundreds; 100 may also be 200 without its 2.

"Chief of the bishops" (liqa ṗaṗāsāt) is the Ge'ez title of the patriarch. Peter VII (al-Gawli) was patriarch of Alexandria from 1809 to 1852.

## Support from outside

**Bible 220** of the same library (Internet Archive COP17-14, image n156, right page = f. 153a): a Psalter in Ge'ez and Arabic, finished in the year 7323 of the world (1830/31). Its colophon is in clear letters in both languages.
The Ge'ez has ጴጥርስ ሊቀ ጳጳሳት (so spelt, as we read it on the film), the Arabic "the patriarch Anba Buṭrus". It says that the book was finished in fifteen days by the power of God and the prayers of "our father Peter, chief of the bishops". That is the name and title of the cipher, in the same order, in the same Coptic year (7323 of the world = 1547 of the Martyrs; Luke's year, as the colophon says).
Macomber: "Copied by Wehiba Sellase for Patriarch Petros (Peter VII, 1809-1852)". The last page (f. 208a, image n211, right) prays for "our father Peter" and for the scribe ውሂበ ሥላሴ, in clear letters.
The numbers there (7, with the thousand as a word, 300, 20, 3; 10 and 5) have the same shapes as the signs of the cipher, but with bars. Whether the same scribe wrote Bible 218 was not studied. The name Wehiba Sellase would take six signs in this cipher, so it could have stood in the inked-out place; that is a guess.

## Transcription doubts

- line 2, signs 6 and 7 - read: 6, 7; checked: image, decode (the name Peter asks for r and s); blocked: the two signs are blurred on the film and similar in shape
- line 2, sign 8 - read: 2; checked: image, decode (the title asks for l); blocked: a filled blob on the film, 5 is possible by shape
- line 3, signs 10 and 12 - read: 90, 90; checked: image, decode (Ethiopia asks for y twice; the two signs are alike); blocked: blurred on the film
- line 2, signs 10-11 and line 3, signs 4 and 6 - read: 300 300, 100, 400, against the letters that the words ask for; checked: image (the signs are clear), decode (the letters they give do not fit the words); taken as the scribe's slips

## Prior art

- Macomber's inventory: no mention of the lines. "Simaika: -, Graf: -" in his entry: the two older catalogues do not have the book.
- The ten volumes of the EMML catalogue (1975-1993; Internet Archive EMMLCatalog01-10) and four smaller catalogues of Ethiopic manuscripts, searched as text for cipher, cryptogram, secret writing and like words: only tables of number values of letters for horoscopes (e.g. EMML 1084). OCR errors possible.
- Web searches of 28 Dec 2026 for Ethiopic number ciphers (English and French): no study found; one website describes other monastic ciphers without sources. The *Encyclopaedia Aethiopica* and the catalogues of the great European collections were not searched. The method itself may well be known to specialists.

## Remaining gaps

- line 1, about seven signs before "this book": inked out; blocker: illegible. The facing page has a faint mirror offset of about seven small marks, spaced like signs; none can be read. A photograph in other light, or the page itself, might show them.

## Escalation

- [x] siblings: the other Ethiopic books in Macomber's inventory of this library were listed; Bible 220 (beginning, ff. 151-158, 169-174 and end) has no cipher. Bible 26, Theology 29 and Theology 84 have short notes in Ge'ez, which were not looked at for this target.
- [x] clear-pages: the Arabic colophon on the page gives the date.
- [x] known-keys: not needed; the table is the order of the letters.
- [x] print: Macomber read; see Prior art.
- [x] key-rebuild: done; four slips explained.
- [x] retry: signs compared again at the full size of the film (3016 x 2220).
