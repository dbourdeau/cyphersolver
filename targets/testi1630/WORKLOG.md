## 2026-12-13 · Ottonelli · minimumnz with OpenAI Codex GPT-6

Revisited earlier minimumnz model transcriptions and trials. Checked the Estense images against the recorded copies, compared oval forms and checked the date against the docket. Rebuilt the [alignment and tests](ottonelli/README.md). Only the two numerical letters are in scope. Language scoring was retrospective.

Searches by shelfmark, correspondents, dates and phrases, including indexed Tomokiyo and DECODE material, found no matching published decipherment. Coverage is incomplete. The earlier Doglio comparison concerns other letters. A useful next comparison would be outgoing minutes for 15 and 23 May in the [Naples correspondence](https://asmo.cultura.gov.it/fileadmin/risorse/strumenti_di_corredo/ASE_Cancelleria_ambasciatori_napoli.pdf#page=41), busta 24, fasc. 1. Their survival and contents are unverified.
- 2026-12-13 — minimumnz with OpenAI Codex GPT-6. Separated the three key methods and count bases, recommended an Ottonelli split for maintainer decision and shortened the 1642 translation for #2036.


## 2026-12-19 · catalogue 1567 · Kimi Code (Kimi)

- 2026-12-19 — Posted soft claim as upstream issue #2818; reviewed CONTRIBUTING, README conventions, target NOTES, WORKLOG, profile, and shared language-model guidance.
- 2026-12-19 — Created isolated `catalogue-1567` worktree from current upstream/main; `pytest -q tests` passed (179 tests, 1309 subtests). A repository-wide pytest collection was abandoned because unrelated standalone research scripts require their own arguments and local data.
- 2026-12-19 — Opened the Lodovico manifest for cc. 13-15 and all six page scans; confirmed cipher continues on c. 13r, c. 13v and c. 14r, with a later clear rendering on c. 15r-15v.
- 2026-12-19 — Opened Doglio vol. 1 no. 210 in the Internet Archive OCR (SHA-256 157a93f4e6a649351d737057fc71b35d394c14bb9930f23b918a855184d72f56); it prints the whole letter and confirms the clear name *Ferro*.
- 2026-12-19 — Downloaded native-resolution IIIF strips for cc. 13r, 13v and 14r; images kept locally, not committed.
- 2026-12-19 — Trained a page-specific shape reader on the existing eight c. 13r lines. Its raw output was too error-prone to serve as a reading, so it was used only as an alignment aid.
- 2026-12-19 — Mapped clear/cipher row boundaries. Corrected two failed automated row assignments: the short c. 14r row completing *Marchese* and the final *occorrenze* row had initially been omitted.
- 2026-12-19 — Found that Doglio no. 210 omits “ma che del Papa, la cui poco amorevole volontà intanto e così occasioni si palesano,” although the passage is present in both the cipher and c. 15v; switched that section to the manuscript and c. 15 as witnesses.
- 2026-12-19 — Completed a plaintext-assisted transcription of all 57 cipher-bearing rows (1952 sign positions), retaining manuscript forms including *aplicano*, *erretto*, *fortificazianno*, and *inauertenza*.
- 2026-12-19 — `python scripts/build_cc13_14.py` regenerated the full transcription and literal decode; `python scripts/check_decryption.py .` reported 192 lines compared across the target and zero differences, including all 57 full-letter rows.
- 2026-12-19 — Wrote the full Italian reading and English translation. Measured 374/377 cipher words read (99.2%), with three marked repairs: `esi[to]`, `fi[ng]iunto`, `fortificazi[oni]`.
- 2026-12-19 — Extended the Doglio comparison to the full decode: 1766/1838 normalized letters in order (0.961), best other-letter control 0.166 (no. 209). This is a witness comparison, not an independent key test.
- 2026-12-19 — Independent review flagged that the first delivered sign file was reverse-encoded from plaintext and that six letters had been silently restored in the reading. Withdrew that sign-generation method and corrected *delle esibizioni*, *digeriti*, *cattivi*, *pronte le*, *combattenti*, and *questi stati* on the manuscript rows.
- 2026-12-19 — Recreated and preserved the independent shape-first observation (`observed_cc13-14_shape_pass.json`). The revised builder aligns it with c. 15 and Doglio and logs 477 substitutions, 44 insertions and 132 rejected components, alongside 1,142 agreements.
- 2026-12-19 — Inspected all 609 boxed non-matches on nine crop sheets and all 44 insertions on 21 row strips. The final sign transcription is the corrected observation, with `retranscription_log_cc13-14.tsv` as its audit trail.
- 2026-12-19 — Corrected provenance: `prior_solution.used` is true for the December completion, and `outcome.parts` classifies cc. 13r-14r separately as `read from existing decipherment`. Updated the full decode to 1952 sign positions and the Doglio comparison to 1766/1838 (0.961), control 0.166.
- 2026-12-19 — Independent re-review found no unmarked editorial departures and confirmed the observation/log pipeline and counts. It recorded a grade-A sentence-level reading review in `profile.json`, with the Pope clause explicitly doubtful. Working JPEGs were excluded from the deliverable.
- 2026-12-19 — Forni: opened c. 53, 54 and 72 on native IIIF crops. Verified the four c. 72r corrections. c. 53r `diuete` and final H remain unresolved; c. 54r `dimorato` proposed as {dimostrato} (omitted s), probable only; Curequi/qurequi attested in cipher and period clear text but unidentified.
- 2026-12-19 — Searched Forni/Cioli/Curequi variants, Modena inventories and shelfmarks for external copies. No match and no identification for `Curequi` or H.
- 2026-12-19 — Ottonelli: checked full surrounding clear prose and native digit crops. Confirmed literal `600` + `fani`; proposed {600 fanti} only as a contextual possibility, not a secure key expansion or troop-number inference. `176` and the functions of `37` remain open.
- 2026-12-19 — Naples inventory download failed at the host. Checked Capasso's account of Ottonelli in Naples and the abstract of Turchi's study of Modena's 1647 turn to France; neither identifies `176` or the payment.
- 2026-12-19 — Continuation review: restored the 17 November blind-review count unchanged; recorded the {dimostrato} update separately as the current editorial count (129/130 including probable). Normalized the uncertain name as Curequi/qurequi.
