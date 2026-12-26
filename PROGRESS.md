# Counting homepage results

The site workflow runs `python -X utf8 docs/_build_stats.py` on pushes to main and every six hours. Run the same command locally. Each rebuild produces four reports.

* [Key reconciliation](docs/recovery-audit.csv) follows the recovery rows of results.json in ledger order. Key IDs and states correspond in the same order. Sum the three added columns to count each identity once. A shared key is credited on its first appearance, using the strongest documented extent across all appearances. Row numbers are for navigation and can move.
* [Message audit](docs/message-audit.csv) lists one row per counted message, including all mapped source documents.
* [Profile audit](docs/profile-audit.csv) includes excluded documents, zero-credit profiles and reviewed companions. Sum complete_added and partial_added. A shared identity gets credit on its first row only. The standalone folios have no profile in the ledger and appear at the end.
* [Progress data](docs/progress.json) contains all IDs, classifications and profile links for the homepage. The held counts mix profile and document checks. Never add the three headline metrics.

## Three units, three totals

| Unit | What it is | Where it is shown |
| --- | --- | --- |
| Entry | One row of results.json | Homepage chart, README table, progress chart on contributors.html |
| Write-up | One page listed on writeups.html | Glossary, "Browse the write-ups", collections |
| Solve | One key recovered from ciphertext alone, with text read | Homepage headline |

Name the unit wherever a total is shown. [docs/_counts.py](docs/_counts.py) counts the entries for every page and says how much of each was read. That comes from the profile, not from the wording of the Extent cell. The cell decides only when the profile cannot: a target with several entries, a target classed "already solved", or a target with no profile.

The homepage states how the ciphertext-only entries become solves: entries, minus those whose text does not read, minus those where part of the key came from another source. Run `python docs/_counts.py` to print the totals and any disagreement. The CI gate fails when an entry and its profile give different methods or extents, or when a mixed ciphertext-only entry has no ruling. The rebuild workflow runs the same script after each build and fails when two pages show different totals. An entry held on purpose under another method goes in `HELD` in that file, with the reason.

## Key identities

A key is a reconstructed mapping or independently specified component. Two recovered transposition orders in a double transposition count twice, even when used together. Copies, corrections, extensions and independent rediscoveries of the same mapping count once. An alphabet and its accompanying nomenclator normally form one key. The number of files is not a key count.

The ledger identifies the three recovery methods. A profile normally contributes one key with its outcome.key status. An applied key alone never qualifies. [Reviewed exceptions](docs/_progress_rules.json) split multiple recoveries and link repeated keys across profiles. The manuscript folios and nested Mondoucet profile are linked by write-up in [the reconciler](docs/_reconciliation.py). Profile identity is a working assumption where the archive has no shared identifier. The figures are estimates of historical identities.

The project includes credited contributor solutions. For the 43 George Lasry reports without outcome.key status, consult the Key and Ciphertext fields in each target's lasry/report/report.json. Explicit gaps or uncertain mappings support partial recovery. Full coverage with all values documented supports complete recovery. An incomplete reading alone cannot establish that a key is partial. The [individual review of 23 ambiguous cases](KEY_REVIEW.md) uses the original PDF tables, captions and supporting repository notes. Seven remain unclassified and count once each in the overall key total. A key listed as unknown in a profile without supporting evidence stays outside the total.

## Messages and solutions

The report covers key recovery and application cases in the published results. Individual document status is the default. Linked readings for the individual document or a single-document profile can supply a missing status. The [schema](profile.schema.json) defaults an omitted text state to read. Conflicting positive extents count as partial. When the only assessment is decoded, not read, exclude both complete and partial claims. An individual reading takes precedence over an unsuccessful group attempt. Explicitly reviewed exceptions can document a later success even when the profile summary has not caught up. Pure transcriptions of earlier solutions, clear controls and unsuccessful attempts do not count as new decipherments.

Split a group only with evidence for individual messages. Use the reading headings, numbered telegrams, dates and archival references. Merge copies and fragments. For separate parts of one message use the overall reading, and for duplicate witnesses take the best documented extent. In the absence of finer evidence a group score may be inherited. Recounts from word tables use 95% certain words or at most two holes under 40 words. Estimates from marked Chinese readings use the characters and uncertainty marks as an approximation. A page, folio or file by itself cannot prove that it is an additional letter. Unresolved collections may still be represented by one document.

Ciphertext-only solves use one successful recovery from encrypted text alone per profile plus individually reviewed exceptions. A profile that mixes methods needs a ruling in the exception file: count it when the key itself came from the ciphertext and the other parts only applied or extended it. The overall reading in outcome.class determines the extent independently of key status. An independent re-solve is eligible. Applying a known key and verifying a prior solution do not qualify.

## Scope of the 800-profile reconciliation

At the initial review, the 800 ledger profiles contained 2,295 document records. Three companion rows cover linked readings missing from document lists. Five manuscript entries come directly from the results ledger. The live CSVs above reflect later changes.

The audit compares document IDs, linked readings and statuses across the entire ledger. We checked suspected bundles and copies against dates, routes, archival references, numbered sections and reading notes. The unit is a distinct enciphered text. A separately sent, numbered telegram can continue the topic of the previous one. Repeated transmissions of the same telegram count once. A document with a single enciphered phrase can qualify. The total also includes non-correspondence such as manuscript texts.

* The Rosamonde 1915 files contain a January telegram and fifteen later telegrams. The May 1916 file has only a mechanical decode.
* The two Bongars letters of 26 January 1597 are independent. Dörffler images 303 and 304 are pages of one dispatch.
* SWET numbers 604 and 684 use the same message IDs across language profiles.
* Boundaries remain uncertain in some collections. Schoning sheets 175–176 remain together pending confirmation of the February letter. Vienna 1134's partially read charm collection counts once. Estimates in the exception file include inherited group scores and marked-word or token counts.

## Maintaining exceptions

Record the evidence in reason or source. Keep stable IDs and change the records instead of editing a headline number.

* `messages` maps a source document to IDs sharing its extent. An empty list excludes the document. Identical IDs merge copies.
* `items` replaces an aggregate document with individual IDs and complete or partial statuses. The reserved `@companion` entry covers separately documented readings absent from the document list. Update splits after adding new items to an existing bundle. Automatic rebuilds cannot infer new physical boundaries from prose.
* `keys` and `solutions` replace the default lists of IDs. Give the reason for a `solutions` ruling in `solution_reason`. An empty list rules a case out. `solution_extents` gives the extent of the ciphertext-only part of a split target. `key_state` supplies missing evidence, `key_extents` separates different key statuses, and `row_keys` maps a distinctive ledger title substring to its subset of keys.
* Review the CSVs for new unresolved rows and the JSON for held documents. Run `python -m unittest discover -s tests -p test_progress.py` after edits.
