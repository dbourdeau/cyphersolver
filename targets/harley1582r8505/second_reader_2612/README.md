# Second reading of 14 words (26 Dec 2026)

Result: **5 of the 14 words confirmed** (quils 1.1, plusieurs 4.8, Navarre 4.9, principaute 4.11, bagues 3.44), so
**793 -> 798 of 822 cipher words (0.971)**: 263r 74/77, 263v 81/82, 264r 255/259, 264v 388/404. 24 holes are left, 9 of them
still workable: the class stays read in part.

A second AI reader framed the signs of these words again on the DECODE R8010 photographs, all signs and not only the doubtful
ones, mixed them with 159 control signs and named each shape. Rule, table of shape names and frames were hashed first
(`PREREG.sha256`); one addendum, for a shape missing from the table, was hashed after the sheets were seen and before their key
was opened (`ADDENDUM.sha256`); the answers were hashed before scoring (`ANSWERS.sha256`).

Controls: 153 of 159 (0.962, bar 0.95). Four of the six misses are the four-dot sign, which our table named "dot" where it
should have said "dots"; the others are one `ne` read as `#` and one `cy` read as `psi`. By the rule those shapes cannot confirm anything.

| word | second reading | outcome |
|---|---|---|
| quils, plusieurs, Navarre, principaute, bagues | every sign as in `../holes_2612/words.tsv` | read |
| canes 1.11 | first two signs named J and Tu, not tl and psi | hole; by the key J and Tu are also c and a |
| sauoir 3.48 | fourth sign has three legs (PiG), not two (Pi) | hole; by the key PiG is also o |
| Belieure 3.10 | second sign named tr; a long stroke of the clear line above crosses it | hole |
| barbets 1.12 | psi named Tu, second b uncertain, lone bar not in the table | hole |
| esloigner 2.17 | first sign named Gm, not 7 (both e); last sign illegible | hole |
| defie 3.26 | all five signs as expected, but `ne` failed a control | hole |
| armee 3.27 | the single dot has no valid control | hole |
| desquels 2.24 | the word begins on the line above; most of its signs were not framed | hole, not tested |
| n'y 3.27 | second sign named V, not y | hole |

In canes and sauoir the shapes we read spell the word through the key, but the rule fixed beforehand asked for the same sign, not
the same letter, and we did not change it afterwards.

Files: `PREREG.md`, `ADDENDUM.md`, `shapes.tsv`, `frames.txt`, `build.py`, `answer_key.tsv`, `answers.txt`, `score.py`, `score_output.txt`.
Score again with `python3 -I -B score.py ../holes_2612/words.tsv`.

Limits:

- The reader knew the 14 words and saw their lines when placing the frames. It did not know which sign was expected at any place,
  which signs had failed, or the key. While locating the words it saw the positions of signs put to the first check. So the reading is blind to the expected signs, not to the words.
- Tiles 33 and 210 were also viewed with a wider margin, without their identity, before the answers were hashed.
- It is another run of an AI agent, not a person. No `sign_check` or `reading_review` is claimed.
- Shape names were tied to transcription labels on other lines (1.2, 1.5, 1.10, 4.1-4.7). Some of the 159 control signs come
  from those same lines.
- Hashes are local, with no outside timestamp. The sheets are cut from DECODE photographs and are not published.
