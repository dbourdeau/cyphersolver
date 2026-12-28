# Count Miklos Bercsenyi to Istvan Ebeczky, Konyuska, 24 January 1711 (catalogue 13091)

Status: read in part (a continuous reading; the preset test was failed, see Measure)

Source: Archivum Rakoczianum, Bercsenyi's letters, last volume (ed. Thaly), pp. 442-443 (Internet Archive, szkesigrfber00bercuoft, images n459-n460). 271 groups (207 + 64), checked on the page images. No key is printed: Thaly writes that several keys were tried in vain and the true one is not known.

## Reading

See `reading.md` (Hungarian, spelling normalised) and `translation.md`. All 46 words make sense; no sign is open. 44 of 46 follow from the key (95.7%); Kgl[m] and ke[d]vetlenséggel have a corrected letter and count as holes. 46 signs, one value each (83 = i/j), except two probable slips: 57 for 51 ("Kglm") and 51 for 41 ("kedvetlenseggel"). Ten values rest on a single occurrence (11, 19, 28, 29, 32, 38, 71, 112, 202, 303). "nyughatatlankodnek" replaces the hunt draft's "alkalmatlankodnek".

## Measure (CRITERION.md, hashed before, one pass)

The solver's key was learned on passage 1 (207 groups); portion B is passage 2, 64 groups.

- Measure 1: 43/64 = 0.672; best of 200 permuted keys 0.250. FAILED (threshold 0.85).
- Measure 2 (words of the volume): 0.219; best control 0.141. Passed.
- Exploratory, after the measure (EXPLORATORY.json): key completed by reading passage 1 alone: 54/64 = 0.844 (control 0.203), still under 0.85; 54/55 on signs already seen. Nine groups of passage 2 use a sign absent from passage 1.
- So "read in part" by the rule, although the text is complete.

## Deviations (DEVIATIONS.md)

Two solver runs gave degenerate keys (OCR corpus; then a score without a letter-frequency term); the solver was corrected before any measurement on portion B. The three keys are kept (keyA.tsv, keyA2.tsv, keyA3.tsv) with their hashes.

## Prior work

The hunt of Daniel Bourdeau of 23 December 2026 (`research/hunt_2026-12-23/print_runs2/held.json`) had already found the key and noted a draft reading; it is credited, and this is not a first break. No target folder and no pull request were found. No web search was made here.

## Remaining gaps

- A Hungarian reader should check the text; no second reader yet.
- Not tried: the key on other Bercsenyi letters of 1711.

## Escalation

Other letters of Bercsenyi of 1711 were not searched. The original was not seen.

## Files

Hashed (FREEZE-*.sha256): CRITERION.md, transcription.txt, keyA.tsv, keyA2.tsv, keyA3.tsv, DEVIATIONS.md, R.txt. `A.txt`: portion A's groups; `key.tsv`: final key; `decryption.txt`: its mechanical application.
