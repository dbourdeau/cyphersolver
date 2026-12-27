# Protocol, Malbran de La Noue 1741: key rebuilt from the interlinear decipherment of the time

Written before any alignment was computed. By eye, while copying, some repeats had already been noticed (655 monsieur,
438 vous, 444 en, 22 de, 805 pre, 586 33 818 piece): the test below is therefore a check of consistency, not a blind test.

Input: malbran1741_copyA.txt (figures equal in copy B for every group) and the clear text, normalised in align_malbran.py.
Method: the clear text is cut, in order, into one string per group (0 to 12 letters). The cut maximises: agreement between
occurrences of the same group, cuts at word ends, plausible lengths; the end of a manuscript line may drift by 14 letters.
Measure: number of occurrences of repeated groups that carry the majority non-empty value of their group, and only for
groups where at least two occurrences agree.
Controls: 200 random orders of the same groups on the same text, same program, same number of restarts.
Pass: measure above every control.

Grades: "confirmed" = at least two occurrences agree; "single" = one occurrence, probable only; "open" = occurrences disagree
or the cut between neighbours is not fixed by the text. The key is partial and rests on a decipherment of the time.
