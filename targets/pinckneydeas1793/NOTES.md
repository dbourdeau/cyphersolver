# C. C. Pinckney to Thomas Pinckney, Charleston, 16 April 1793: two lines in the cipher settled with W. A. Deas

Status: in progress

Two lines of a letter from Charles Cotesworth Pinckney to his brother Thomas, then United States minister in London, are in a shifted-alphabet cipher. The printed edition gives the letters of both lines and no reading. Line 1, shifted back by three, gives **"Virginia is for war with England"**; this shift was the only one to pass a test written before the scoring run. That test is not blind: it was written after all 26 shifts of both lines had been seen. Line 2, shifted back by four, gives **"the other stands for neutrality"**. That shift was chosen after the same test had missed, so line 2 is a proposal. By the strict count only **2 of 11 words** come out exactly as the key gives them for the letters as printed, so the text is classed *decoded, not read* until the manuscript is seen. In the other 9, one or two letters differ, so they count as holes. The differences repeat in a few pairs: u for v, e for i, r for x, e for h, g for q, and one letter left out. These look like misreadings of the hand, by the editors or by the writer. Only the manuscript can settle them. [Transcription](transcription.txt) · [Key](key.tsv) · [Decryption](decryption.txt) · [Reading](reading.md) · [Translation](translation.md)

This is a different document and a different cipher from `targets/pinckney1793`, which is Thomas Pinckney's official code (Jefferson's Code No. 16) of 1793-1813. Here the writer is C. C. Pinckney, the system is a private shifted alphabet, and it is not in the catalogue.

## The document

