# W. H. Hooper to William Jennings, 22 February 1882 (catalogue 13060)

Status: read. 16 of 16 cipher words come straight from the key. The scan was not compared in the review: the terms of use of the library’s site do not allow automatic access.

## Document

Church History Library, Salt Lake City, CR 1 180, box 23, folder 11. [Scan](https://catalog.churchofjesuschrist.org/assets/2b0f489a-c9f1-4ccc-9e73-7abda7290ff4/0/0?lang=eng). 22 February 1882, Washington to Salt Lake City. Cipher letters stand between clear words. 

## Key

Vigenère with the key word **SEVENTEEN**. The key does not start again after clear words. Plain letter = cipher letter minus key letter (A = 0). The project found the key word on 21 December 2026 and drafted the opening (`research/hunt_2026-12-21/north_america/held.json`). Vincent Johansson made the full transcription and text (issue #4775). The other telegrams of the same file use other number words: `hooper1882` SEVENTEEN, `cannon1883` FIFTEEN, `cannon1885` THIRTEEN.

## Reading

The two letters “vs” after Shearman are cipher (CO), not “versus”; with them the end reads “come down see mutual friend”. 

`python decode.py` writes `decryption.txt` and counts the words.

## Remaining gaps

- None in the cipher.

## Escalation

- [x] siblings - the two other telegrams of 1882-1885 have their own key words
- [x] clear-pages - no decipherment on the sheets (contributor)
- [x] known-keys - the key word covers every letter
- [x] print - no printed text of the telegram is known. Cannon's journal for 22 February 1882 (https://www.churchhistorianspress.org/george-q-cannon/1880s/1882/02-1882) says that Hooper sent Jennings a dispatch in cipher suggesting names; reported by William L. L. Williams V (issue #4765, 28 December 2026), not opened by us
- [x] key-rebuild - complete
- [x] retry - each doubtful letter looked at again by the contributor at 4 to 5 times size

## Credit

Vincent Johansson, with Google Gemini (issue #4775, MIT licence): transcription and text. This project (21 December 2026): the telegram and the key word. No person has checked the reading. The scan is not licensed with this folder.
