# Bü 710, Normann, Ligny, 28 Oct 1801: rule for the tests, written before any program was run on the cipher
Written 24 Dec 2026. Source: one on-screen transcription of cipher and period clear ("ad No. 1"), one pass, not second-read.
Seen before writing: the whole transcription, and the first numbers of the published table (normann1801/key.tsv, codes 1-147).
By eye, one stretch was matched before this rule: 155 16 = ma; 122 5 109 108 21 30 65 185 61 164 144 = negociation;
151 85 184 3 = sera; 136 65 161 121 = sans. These 21 groups suggest one number = one letter with a table other than Batz.
They lie in the training part.

A. Is it the published table? Table applied with the published scorer (score.py of normann1801, unchanged rule), against the
   period clear, 200 shuffled tables, seed 1801. Numbers and letter codes are also reported apart. Pass: 75 % and best control + 30 points.
B. If the numbers fail, a number table is rebuilt from the pair.
   - Segments (stretch of cipher between words in clear on the sheet -> same stretch of the period clear) are fixed by hand
     from the sense and hashed before the alignment runs.
   - Training: segments of view 1 and view 2 left. Held out: segments of view 2 right and view 3.
   - Alignment by program: monotone, one number = one letter, with penalties for a null or an unwritten letter; EM on training only.
   - Test, once: the training key decodes the held-out numbers that it knows; score = share of them aligned to an equal letter of the
     clear (same monotone alignment, equal letters only). Controls: 200 permutations of the values among the numbers of the training key.
     Pass: >= 85 % and >= best control + 30 points. A failure is reported as a failure.
C. Only afterwards the key is completed with all segments. Grades: "sure" = at least 2 occurrences agreeing and at least 80 % of
   all occurrences; "single" = one occurrence; "open" = conflict. Letter codes: only when a segment isolates the word.
D. The text is already known in clear: this is a control and a key, not a new reading.
