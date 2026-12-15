# Frostbyrne statistical audit of 45 key-recovery claims, 7 Dec 2026

Issue: https://github.com/dbourdeau/cyphersolver/issues/1444 (follow-up comment of the same day). Audit repository:
https://github.com/Frostbyrne/cipher-claim-audit, table at https://frostbyrne.github.io/cipher-claim-audit/ . Credit:
Frostbyrne / cipher-claim-audit; the extraction, statistics and write-up were done by an AI agent (Claude) working in that account.

## What was audited

All 45 rows of "Key recovered from ciphertext-only" marked complete in `results.json`. For each target the audit took the
token sequence and claimed key from our own data files (source paths are in each `targets/<t>.json` of the audit
repository) and ran two tests. T1: the claimed decryption is scored with an order-4 character language model and compared
with the best score a hill-climber reaches by re-assigning the same key values to the token types on 40 shuffled token
orders (z-score). T3: a blind homophonic annealing solver run without our key, reporting position agreement (letter keys
only). Validated by the auditor on synthetic data (genuine key z = +37.9, 100% blind agreement; fake claim z = -12.7, 10%).

## Result

Of 45 rows: 33 auditable, 8 not auditable from the repository files, 4 out of scope (ferdinand3 and three Chinese
telegram sets).

- 21 of 33 auditable claims confirmed (z >= 5 and the claim beats all 40 shuffled optima), after the follow-up that mixed a
  period Spanish language model into the null (gonzaga1542 z +0.5 to +7.2, segura1596 z +4.8 to +6.8).
- 5 re-solved blind with 90-99% agreement: alfonso1576, becker1865, delcarretto1576, lopehurtado1520, siena25.
- 12 inconclusive (not refuted): short or syllabic keys read with modern-spelling models, and word-valued nomenclator keys
  for which the shuffle null is ill-posed.
- 8 not auditable (no sign-level transcription or key in the repository, mismatched labels, no target folder, or a
  non-Latin or Vigenere cipher outside the test).
- 0 contradicted.

We have not re-run the auditor's scripts or checked his numbers; the figures above are his, as posted.

## Extraction notes and what we did

| Target | Auditor's note | Action |
|---|---|---|
| senisteros1605 | `{G}` is l in the key table but t in `decoded_A.txt` | Real inconsistency in our files. `decoded_A.txt` printed `{G}` as t throughout. The sign is read as l in the standalone lo, los and as t inside words (tiempos, todos, Doctor); one word left unresolved. `decoded_A.txt`, `NOTES.md`, `key.md` and the page corrected; the split is from context, not checked on the images. |
| taulet1866 | 12 = y and 78 = u come from `key_derived_n94.tsv`, which our notes call untested | Already stated on the page and in NOTES (derived after the measure, untested); wording kept, page re-reviewed. |
| soglia1848 | `key.json` and the decode script disagree on 44 (et/e) and 8247 | Real inconsistency, and wider than noted: `decode.py` carried its own table (44 = e, plus 60 = il, 8429 = Padre and the ten context code readings), `key.json` had 44 = et and 8247 = [dispaccio], a withdrawn guess. 44 occurs once, in *commetteva*: et gives the reading's spelling, e gave *commeteva*, corrected without a mark; et adopted (grade I). 8247 is *foglio* (context). `key.json` (firm values) and new `key_context.json` (context readings) are now the one source that `decode.py` reads; the two decoder outputs regenerated, NOTES, profile and page corrected (10 Dec 2026). |
| gonzaga1542 | the doubling sign `s` has no single key value | By design, not an inconsistency: the files agree that `s` is one sign for ss, ll, rr and ñ, the word supplying which. Of its 13 uses, 10 admit one consonant only, 2 choose between ss and ll by the syntax (*dessa*, *della*), 1 is the doubtful *[?allí]*. Stated in `key.tsv`, `doubtful_places.md`, NOTES and the page (10 Dec 2026); no count changes. |

No `results.json` row was changed: the audit confirms or leaves inconclusive, it contradicts nothing.