- **Printed witness used:** *The Pinckney-Horry Papers Digital Edition* (University of Virginia Press, Rotunda), document PIHO-01-01-02-0625, Charles Cotesworth Pinckney to Thomas Pinckney, Charleston, 16 April 1793. The edition is licensed. Only the two lines of cipher letters are given here (`transcription.txt`), with the clear text around them summarised, not quoted.
- **Pages:** recorded as unknown. The manuscript was not seen, and the witness used is the online digital edition, which gives the letter as text with no page or leaf count; the printed Pinckney-Horry volumes were not checked.
- **Manuscript:** the edition page we saw names no repository. The Pinckney family papers of this date are divided between the South Carolina Historical Society and the Library of Congress; which holds this letter was not established. The manuscript was not seen.
- **Context in clear (summarised):** Pinckney hopes that "our Friend Deas" (William Allen Deas, who had sailed in the *Amelia* to become Thomas Pinckney's secretary of legation) has arrived, and says he settled a cipher with him. Ralph Izard "of the Elms" has just arrived in Charleston, and the two cipher lines give what Izard says. The clear text then goes on to the European war ("these commotions") and the hope that America stays out of it.

## Method and replay

The test was written before the run and its hash recorded (`test/TEST_PLAN.md`, `test/TEST_PLAN.sha256`, 25 Nov 2026 19:15 EST). It scored all 26 shifts of each line in two ways: English letter frequency, and the number of decrypted words within one letter of a dictionary word. As a control, it gave the share of 1,000 random substitution keys that reach the same word score. Pass mark: the chosen shift is first on both scores and at least 2 words ahead of the next. Output: `test/caesar_test_output.txt`. The plan was written after the shifts of both lines had been seen: as `test/TEST_PLAN.md` itself records, a single listing of all 26 shifts of both printed lines was looked at first. Line 1 is therefore not a blind test. The plan fixed the scoring and the pass mark, not the choice of shift.

- **Line 1 passed.** Shift 3 (plain a = cipher d) is first on both scores. Its 7 of 7 groups are near English, against 6 of 7 for the next shift. No random key of 1,000 reached 7.
- **Line 2 missed.** Shift 4 ranked third on the word score (2 of 5) and third on letter frequency. 89 of 1,000 random keys reached 3 words. The word score is too lenient for short words, so the miss neither rules shift 4 in nor out.
- **After the test**, shift 4 on line 2 gives `nhq othaq stanas foq neutqaliny`. The word lengths 3-5-6-3-10 fit "the other stands for neutrality". Every difference is one of the letter pairs already seen in line 1, plus r for x (twice) and e for h (once).
- **Letter positions** (count by Daniel Bourdeau in his review of 14 Dec 2026, recounted by `replay.py`): comparing the ciphertext with the reading letter by letter, shift 3 gives the reading's letter at 23 of the 26 cipher letters of line 1, and shift 4 at 19 of the 27 cipher letters of line 2. For line 2 this is better evidence for shift 4 than the dictionary-word score, which ranks it third. It measures how close the reading stays to the shift's output, and the reading was made from that output, so it supports the shift without being a test of it.
- **Replay:** `python3 -IB replay.py` in this folder re-derives `decryption.txt` from `key.tsv`, recounts the reading (2 of 11 words exact; 12 of 54 letters marked), counts the letter positions at which each line's shift gives the reading's letter (23 of 26; 19 of 27) and repeats the letter-frequency ranking (line 1: shift 3 first; line 2: shift 4 third). `python docs/_replay.py pinckneydeas1793 --check` from the root gives "reproduces (every difference marked)". The word-score half of the frozen test needs `/usr/share/dict/words`, so it is kept as a record (`test/caesar_test.py` and its output) and not rerun by `replay.py`.

Line 1 uses shift 3 and line 2 shift 4. One shift per line or per sentence would fit a key word whose first letters give 3 then 4, and D-E-A-S, the name of the man the cipher was settled with, gives exactly 3, 4, 0, 18. That is a guess from two lines and is not used anywhere in the reading.

## Transcription doubts

No image of the manuscript was available, so none of these was checked on an image; each stays open and is marked in the reading.

- `lgld` (line 1, word 2) - read: as printed; checked: decode; image not available. The key wants `lqld` (Virginia); g for q is a likely misreading of the hand.
- `lu`, `jsu`, `sxleu`, `riyxuepmrc` (u where the key wants v; lines 1 and 2) - read: as printed; checked: decode; image not available. u and v are often alike in hands of the time.
- `eru`, `rlu`, `sxleu` (e where the key wants i) - read: as printed; checked: decode; image not available. An undotted i reads as e.
- `rlu`, `riyxuepmrc` (r where the key wants x) - read: as printed; checked: decode; image not available.
- `wxerew` (e where the key wants h, line 2) - read: as printed; checked: decode; image not available.
- `hqjoqg` (line 1, last word) - read: as printed; checked: decode; image not available. The key wants `hqjodqg` (England); one letter is missing in the print or in the manuscript.

## Remaining gaps

- The nine marked words (12 marked letters) - blocker: needs-physical-access. Whether the print or the writer made each slip needs the manuscript or a photograph of it.
- The shift of line 2 - blocker: workable. It was chosen after the pre-set test missed. A second sample of the same cipher would test it: another letter between the Pinckney brothers or Deas in 1793-94 with cipher in it. None has been found yet.
- The key rule (one shift per line, a key word such as DEAS) - blocker: workable. Two lines cannot fix it.
- The manuscript's repository and shelfmark - blocker: needs-physical-access. Not shown on the edition page we saw.

## Escalation

- [ ] siblings: no other cipher passage of the Pinckney-Deas cipher found yet. The other Pinckney-Horry letters of 1793-94 have not been searched for cipher.
- [x] clear-pages: the clear text of the same letter was read. It names Deas and Izard and the subject, but gives no clear version of the two lines.
- [n/a] known-keys: no key survives. A shifted alphabet needs none beyond the shift.
- [x] print: the edition prints the letters with no reading. Two web searches (the cipher strings, and the English sentence with "Pinckney 1793 Deas") found no reading. The printed Pinckney-Horry volumes have not been checked separately.
- [x] key-rebuild: all 26 shifts of each line scored (test/). Line 1 is fixed. Line 2 is proposed.
- [ ] retry: a key word schedule (DEAS and others) could be tested once more cipher of this system is found.

## Sources and credit

- Charles Cotesworth Pinckney wrote the cipher; he and William Allen Deas settled it (letter of 16 April 1793).
- The editors of *The Pinckney-Horry Papers Digital Edition* transcribed and printed the cipher letters (PIHO-01-01-02-0625). They gave no reading, and none was found elsewhere.
- Andrew Beling (ajbeling), with AI agents, found the two lines in the edition during a survey of 25 November 2026. He also set the test, recovered the shifts and wrote the reading. No person has checked the reading.
