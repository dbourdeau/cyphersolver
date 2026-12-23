# Frozen plan (round 5, last on this message): "From Brig. Tipp" Playfair, Dec 1921 (IE-MA-CP-05-02-01 p. 104(4)), 54 letters

Lead agent (Claude Opus 5.5), 14 Dec 2026. NOT blind: round 4 gave PAAKSTER/PAKSTER, "ALLRAMRUNISTHELDATSEVENTYTWOHRSNOTICETOMOVETOENGLNEDUR" (margin 0.803, about 70% of letters in words: a miss by the 80% mark).
Second messages: none found. Searched by OCR text and page images: all local Collins Papers files, plus three Tipperary-area files fetched today (IE-MA-CP-05-02-04 Mid Tipperary, 05-02-05 South Tipperary, 05-02-14 3rd Southern Division): no other military cipher text; the enclosures mentioned (05-02-14 p. 17, three cipher messages, Oct 1921) are not in the file.
Candidates (fam.py, fixed before the run): every string within three edits of PAKSTER (streamed, deduplicated by square) and every one- or two-word string from a fixed 157-word vocabulary (regimental, place, military words and surnames of officers and politicians of the period): 3,459,914 distinct squares. I=J.
Test (run_r5.py target): every square on the 54 letters, mean quadgram score (pf.py of round 4).
Qualification (after freeze, before target): 4 plants of 54 letters under random squares of the family; >= 3/4 exact.
Controls: 5 shuffles of the 54 letters through the same family (seeds 9400-9404; compute-limited: each pass scores 3.46 million squares).
Pass mark (unchanged): best above the best control by >= 0.25; English over >= 80% of letters (lead) and >= 70% (independent reader). Otherwise a miss, and the lane stops.
