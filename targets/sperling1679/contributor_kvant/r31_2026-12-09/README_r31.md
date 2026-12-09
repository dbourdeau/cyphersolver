# Round 31 Follow-up — `targets/sperling1679` (Issue #1569, System 3)

**Contributor:** Viktor Kvant (`@Precatio`, ORCID 0009-0005-3886-6007, *Tydverk*)

## Fixed Key Provenance & Bare-Only Code Evidence
- **`key_sperling1679_v3.tsv`:** Fixes the Round 29 export bug where provenance checked `sperling3_em_key.json` incorrectly. Now directly cross-checked against all four glossed transcription files (`sperling3_glossed_A/B.tsv`, `sperling3_glossed2_A/B.tsv`):
  - **216** codes directly witnessed on glossed lines (`glossed_10leaves`, with exact leaf IDs and counts),
  - **8** codes occurring on unglossed sibling leaf `00106R` (`unglossed_sibling_plus_alpha`),
  - **1** literal numeral (`6=6`),
  - **32** bare-only codes (`bare_alphabetical_plus_context`).
- **`bare_only_codes_evidence.tsv`:** Lists every non-glossed code used in the 6 bare readings (41 rows total: 32 bare-only + 8 `00106R` + numeral `6`) with exact previous & next glossed neighbors, alphabetical bracket check, occurrence count, and every bare word/line where it appears.
