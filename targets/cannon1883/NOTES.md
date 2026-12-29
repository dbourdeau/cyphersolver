# George Q. Cannon to John Taylor, 10 November 1883 (catalogue 13061)

Status: read. 15 of 16 cipher words come straight from the key. Read by the floor for short texts (1 hole). The scan was not compared in the review: the terms of use of the library’s site do not allow automatic access.

## Document

Church History Library, Salt Lake City, CR 1 180, box 23, folder 18. [Scan](https://catalog.churchofjesuschrist.org/assets/477ec55f-7caf-43f2-a059-7b3c9edd0112/0/0?lang=eng). 10 November 1883, New York to Salt Lake City. Cipher letters stand between clear words. 

## Key

Vigenère with the key word **FIFTEEN**. The key does not start again after clear words. Plain letter = cipher letter minus key letter (A = 0). The project found the key word on 21 December 2026 and drafted the opening (`research/hunt_2026-12-21/north_america/held.json`). Vincent Johansson made the full transcription and text (issue #4776). The other telegrams of the same file use other number words: `hooper1882` SEVENTEEN, `cannon1883` FIFTEEN, `cannon1885` THIRTEEN.

## Reading

The last word is ORVYLE on the sheet after FAV: two wrong letters in “favorable”. 

`python decode.py` writes `decryption.txt` and counts the words.

## Remaining gaps

- favor[ab]le - blocker: open-codes; two letters wrong on the received sheet (a for F, G for J); the word is not in doubt

## Escalation

- [x] siblings - the two other telegrams of 1882-1885 have their own key words
- [x] clear-pages - no decipherment on the sheets (contributor)
- [x] known-keys - the key word covers every letter
- [x] print - William L. L. Williams V reports (issue #4765, 28 December 2026) that Cannon's letter to John Taylor of 12 November 1883, printed in the Church Historian's Press edition of the journal (https://www.churchhistorianspress.org/george-q-cannon/1880s/1883/11-1883), quotes the telegram in clear, ending "Indications rather favorable", and agrees with the reading word for word. We did not open the page. It was reported after the reading
- [x] key-rebuild - complete
- [x] retry - each doubtful letter looked at again by the contributor at 4 to 5 times size

## Credit

Vincent Johansson, with Google Gemini (issue #4776, MIT licence): transcription and text. This project (21 December 2026): the telegram and the key word. No person has checked the reading. The scan is not licensed with this folder.
