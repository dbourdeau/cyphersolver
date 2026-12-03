# Pre-registered test of the JQA table on the second coded leaf (3 Dec 2026)

Files kept exactly as they were frozen (the hashes below are those named in `PREREG-0312.md`, which is in French and is
not translated here, so that its hash and time stamp still hold).

- `PREREG-0312.md`: the plan, written before the leaf was decoded. SHA-256 in `PREREG-0312.sha256`
  (f041713c…acdb471b); RFC 3161 stamp from freetsa.org, `PREREG-0312.md.tsq` / `.tsr`, time 2026-12-03 20:49:43 UTC
  (`openssl ts -verify -in PREREG-0312.md.tsr -queryfile PREREG-0312.md.tsq -CAfile cacert.pem -untrusted tsa.crt`
  with freetsa's certificates). The stamp is the contributor's record: no issue comment on #1023 was posted, and this
  is not in the `tools/holdout` format, so it is a notice in the sense of CONTRIBUTING ("Held-out tests").
- `transcription-0312.txt`: transcription version 1 (3ba86110…aa57c), the only one the measure used.
- `measure.py` (e7f2b188…b2ddb), `mklex.py` (e0788992…aa92): the measure and the generator of its word list and
  bigram list from `../../jqa/ford_writingsofjohnqu03adam.txt` and `ford_writingsofjohnqu04wort.txt`. The two lists are
  not committed (the bigram list is 1.2 MB); regenerated on 3 Dec 2026 from this repository they give the frozen hashes
  (lexicon 2e29858f…24d5, bigrams 51f42a14…60a9f2).
- `resultat-mesure-0312.txt`: the output of the single run.

**The plan in English.** Apply `../../jqa/code_table.tsv` at origin/main 64a0ad9 (sha256 6af6b6cd…0215910) alone, with
no overlay from everett1825, crawford1813, ellis1839 or our own notes, to the 93 groups. Segment the decoded values into
words of the Ford lexicon (1-6 consecutive groups per word, dynamic programming); a group counts as plausible English
when its word forms with an adjacent word a bigram attested in Ford vols 3-4. MEASURE = plausible groups / valued groups.
Controls: 200 tables with the value column shuffled (seed 20261203). Pass: MEASURE >= 0.85 AND >= best control + 0.30.

**Calibration stated in the plan before decoding** (section 4): the same measure gives 0.678 on everett1825, 0.581 on
crawford1813 and 0.473 on ellis1839 (best controls 0.107-0.114), so a miss on the 0.85 mark alone was expected and would
not refute the table; the plan kept the thresholds anyway.

**Declared departure** (section 5): the transcription was made from the image before any decoding, with one exception:
to choose between 97<> and 970<> on line 1, the table values of the 11 groups of line 1 (and of 126, 1048, 620, 970) were
looked up. Line 1 was not changed afterwards (97<> was kept on the form alone, the same at its three places).

**Result** (one run, `python3 measure.py code_table.tsv transcription-0312.txt lexicon bigrams`, reproduced on
3 Dec 2026 against this repository's table): 93 groups, 89 valued (coverage 0.957), 53 plausible: **MEASURE = 0.596**.
Controls: best 0.213, median 0.045. Margin +0.383 (> +0.30), but 0.596 < 0.85: **by the plan, a MISS**. It lies within
the 0.47-0.68 band of the three letters already read in this code. The later review of the signs (transcription v2) did
not re-run the measure.
