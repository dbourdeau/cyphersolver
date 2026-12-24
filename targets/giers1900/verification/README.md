# Tests

## Held-out test, 24 December 2026
Order: protocol, search on the working part, key frozen, one measurement. **The hashes were kept locally and not published beforehand**, so the order rests on our record. The plan (`PROTOCOLE.md`), the freeze (`GEL.md`), the key and the script are in [frozen/](frozen/), byte for byte, in French. `GEL.sha256` also names two files that hold ciphertext, `travail.txt` and `tenu-a-l-ecart.txt`; they are left out, like the raw result. `mesure.py` also needs a corpus of four Russian works from Wikisource that was not kept, so this measurement cannot be rerun here.

- Kept out: the last 120 letters of image 650 (letters 139-258), never deciphered before the measurement.
- Score of the key -24.48; best of 600 controls -30.81 (200 shuffled texts, 200 shuffled keys, 200 random sets of shifts). The threshold fixed in advance was passed.
- **Only the first 42 letters came out as Russian.** The key jumps two places at letter 181, which the frozen rule did not know. The jump was put in after the measurement, and the rest then reads as the end of the same sentence. Those 78 letters are read, but the measurement does not validate them.
- The scoring had a coding fault in its back-off. Corrected afterwards: -5.49 for the key, -5.81 for the best control.
- Departures from the plan: the first two jumps in image 650 were set by a phase search before the key search; four works in the corpus instead of more; the treatment of й, ы, ю and ь was settled after a first look at the output.

## Control that can be rerun
[control.py](control.py), written after the reading, uses only general frequencies of Russian letters. It needs the ciphertexts ([INPUTS.md](../INPUTS.md)). Output: [control.txt](control.txt).

- For each of the four turns, the shift of the key ranks first of 26, on the four different telegrams together and on the kept-out letters alone (with the jump at letter 181 applied).
- None of 10,000 keys with the same shifts and the plain alphabet in random order does as well.

## Blind second reader
An AI model of the same family received the raw output of the key, mixed with three nonsense controls, without our reading. It read all the real pieces and called the three controls noise. It counted 217 words: 193 sure, 20 with a slip corrected, 4 open. The count in [NOTES.md](../NOTES.md) is stricter and replaces it.
