# niccolini1492: Angelo Niccolini to Piero de’ Medici, Pavia and Vigevano, August 1492 to January 1493

Status: **read in part**
Key state: recovered

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 2380. No image is kept here.

- 3 August 1492 (doc. 42): [Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP), LXXIV, doc. 42, c. 90r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=81477); 94 signs; 26 of 30 cipher words (86.7%): read in part
- 20 August 1492 (doc. 49): [Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP), LXXIV, doc. 49, c. 104r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=81503); 19 signs; 2 of 3 cipher words (66.7%): read, short-text floor
- 21 December 1492 (doc. 81): [Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP), LXXIV, doc. 81, c. 177r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=81651); 37 signs; 8 of 8 cipher words (100.0%): read
- January 1493 (doc. 90): [Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP), LXXIV, doc. 90, c. 200r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=81697); 23 signs; 3 of 4 cipher words (75.0%): read, short-text floor

Together 39 of 45 cipher words (86.7%). Words in clear on the page are not counted. A word counts only when the key gives it exactly; a word with a wrong, missing or supplied letter, or a number without a sure value, is a hole. A text of fewer than 40 cipher words with at most two holes is read by the short-text floor. Method: key recovered from adjacent plaintext. Key built by the contributor from words that Niccolini’s own letter MAP LXXIV doc. 72 has written over the signs, and compared by the contributor with the key sheet MAP LXXII doc. 183.

## The key

Letters and small figures, each for one letter; most letters have two or three signs. Three signs stand for *et*, *che* and *per*, four signs mean nothing (one of them is three strokes with a bar), and numbers stand for persons. The alphabet is that of the Milan key sheet of 1494 (`milan1494`), but the person numbers differ: here 22 is Lord Ludovico (Sforza), in 1494 it is the lord of Pesaro.

## Why the key is right

The key was built from another letter and gives connected Italian in doc. 42. Malcolm McBratney’s blind copy of the four passages (November 2026, `milan1494/niccolini/blind/`) was made without this key: sign for sign it gives nearly the same text.

## Found before

No reading in print was found. Malcolm McBratney read these passages in part with the key of 1494 (*el re di Francia ... dal governo [22] ... e apto ad governare lui per non*), and withdrew his readings after a strict blind test (PR #797). Brice Dudout tested another key on Niccolini’s glossed letters (PR #830); it failed.

## The count

Our count is stricter than the contributor’s. Four words are holes: *apto* in doc. 42 twice (the p has no bar, so the sign is i), *messer* in doc. 49 (the blind copy has another sign in the middle) and *Ponzo* in doc. 90 (the blind copy has the p without a bar).

## Checked in the review (30 December 2026)

The key was run by script (check.py) and the words were counted again. An AI agent compared the page images: We did not open the images of the archive in Florence, because its terms do not allow automatic access. The signs were compared with Malcolm McBratney’s blind copy of November 2026 (`targets/milan1494/niccolini/blind`): it agrees in nearly every sign; the differences that change a word are counted as holes. No person has checked the signs or the reading.

## Transcription doubts

- doc. 42 lines 3 and 4, `6` in *apto* - read: i; checked: decode, transcription, image (by the contributor and by the blind copyist, not by us); the p of the same word in line 2 has a bar.
- doc. 49, fourth sign `9` in *messer* - read: a sign without meaning; checked: decode, transcription, image (by the contributor and by the blind copyist, not by us); the blind copy has a looped sign (r).
- doc. 90, first sign of *Ponzo* - read: p; checked: decode, transcription, image (by the contributor and by the blind copyist, not by us); the blind copy has 6 (i).

## Remaining gaps

- doc. 42: number 9, a person - blocker: open-codes; perhaps King Ferrante of Naples; it is also in docs. 35 and 72, but without a sure clear word
- doc. 42: number 20, a person - blocker: open-codes; by the sense Duke Gian Galeazzo Sforza
- *apto* twice, *messer*, *Ponzo*: one sign each - blocker: illegible; the images online are 1272 pixels wide; the original or a larger image would settle the bar of the p

## Escalation

- [x] siblings: doc. 72 and doc. 35 of the same volume, with clear words between the lines (used by the contributor).
- [x] clear-pages: the clear words around the cipher were used.
- [x] known-keys: the alphabet is that of `milan1494` (key sheet MAP LXXII doc. 183).
- [x] print: no printed reading was found.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: the open words were tried again with the words next to them.

## Credit

Bryce Adams (https://bryce.se), with Antigravity (Gemini): transcription, reading and translation (issue #5389, CC BY 4.0). Malcolm McBratney: blind copy of the four passages and a first partial decode with the key of 1494. Brice Dudout: tested key no. 25 of Gabbrielli on the glossed letters. Andrew Aymeloglu: work on the Milan key sheet of 1494 (milan1494), which has the same alphabet. Counts, comparison with the page images where named, and files: the review (AI agent).
