# DLI.13.2524-2527, 2576, 2583, 2595 (September and December 1890): criterion

Written 27/12/2026, before any group of these seven telegrams was run against a key. Not blind: the reader had read
the clear texts on the scans and had had the whole of `../KEY_FROZEN.tsv` on screen before typing the groups.

Inputs: `tokens.txt` (groups as written; one transcription), `clear_*.txt` (the clear text on the page as read).

Test, the 1886 table (`../KEY_FROZEN.tsv`, unchanged), `measure.py`:
- Unit: a numeric code group the table holds. Verb indices (`cs`), plural marks and words left in clear are not units.
- A group followed by a verb index is matched by its stem (value without final -ar, -er, -ir).
- Score: the largest number of units whose values occur in the clear text as non-overlapping substrings in the cipher
  order (letters only, accents dropped, ñ kept apart from n).
- Controls: 200 keys with the values permuted among codes of the same kind (seed 2712).
- A telegram with at least 20 known units holds if score/known >= 0.90 and score is above all 200 controls; with fewer
  it is reported only. The seven together are judged by the same two conditions (control = sum over the seven for one
  permuted key).

Values the table lacks (`new_values.tsv`), read from the clear text. A value is listed only if
1. it is exactly the piece of clear text left between the neighbouring groups or clear words that are already
   accounted for (or the split with a second unknown group is forced by that group's value elsewhere);
2. for a dictionary code (above 450), it sorts between the nearest frozen codes below and above it;
3. no other occurrence of the code, here or in `../dli13_1890/new_values.tsv`, contradicts it.
Anything else goes to `open.tsv` with the reason. A verb is given as its infinitive; a value resting on one occurrence
is marked as such. None of this is a new reading: every telegram carries its clear text of the time.
