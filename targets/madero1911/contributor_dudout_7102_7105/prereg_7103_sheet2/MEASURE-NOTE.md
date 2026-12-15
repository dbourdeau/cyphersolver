# Measure on 7103 sheet 2 (PREREG-F2, frozen and timestamped by DigiCert 14 Dec 2026 08:19:31 UTC, before any decoding of sheet 2)
Rule: sheet v22 as it is, on the 10 cipher spans of sheet 2 (304 letters), against 200 matched control keys (the values of v22 shuffled
over the same pairs, seed 1462). Statistic and threshold taken unchanged from PREREG-0912 (which failed on 9 Dec):
PASS = car >= 0.85 AND car >= best control + 0.30 AND n >= 300. Sheet 2 had never been seen before that day: a fresh portion.
Raw output (MESURE-F2.txt, verbatim): car 0.911; controls max 0.509 (mean 0.273); margin +0.402; script verdict NOT VALIDATED.
- car and margin: met. n >= 300: NOT met as the frozen script counts n, in decoded characters: 157 = 151 decoded letters
  (149 valid pairs, two of them "ll") + 6 "?" fillers. The prereg text said "n = 304 letters" (cipher letters): an ambiguity of
  wording by the contributor. The frozen command decides: NOT VALIDATED. The sheet is too short for the 0912 rule; the signal on a
  fresh portion is strong (0.911 against 0.509), but no validation is claimed.
The lexicon (es.json.gz, sha256 0c49f0d4...68df) and measure_0912.py / measure2.py are the contributor's (PR #1654 folder); hashes in PREREG-F2.md.
