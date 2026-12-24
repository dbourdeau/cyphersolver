# PREREG - fredrik1765, U1 against the printed correspondence
Written 24 Dec 2026, before any volume was opened.
- Question: is U1 (K 259, 00059R-00060R) printed in the Politische Correspondenz Friedrichs des Grossen (vols 23-25; Oeuvres ed. Preuss vol. 27 as a fallback)?
- Search terms, fixed now: every letter headed to the Queen of Sweden (REINE DE SUEDE) from Aug 1764 to Dec 1765, plus "Schwedt", "tuteur", "stadhouder/stathouder", "marier votre fils", "Sophie", "treize ans".
- U1 is "printed" only if one letter to the Queen carries at least 5 distinct runs of 4+ consecutive SURE words of marked_U1.txt. Controls: the same count on every other letter to the Queen in the volumes.
- If printed: align by words; each of the 145 probable words is confirmed (same word at the aligned place), corrected, or without counterpart; the sure words are scored in the same way (error rate of the table). The 9 unread words are given from the print and labelled so.
- If not printed: say which volumes and which letters were searched; no change to the count.
- Prior measurement: the count 188/145/9 was made on U1 itself; U1 has never been compared with a clear text.

## Addendum, 24 Dec 2026, written after the print was found and the word comparison run, before the code alignment
U1 is printed (Fersen III, Bilaga XXIII). A word of the final reading counts as read when (a) it stands at the aligned place in
the print, or every code in it has a value in the contributor's table, and (b) the codes allotted to it by the aligner spell it
with an edit distance of at most a third of its letters (min. 1 allowed only for words of 4+ letters). Everything else is a hole. Controls: 200 shufflings of the
values among the codes (seed 20261224), same score. Supplement values are fitted on U1 itself: (b) is in-sample, only the word
comparison of the 10 Dec reading was made without knowledge of the print.
