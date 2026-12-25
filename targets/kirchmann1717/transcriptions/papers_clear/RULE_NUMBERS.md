# Rule for a digit check of name codes (21 Dec 2026, written by the lead before the check)

Reason. Joining the runs with the period plain texts showed places where the key's name for a three-digit code does not fit the clear
words of the same sheet (for example "228", Dolgorucki, where the sheet speaks of Sweden; 238 is "la Suede"). The lead then looked at
the image and saw other digits at some of them. The lead is not blind, so its look settles nothing.

Check. A third helper that has seen nothing of this target reads every number of eight strips (`numcheck/S1.png` to `S8.png`, whole
lines, order mixed) digit by digit. It is told nothing about codes, names or doubts.

Places: 0053L run 6 (24 _ 10), 0056R run 2 (48 _ 24), run 3 (23 _ 53), run 4 (49 _), 0058L run 4 (311 _ 82), run 8 (last number),
0068R run 5 (x204 _ 82), run 7 (first number), run 10 (last number).

Decision. If the helper gives, as sure or likely, a value that differs from the transcription in use, and its reading of the other
numbers in the strips agrees with the settled transcription for at least 95%, the group is recorded as "misread" with the helper's
value in `reading/CHECKS_papers.tsv`. Otherwise it stays as it is. The transcriptions already frozen are not edited.
