# Paris, BnF, Éthiopien d'Abbadie 59, first page of the text: a note written backwards

Status: read (28 Dec 2026). 33 of 33 signs: the opening words of the book itself, written from right to left. Not checked by a person who reads Ge'ez.

Photograph: Gallica btv1b100884152, view 5, right-hand page, foot (black and white), fetched through openapi.bnf.fr: <https://gallica.bnf.fr/ark:/12148/btv1b100884152/f5.item>.
The book: life and works of Macarius (*abbā* Maqārs), parchment, 33 x 24 cm, 148 leaves, 15th century (Chaîne 1912, no. 59, p. 41). The note is by a later hand and undated.

## The note

Three lines at the foot of the page where the book begins. Signs in the order in which they stand, left to right ([] = smudged):

    ፈ ን መ ወ ድ ል ወ ወ ብ አ መ ሰ በ
    [ሐ] ና ዘ ተ [ን] ዘ ክ ለ ም [አ] ዱ ሐ [አ] ሰ ዱ ቅ ሰ
                                      ቱ ወ ይ

Ge'ez runs from left to right. Read each line from the right, lines from top to bottom:

    በሰመ አብ ወወልድ ወመንፈ|ሰ ቅዱሰ አሐዱ አምለክ ዘንተ ዘና ሐ|ይወቱ

The left column of the same page opens (`opening.txt`):

    በስመ፡ አብ፡ ወወልድ፡ ወመንፈስ፡ ቅዱስ፡ አሐዱ፡ አምላክ፡ ዝንቱ፡ ዜና፡ ሕይወቱ፡ (then "of the blessed" and a name we take for Macarius, spelling not certain)

"In the name of the Father and of the Son and of the Holy Spirit, one God. This is the story of the life (of the blessed Macarius ...)".

The note leaves out many vowel marks and puts no dividers between the words. Three or four dots stand at the right of line 2, before its first sign. Faint marks above line 1 are not read. Only the order of the letters is changed; each letter keeps its shape and is not mirrored.

## Checks

- A separate model reader copied the three lines from the picture alone: 33 signs, the same consonants in the same order.
- `decode.py`: 33 signs in the note and 33 in the opening; the consonants agree at all 33 places (29 of 29 for the signs that are clear), the vowel mark too at 25. Three vowel marks (ል, ቅ, ቱ) were added after the blind copy of the claims review.
- First reading, before the comparison: "In the name of the Father ... one God. This ..." was seen from the note alone. The end (story of his life) was then misread as a name, Dawit, and came right only when the note was set beside the opening. The last six signs are therefore read with its help.
- A second model reader (looking through first leaves of about 200 Ethiopic books) read the first line and part of the second in the same way without the opening.
- Prior art: Chaîne's entry for no. 59 does not mention the note. D'Abbadie's own catalogue (1859) was searched as machine-read text; its entry for this book was not found there, so what it says is not known to us. One web search for backwards writing in Ethiopic manuscripts: nothing.
- A parallel, not seen: W. F. Macomber's inventory of Jerusalem mentions a note in Amharic "written backwards" in JE 127E, f. 2a.

## Transcription doubts

- line 2, the አ of አሐዱ - read: አ; checked: image, decode, transcription; a dark smudge
- line 2, አ of አምላክ - read: አ; checked: image, decode, transcription; only one thin stroke is left
- line 2, ን of ዝንቱ - read: ን; checked: image, decode, transcription; under a blot
- line 2, last sign at the left edge, ሕ - read: ሐ; checked: image, decode, transcription; faded, at the damaged edge

## Escalation

- [x] siblings: views 3-6 of the book looked at; no other note of this kind.
- [x] clear-pages: the opening of the book on the same page has the same words.
- [x] known-keys: none needed.
- [x] print: Chaîne 1912, no. 59.
- [x] key-rebuild: not needed.
- [x] retry: enlarged at full resolution twice.
