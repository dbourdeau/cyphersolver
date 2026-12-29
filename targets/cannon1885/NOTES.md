# George Q. Cannon to John Taylor, 8 January 1885 (catalogue 13062)

Status: read. 7 of 9 cipher words come straight from the key. Read by the floor for short texts (2 holes). The scan was not compared in the review: the terms of use of the library’s site do not allow automatic access.

## Document

Church History Library, Salt Lake City, CR 1 180, box 23, folder 33. [Scan](https://catalog.churchofjesuschrist.org/assets/38d5d14f-38ba-488b-943b-db944535c481/0/0?lang=eng). 8 January 1885, Salt Lake City to Holbrook, Arizona. Cipher letters stand between clear words. 

## Key

Vigenère with the key word **THIRTEEN**. The key does not start again after clear words. Plain letter = cipher letter minus key letter (A = 0). The project found the key word on 21 December 2026 and drafted the opening (`research/hunt_2026-12-21/north_america/held.json`). Vincent Johansson made the full transcription and text (issue #4777). The other telegrams of the same file use other number words: `hooper1882` SEVENTEEN, `cannon1883` FIFTEEN, `cannon1885` THIRTEEN.

## Reading

Cannon’s journal of the same day, as quoted by the contributor, has the 15,000 dollars sent to Brigham Young and the 5,000 being raised. The clear word “gena” is also a slip and is left as it stands.

`python decode.py` writes `decryption.txt` and counts the words.

## Remaining gaps

- raisin[g], Macdon[a]ld - blocker: open-codes; one wrong letter each on the received sheet (E for T, L for T); the words are not in doubt

## Escalation

- [x] siblings - the two other telegrams of 1882-1885 have their own key words
- [x] clear-pages - no decipherment on the sheets (contributor)
- [x] known-keys - the key word covers every letter
- [x] print - Cannon’s journal online read by the contributor; web searches of 27 December 2026 found no text
- [x] key-rebuild - complete
- [x] retry - each doubtful letter looked at again by the contributor at 4 to 5 times size

## Credit

Vincent Johansson, with Google Gemini (issue #4777, MIT licence): transcription and text. This project (21 December 2026): the telegram and the key word. No person has checked the reading. The scan is not licensed with this folder.
