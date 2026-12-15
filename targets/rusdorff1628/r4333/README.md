# R4333: the German number slip. Transcribed, attacked, not read

Work of 5-6 Dec 2026. Contributor: Brandon Murphy - zoomequipd, working with Claude (Anthropic).

**Result: no reading.** Nothing below gives a value to any number. What is recorded is a first transcription, the
tests made, and which keys were and were not tried, so the next attempt does not repeat them.

## The document

R4333 has four images. Image 3 is a slip of 15 lines in German: clear words with runs of dotted numbers between them
(`transcription.txt`). Image 1 is a short note with one run of eight numbers. The slip has 171 numbers, 62 distinct:
167 between 8 and 103, and four larger ones (385, 147, and two doubtful: 571 or "57. 1", 703 or 103) that stand
alone between clear words and look like code words. The transcription is by one reader and has not been re-read;
the doubtful digits are listed in the file.

Whether the slip belongs with the two London letters of 1624 (R4334, R4335, a different cipher; see
`../r4334_r4335/`) or with the 1625 letters (rusdorff1625) is not known. It carries no date that I could read.

## Observations

- 61 is the commonest number (13 times), then 30 (11), 95 (8, mostly at the end of a run), 77 (7).
- Repeats: `30 33` four times; `34 77` three times; `62 30` three times; `70 93 61`, `34 103`, `20 9` twice each.
  `61 77` ends a run before clear *und* on the slip and also ends the run in the note on image 1.
- No regular spacing: the index of coincidence of the numbers taken modulo p (p = 15 to 35) shows no period
  (`structure_test.py`), and merging the range into blocks of width 2 to 6 from every origin (20 settings) shows no
  block structure beyond chance against a relabelling null (`bands.py`; the largest z is +2.3, for blocks of two from an odd origin).

## Keys tried

None decodes the slip. `try_keys.py` holds the four tables read from the key box and prints their output.

| key | source | result |
|---|---|---|
| Rusdorff 1625 (letters 16-86, homophones 24 apart), shifts -40 to +40 (`rusdorff1625_key.py`) | `targets/rusdorff1625` | no; best -5.05 per letter (already noted in NOTES for shift 0) |
| Pawel-Rusdorff Palatine table, and the family built like it (six letter orders, blocks of 1 to 5 numbers, origins -6 to 44, one run or repeating rows; `family.py`) | `targets/pawel1624` | no; best -5.4 per letter |
| Oxenstierna-Camerarius 1625 block key, shifts -45 to +45 (`oxkey.py`) | as described in the project's leads | no; best -5.0 per letter |
| every key table file in the repository that maps numbers to text, 758 files, each at shifts -40 to +40 (`keysweep.py`) | repository | no; the best score (-3.25) is a syllable table giving nonsense |
| R4324 Ryning/Stralsund/Zobel, 33-104 | DECODE key record | no |
| R4325 chancery about 1640, the alphabet "a 7 ad 102" | DECODE key record | no (same range as the slip, different table) |
| R4326 Oxenstierna-Falkenberg, 10-112 | DECODE key record | no |
| R4328, an archivist's rebuilt Oxenstierna-Rutgersius key of 1625 | DECODE key record | no |

**The key box has not been searched.** Of the 21 undated or early number-key records in R4259-R4329 that I picked
as candidates, only R4324, R4325, R4326 and R4328 are served without a DECODE login; the other 17 (R4266, R4268,
R4276, R4277, R4280, R4281, R4287, R4288, R4290-R4292, R4296, R4310, R4311, R4313-R4315) return "Insufficient
permissions to see the full image", and I did not go round that. A newly registered DECODE account, logged in, gets
the same placeholder (checked 6 Dec 2026 on R4259, R4287, R4296, R4310, R4314): these records need an account with
image privileges. R4325 has several more alphabets and a large
nomenclator on its eight pages; I read only the "7 ad 102" alphabet. The project's own copies of these images (fetched
with its login, not in the repository) would settle this quickly: the thing to look for is a German table whose
letters run from 8 to 103 with code numbers in the hundreds.

A lead from R4328: the archivist's note there says the Oxenstierna-Rutgersius key of 1625 is built on the same
principle as Rusdorff's cipher. Its principle is letters in four groups of six (a-f, g-m, n-s, t-z), each row an
arithmetic run (every third number from 3, 5 and 7; every sixth from 40, 42 and 44; every second for t-z).
`prog.py` searches that family (any start and step for each row). On the slip it found nothing better than on the
same numbers scrambled (best -908 against -883 for the scrambled control). **But the search is weak:** on a planted
German text of the slip's size, enciphered with the R4328 table itself (`plant.py`), it recovered only part of the
key. So this is "searched, nothing found", not "this family is excluded".

## Blind solving

`hom_num.py` is a homophonic solver for number tokens with a null value and a German model of the 1640s, holding the
clear words fixed as context. Twenty-four restarts on the slip gave twenty-four different pseudo-German texts with
similar scores (best totals -563.6, -565.2, -565.7); only 61 = e, 30 = e, 33 = r and 84 = n recur in all of the best
eight, and that agreement is no more than the solver putting common letters on common numbers. The control settles
what this is worth: on the planted German text of the same size and layout the solver reached the same scores
(-546 to -572) with only 34 to 48 of 167 letters right. **At about 2.9 tokens per sign the slip is too short for a
blind solve by this method**, and no reading is claimed.

## What would move it

1. The key: the unseen key-box records above; then Rusdorff's own papers (UB Kassel copybook, see NOTES).
2. More text in the same cipher. The Rusdorff bundle (E 701) is said to hold more letters "annotated as unsolved
   cipher"; DECODE has only these.
3. A second reading of the numbers, and a full reading of the clear German, which would give word-boundary cribs.

## Files

- `transcription.txt`: the slip and the run of figures on image 1.
- `slip.stream`: the same as solver input (numbers; `[clear words]`; `|` for a code number or unread word).
- `try_keys.py`: the four key-box tables and their output on the slip.
- `structure_test.py`, `bands.py`: the spacing tests. `rusdorff1625_key.py`, `family.py`, `oxkey.py`, `keysweep.py`: the key
  sweeps in the table above.
- `hom_num.py`: blind solver. `prog.py`: search of the arithmetic-rows family (add a fifth argument to scramble the
  numbers as a control). `plant.py`: makes the planted control text `plant.stream`.
- The scripts need numpy and the repository's `lang` package. Run from this folder, e.g.
  `python3 hom_num.py slip.stream 24 300000 11`, `python3 plant.py`, `python3 prog.py plant.stream 40 60000 5`.
