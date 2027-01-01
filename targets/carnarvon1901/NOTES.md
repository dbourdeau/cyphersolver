# carnarvon1901: Intelligence, Carnarvon Column, to the intelligence offices of the Cape Colony, 4 January 1901 or 1902

Status: **read in part**
Key state: recovered

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

A telegram on a form or slip in a private collection (Graham Bradbury), shown on the [Anglo-Boer War forum, topic 28181](https://www.angloboerwar.com/forum/2-introductions/28181-playfair-intelligence-cipher) ([photograph](https://www.angloboerwar.com/media/kunena/attachments/2609/image1.jpg)). It is also in George Lasry's WWI Cipher Repository as [m/1288](https://www.ww1ciphers.com/m/1288), though it belongs to the South African War of 1899-1902. Not in our catalogue. The photograph is linked, not copied.

14 of 17 cipher words (82.4%). Words in clear are not counted. A word counts only when the key gives it exactly.

The sister telegram, with another key word, is [edenburg1900](../edenburg1900/NOTES.md). Page: docs/boercolumns1901.html.

## The key

A key word, then the rest of the alphabet: GUNSMITHABCDEFKLOPQRVWXYZ. 25 letters, I and J are one. Each letter is replaced by the letter at the same distance from the other end of the line, so the table works in both directions. The message opens with the first letter of the key word three times (GGG). The last group of each passage is filled up with spare letters.

The clear words of the telegram gave the first values; the key word was seen after that. So the method is: key recovered based on adjacent plaintext.

## Why the key is right

- The words that need no correction give 19 values, without a contradiction. All 19 are pairs of the line GUNSMITH + rest of the alphabet folded on itself, and six pairs stand in the text in both directions.
- The clear text and the cipher words fit: "plenty" of something "to be had", "probably to Calvinia district", "where plenty horses to be found".
- From Carnarvon the Zak River and Calvinia lie to the west and north-west, as the telegram says.

## Checked in the review (30 December 2026)

The key was applied by our own script (check.py) and the words were counted. An AI agent compared the photograph with the text: the groups agree. The contributor's script was read, not run. The site of the WWI Cipher Repository was not opened, because it is not to be fetched by script, so its transcript, and whether a solution is there, was not checked by us; the contributor saw "Not deciphered". The forum pages were not read by us beyond the two photographs: the site asks Claude's crawlers to stay out. No person has checked the reading.

## Transcription doubts

- `VEIGG` - read: VEIGG, clear on the photograph; checked: image, decode; the key wants M for the V (RIVER)
- `USPED` - read: USPED; checked: image, decode; the key wants O for the D (WHEAT)
- `QOXFK FOCQA` - read: as here; checked: image, decode; KFOC gives CDAK
- `QAKOB` - read: Q; checked: image, decode; the edge is smudged; the page of the WWI Cipher Repository has R here, by the contributor

## Remaining gaps

- Ri[v]er: the key gives RIMER; whe[a]t: the key gives WHEFT - blocker: illegible; a slip of the clerk in each word; the only copy known is this form
- c[h]a[f], the word after wheat: the key gives CDAK - blocker: illegible; chaf (chaff) is a guess: KPOD would give it, so two letters on the form would have to be wrong

## Escalation

- [x] siblings: the two telegrams of the collection; no other message with these key words is known here
- [x] clear-pages: the clear words round the groups were used
- [x] known-keys: each telegram has its own key word
- [x] print: a short web search on 30 December 2026 found no solution; manuals of the British army of the time were not searched
- [x] key-rebuild: the key is a rule with a key word
- [x] retry: the open words were tried again with the finished key

## Credit

Andrew Sabo (Sydney), checked by an AI model (Fable), as he asks (issue #5535, 30 December 2026; CC BY 4.0, code MIT): transcription, key, reading. Graham Bradbury: the photographs on the forum. George Lasry's WWI Cipher Repository: the listing. Counts and files: the review (AI agent).
