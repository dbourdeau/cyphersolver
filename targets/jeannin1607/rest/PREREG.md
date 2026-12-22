# PREREG jeannin1607, untranscribed pages of BnF Français 3516 (22 Dec 2026)
Written before any sign of ff. 87v-88r, 112v-116v is transcribed. What was seen before: the full-page
thumbnails of f. 87v (view 151) and f. 112v (view 193), Lasry's key chart and report, EscalatorStudios' additions.
The period decipherment stands between the lines and the text is in print: this is a transcription and key check, not a discovery.

1. Held out: f. 115r (view 198), whole cipher part. Neither its signs, gloss nor printed text is used to set the key.
2. Order: (a) transcribe the signs of the other pages with our own labels and read their period gloss;
   (b) set key.tsv from Lasry's chart, the published additions and those glosses; freeze it (SHA-256 in FREEZE.txt);
   (c) then transcribe the signs of f. 115r by shape; freeze that file (SHA-256);
   (d) only then transcribe the gloss of f. 115r; (e) measure once.
   Known limit: the gloss is on the same image as the signs, so (c) is not blind to it. Signs are labelled by shape only;
   a sign whose shape is unclear is written ? even if the gloss tells the value. No later correction enters the measure.
3. Normalisation, both sides: lower case, no accents, j->i, v->u, letters only. Gloss abbreviations expanded,
   struck words left out, passages in clear left out. An unknown sign gives one character '#'.
   Repetition sign = value of the sign before it.
4. Measure: 1 - Levenshtein(decode, gloss)/max(length), over the whole page.
   Controls: 200 shuffled keys (seed 1607): values permuted among the letter signs, and separately among the other signs.
5. Pass: agreement >= 0.85 AND >= best control + 0.30. Otherwise "test failed", key "proposed, not validated".
6. Words: sure = decoded by the key, or by the key with the gloss agreeing; probable = hole. Counted by script.
7. A key value needs a gloss or print alignment; one attestation = provisional.
