# Work log

- 2026-12-28 Checked claims: no issue or pull request names 10629. No claim posted (held for the account owner's approval).
- 2026-12-28 Prior art: two web searches on the groups, code search in the project: no reading.
- 2026-12-28 Archive site is behind a bot check; not bypassed. Used the Wayback copy. Range requests failed (404); took the PDF as one stream.
- 2026-12-28 Transcribed reports 107, 108, 109 from the page images. 108 has one line twice; without it 85 groups, as in its header.
- 2026-12-28 Tried the standard Chinese telegraph code: no sense, several codes unassigned. Ruled out.
- 2026-12-28 Digit statistics: the middle pair takes ten values only (index of coincidence 9.4 against 1.0 for chance).
- 2026-12-28 Looked for key material in the neighbouring volumes: glossed sheets in the same kind of code, June-July 1920 (654/2) and January-February
  1920 (654/1). Worked out the block/page/column design from them; the two periods share one book.
- 2026-12-28 Neither period's labels read the target. Wrote a solver for the labels. Target: one key at 124.1, next 62.5.
- 2026-12-28 Six shuffled targets: 1.0 and below.
- 2026-12-28 Control F43 passed. Control F47 FAILED, twice (second time with 120 restarts of 600,000 steps): its true key scored below a wrong one.
- 2026-12-28 Glossed sheets of September 1920 and January 1921 (654/1 pp. 33-38, 52-57): same book, new labels. 62 new entries.
- 2026-12-28 Read a 274-group order of 2 January 1920 (654/4 pp. 89-90) and the July messages 6983, 6987, 6988: corrected several bureau glosses
  (185 "вы", not "выез"; 151 "во", not "ву"; 644 "полн", not "пач").
- 2026-12-28 Reran with the larger book: same key for the target; F43 and F47 pass; a text enciphered here with 21% damaged groups passes.
- 2026-12-28 Rewrote the scripts for this folder and ran them all again from the folder: same results (`search/README.md`).
- 2026-12-28 Repaired one-digit errors where the page table or the parallel report allows it (`repairs.tsv`). Result 76% of 165 groups: partial.
- 2026-12-28 Entry 773 = "сп" found through catalogue 6992; this closes "представител- инсп[ра]дио" in both reports.
- 2026-12-28 Tried and failed: the first two groups; the signature. Web search for a staff at Millerovo: nothing.
- 2026-12-28 Second pass on the book with more glossed sheets: two September page labels were swapped; corrected, about 60 entries changed or added.
  All decodes and controls run again. Target 82% of 165 groups with repairs (was 76%).
- 2026-12-31 After the maintainer's review of pull request #4619: status set to "decoded, not read" (repairs are holes, most sentences have holes),
  profile.json, blockers and Escalation added. No reading was changed.
- 2026-12-31 After the second review of pull request #4619: the strict count of the other two folders is used here too (`decode.py`, last count):
  102 of 165 groups instead of 112. No reading was changed.
