# General von Malaisé, Königgrätz, 2 July 1866: nine cipher words for the Bavarian command (BayHStA, Gesandtschaft Wien 1708, image 268)

Status: read. 8 of 9 cipher words (short-text floor); one letter is lost at the edge of the sheet and supplied.

Contributed by Jacob Houtrouw (TheLightningCount), with Claude (issue #3847; CC BY 4.0). Not in the catalogue, not on DECODE.

## What it is

Major General von Malaisé was Bavaria's military plenipotentiary with the Austrian commander Benedek. He asked the Bavarian legation in Vienna to telegraph nine cipher words to Prince Karl of Bavaria, for General von der Tann. The letter has no date; the postmark is Königgrätz, 2 July, the day before the battle. The legation asked Munich what to do (image 272); no answer is in the volume.

Brice Dudout had named the letter in the notes to `bavariatelegraph1863` as "nine groups of letters in another system". It has nothing to do with the legation's code book.

## The key

Vigenère with the key word **HOLZ** over 25 letters (no j). The key runs on from word to word. At the end of the first line one letter is cut off; the key moves on by one place there, which shows that a letter is missing.

## Text

Oestreich nicht durchgedrungen, zieht südlich, verfolgt von Preussen.

Austria has not broken through, is moving south, pursued by the Prussians.

## Checks

- The 58 letters were compared with the scan by the review: the same.
- `python replay.py` gives the text.
- The contributor's control: each line alone puts HOLZ first among all keys of one to four letters, far above shuffled lines. Not run again.
- "Pursued" is how it looked to the general: the Austrian staff history says that the enemy did not press on 1 July.

## Transcription doubts

- `.` (end of the first cipher line, after fmrbtuup) - read: gedrunge[n]; checked: image, decode; the edge of the sheet cuts through the p, and the key moves on by one place there. Supplied, counted as a hole.

## Remaining gaps

- The last letter of the fourth word - blocker: illegible (cut off at the edge); the word is not in doubt.

## Escalation

- [x] siblings: two letters of the general in clear in the same volume (images 19 and 24); no other cipher.
- [x] clear-pages: 384 images looked through by the contributor, no decipherment.
- [x] known-keys: the legation's code book does not apply.
- [x] print: two staff histories of 1866 and the web, nothing found (contributor).
- [x] key-rebuild: complete.
- [x] retry: the second line read alone gives the same key word.
