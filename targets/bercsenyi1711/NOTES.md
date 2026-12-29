# Count Miklos Bercsenyi to Istvan Ebeczky, Konyuska, 24 January 1711 (catalogue 13091)

Status: read in part, open avenues (44 of 46 words follow from the key, 95.7%; a continuous reading; the preset test was failed, see Measure)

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

The hunt of Daniel Bourdeau of 23 December 2026 (`research/hunt_2026-12-23/print_runs2/held.json`) had already found the key and noted a draft reading; it is credited, and this is not a first break. No target folder and no pull request were found. The contributor made no web search. On 28 December 2026 the maintainers' review made two (Bercsenyi, Ebeczky, 1711, cipher, key, Archivum Rakoczianum): no decipherment of this letter and no key for it came up in the results. The result pages were not opened.

## Remaining gaps

- Whole text: no reader of eighteenth-century Hungarian has checked it - blocker: workable; ten key values rest on one occurrence each.
- Kgl[m] and ke[d]vetlenseggel: one number wrong in each (57 for 51, 51 for 41) - blocker: needs-physical-access; the print has these numbers, so only the original letter can show whether the slip is the writer's or the editor's. Its shelfmark is not known here.
- The key sheet for Ebeczky, MNL OL G 15, Caps. C, Fasc. 43, fol. 69 - blocker: workable; see Escalation, known-keys. Whether it is the DECODE sheet R629 is not settled.

## Escalation

Done by an AI agent for the maintainers on 28 December 2026. The original was not seen.

- [x] siblings: no second letter in this cipher found. Looked at: (1) the whole OCR text of the volume (Internet Archive, szkesigrfber00bercuoft): lines with eight or more numbers occur in only one other letter, Bercsenyi to Janos Papai, Homonna, 8 February 1710 (pp. 177-179). It is in another cipher, a syllabic one, already deciphered by Thaly with a key from Vorosvar; (2) the 825 cipher search hits of MNL OL G 15 stored in `research/sweep_2026-11-11_southeast/mnl_g15_cipher_hits.json`: Ebeczky is named in two, the key sheet below and a letter from Karolyi of 20 April 1711, where the number is only an old "No. 3" on the outside. For Bercsenyi in 1711 they have one letter, from Rakoczi, 29 January, noted as deciphered in part and as printed in AR I/III, pp. 555-558; it was not opened. His letters to Rakoczi of 1710 in these records are noted as deciphered by Thaly; (3) `catalogue.json` and `research/leads.json`: no other letter to or from Ebeczky. Not looked at: the other volumes of the edition, and the archive itself.
- [x] clear-pages: the clear text before and after both passages (pp. 442-443) carries no decipherment, and Thaly's note says that none was found.
- [x] known-keys: the 89 key transcriptions with at least 20 numbers in `targets/bay1706/keys/` (77 DECODE records from R549 to R646, mostly Rakoczi's keys in G 15, Caps. C, Fasc. 43-44) were compared with `key.tsv`. None fits: the best, R631, agrees on 3 of the 46 signs. MNL describes Fasc. 43, fol. 69 as the key for letters with Daniel Esterhazy, Lymprecht, Ebeczky, Andrassy and Szent-Ivany (about 1710). DECODE's record named Fasc. 43, 69 (R629) is a syllabic table with another heading; it shares 34 numbers with our key and agrees on none. Either the leaves are numbered differently or Bercsenyi used another key. The image was not opened.
- [x] print: Archivum Rakoczianum is the edition of this letter; Thaly prints no key and says that several were tried in vain. Two web searches: see Prior work.
- [x] key-rebuild: the key was completed from the first passage and then from both; every one of the 46 signs has a value.
- [x] retry: a new annealing run from scratch on all 271 numbers (`docs/_validate.py`, 28 December 2026) scored below this key, and so did random and shuffled controls; see Validation.

## Transcription doubts

All 271 numbers were compared with the page images again on 28 December 2026 (AI agent): no difference.

- 57 (first passage, line A7, in "Kglm") - read: m, for 51; checked: image, decode; the print has 57, which is z in its other three places; 51 is m.
- 51 (first passage, line A12, in "kedvetlenseggel") - read: d, for 41; checked: image, decode; the print has 51, which is m in its other five places; d gives a word.

## Validation

`docs/_validate.py` (language model hu-modern; input: the 271 numbers of transcription.txt with the values of key.tsv), 28 December 2026, score per letter: this key -2.622; random keys -5.168 at best; keys refitted to shuffled numbers -3.325 at best; the annealer's own best -2.925. Verdict: pass. This was run after the reading was known. It does not replace the preset test, which failed.

## Files

Hashed (FREEZE-*.sha256): CRITERION.md, transcription.txt, keyA.tsv, keyA2.tsv, keyA3.tsv, DEVIATIONS.md, R.txt. `A.txt`: portion A's groups; `key.tsv`: final key; `decryption.txt`: its mechanical application.
