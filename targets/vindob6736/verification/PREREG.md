# PREREG onb-papyrus-ap6736 (written before any computation)
Frozen input: TRANSCRIPTION.txt (SHA-256 in FREEZE.txt). Qur'an text: alquran.cloud quran-simple-clean (SHA-256 in FREEZE.txt).
Test (a) plain Arabic / Qur'anic: for each line L1-L5 (Arabic part), ungapped sliding match of the token sequence against the
continuous rasm of the whole Qur'an (hamza ء dropped, classes as in TRANSCRIPTION.txt, '?' = wildcard counted as non-match,
alternatives = match if any). Score = matches / tokens. Controls: 200 random permutations of each line's tokens (seed 6736).
Criterion per line: best score >= 0.80 AND > max of the 200 controls. Global criterion: >= 2 lines pass AND their best hits
fall within the same sura passage (<= 3 verses apart).
Known deviation, stated now: the hypothesis "Q 72:28 (wa-aḥāṭa)" was formed by eye on L1/L5 before this file was written;
the test is therefore not a held-out measure. L2, L3, L4 were not fitted to any verse and serve as the quasi-held-out part.
Tests (b)-(d) are qualitative (sign-shape comparison), reported, no score.
