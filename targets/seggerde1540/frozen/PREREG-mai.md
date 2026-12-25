# PREREG-mai - seggerde1540, written 25 Dec 2026 BEFORE the May 1540 cipher passage is decoded

Passage: Stephan Schmidt to Johann Stopler, May 1540, f. 18r ll. 13-14 (Arcinsys image 35), the only cipher passage
of the May letter (ff. 18-19, images 35-37). Transcription: `transcription-mai.tsv` (sign ids of `key.tsv`), written
from the image before any decoding and frozen with this file (SHA-256 in `SHA256SUMS-mai`).

Key: `key.tsv` exactly as frozen on 22 Dec 2026 (21 letters; p and q blank). The flat Z sign valued p on 24 Dec is not
in it; the May passage, as transcribed, has no flat Z sign, so it cannot test p.

What was seen before the freeze: the decoder knows the key and Schmidt's April hand (it is how the signs are named), and
could read letters in the head while matching signs; the transcription was nevertheless written as sign ids and not
run through the key. The clear text around the passage (ll. 12-15) and the margin note beside it were seen at low
resolution only; the margin note was not read before the freeze.

Measure (one run, `measure_mai.py`, output `measure_mai_output.txt`): the light rule for a short text, as Test 2 of
22 Dec. Mean letter-bigram log-likelihood per character of the decoded passage under the add-1 bigram model trained on
the f. 3 reading of the April letter (`lecture-f3-complete.txt`), frozen key against 2,000 shuffled keys (values of
the key permuted among the signs, seed 1840). Pass: score above the maximum of the 2,000 controls; z reported.
Run twice only in the sense of the Hz / "2 Cb" alternative at M2 signs 3-4: the frozen transcription (Hz) is the
scored one; the alternative is decoded and reported, not scored.

Then the decode is read in its clear context and counted by the README word rule, the May letter as its own document.

Departure, known beforehand: no RFC 3161 time stamp (freetsa.org refused by this session's network) and no push
allowed; the order rests on the local commit of the freeze before the commit of the result.
