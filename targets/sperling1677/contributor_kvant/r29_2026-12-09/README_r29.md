# Round 29 Follow-up — `targets/sperling1677` (Issue #1567, System 2A)

**Contributor:** Viktor Kvant (`@Precatio`, ORCID 0009-0005-3886-6007, *Tydverk*)

## Included Files
- **Word-per-row marked reading TSVs** (100% exact token-sequence replay against `sys2a_sperling_1677_78.md`; every departure/slip/guess explicitly marked `hole` or `probable`):
  - `reading_5665.tsv` — 1,030 tokens -> 204 cipher words: **192 sure (94.1%)**, 4 probable (`[?Landskrona]` x2, `[?Christianstad]`, `[?datum]`/`14`), 8 scribal-slip holes (`nåde{+l}igen`, `Ho{+l}sten`, `yp{+p}as` [`ypfas`, now explicitly marked], `snapha{+n}arne`, `samman{+k}omsten`, `{+h}wilke`, `säkerhete{+n}`, `forde{+r}liga{+s}t`).
  - `reading_5666.tsv` — 40 tokens (`00349R`: 6 opening nulls + 34 letters) -> **8 / 8 sure (100.0%)**.
  - `reading_5666_doublet_00351R.tsv` — 39 tokens (verbatim doublet `00351R`; 1 letter `106=i` trimmed at right paper edge, intact on `00349R`).
  - `reading_5704.tsv` — 135 tokens -> 31 cipher words: **28 sure (90.3%)**, 3 writer-slip holes (`{+d}es` [`97`], `{+f}iendens` [`94`], `giö{+r}a` [`78` struck through]).
  - **Folder total (unique passages):** **228 / 243 sure (93.8%)** — agrees exactly with Round 28 recount.
- **Glossed-leaf & bare transcriptions** (missing from Zenodo v1):
  - `sperling2_glossed_A.tsv`, `sperling2_glossed_B.tsv` (glossed sheets `00028R`, `00354L` for System 2A, plus `00019L`, `00020R` for System 2B).
  - `sperling2_bare_A.tsv`, `sperling2_bare_B.tsv`, `sperling2_bare_D.tsv` (independent dual blind reads + adjudicated gold).
