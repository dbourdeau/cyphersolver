# New Year greetings in flag semaphore, Newcastle, 1909

The card to **Miss E. Bennett** reads **“Best wishes for a happy New Year.”** Its last two underlined lines read **JACK** and **M.A.S.** The standard flag alphabet gives 33/33 signs with no changes to the recorded arm positions. The sender’s identity and the relationship between the two inscriptions are open.

## Source

Nicholas Gessler published the two faces as item M, “Newcastle Encrypted Post Card,” in *Collections in Cryptology*, his Duke-hosted teaching collection. The clear address reads Miss E. Bennett, Watkin St., Merewether, Newcastle. The handwritten date is `31-12-09`. The postal cancellation names Newcastle, N.S.W. Its center is partly obscured, so the date field uses the handwriting. The front depicts a child in a sailor suit at a ship’s wheel. [Collection record](https://people.duke.edu/~ng46/collections/crypto-paper.htm) · [back](https://people.duke.edu/~ng46/collections/crypto-pc-newcastle-back.jpg) · [front](https://people.duke.edu/~ng46/collections/crypto-pc-newcastle-front.jpg).

## Transcription and reading

The paired compass bearings are measured from the central join in the receiver’s view. If only one ray extends from the downstroke, the other arm is drawn directly down and shares the stem. Order within a pair has no significance. The two inventories were recorded separately. The cold reader froze the back sign inventory and identified the standard alphabet before opening the front or consulting the earlier work. Adding the implicit southern arm and putting the directions in compass order reconciles every position. The results apply the fixed published semaphore chart. [Standard flag semaphore chart prepared by Jim Croft](https://www.cpbr.gov.au/flags/semaphore.html) · [reconciled bearings](transcription.tsv) · [original inventory](frozen/primary-signs.tsv) · [cold inventory](frozen/cold-signs.tsv).

The back has wide gaps before `WIS` and `FOR`. A later look at the scan after reading also supports smaller gaps after `A` and `NEW`. These are marked as probable in the transcription and the frozen groupings are preserved. The original line break splits `WIS/HES`. Small dots follow M, A and S. The first sign of that row has southwest and east rays, giving M. The first sign of the row above has north and east rays, giving J. The unexpanded initials and underlined name are distinct inscriptions. [Literal lines](literal.txt) · [reading](reading.md).

## Measurement

The normalized inventories agree at **33 of 33 positions**, representing **18 distinct signs**. All 33 signs reproduce the edited reading. The seven greeting words, `JACK` and `M.A.S.` counted as one dotted initialism make nine reading units, with zero holes. The clear postal address and date are outside the count.

The orientation check fixes the seven greeting word lengths after recognizing the plaintext. Only the original orientation gives 7/7 dictionary words against a maximum of 2/7 for the other fifteen orientations and 3/7 for 999 sign-order shuffles. This is a descriptive check of alternatives. It uses the already published alphabet. [Geometry controls](geometry-controls.txt) · [cold recognition and test setup](frozen/cold-reading.md).

From the target folder, run `python3 -IB replay.py --transcription` for the reconciled table, `python3 -IB replay.py` for the literal lines and `python3 -IB verify_geometry.py` for the controls. The last script uses the repository’s `lang/lexicons/en.json.gz` or an explicit `--lexicon` path. `replay.py` also provides the adapter for the repository’s replay checker.

## Transcription doubts

- none: the two separately recorded sign inventories (`frozen/primary-signs.tsv`, and `frozen/cold-signs.tsv`, frozen before the earlier reading was seen) give the same arm pair for all 33 signs once the implicit downward arm is added; checked: image, decode, transcription. The open points are spacing, not signs: the probable gaps after `A` and `NEW` (row 3 position 2, row 4 position 4, marked `probable` in `transcription.tsv`), and the partly obscured cancellation, which is outside the cipher.

## Remaining gaps

The sender and the relationship of JACK to M.A.S. remain unidentified. The exact day of the cancellation remains indistinct. Indexed searches and captured catalogue checks found no earlier published reading of this exact card. Publication priority remains open.

Andrew Beling directed this work with AI agents. A Sol high session recorded the original reading. A separate Sol high session transcribed the back before seeing the prior reading and reproduced all 33 letter values. Nicholas Gessler made the images available. Jim Croft prepared the semaphore reference used here.
