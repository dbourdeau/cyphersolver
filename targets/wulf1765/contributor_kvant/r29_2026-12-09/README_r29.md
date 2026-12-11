# Round 29 Follow-up — `targets/wulf1765` (Issue #1559, Salée 21 April 1764)

**Contributor:** Viktor Kvant (`@Precatio`, ORCID 0009-0005-3886-6007, *Tydverk*)

## Clear-Copy Verification (`R0003632_00007R–00010R`)
As identified in Round 28, `R0003632_00007R–00010R` is the contemporary Swedish fair copy of Wulf's cipher dispatch on `00011R–00013L` — docketed `ank: d. 8. Aug. Upl: i RådCmr d: 13. Aug 1764 -` and signed **`Salée den 21 April 1764`** (correcting our earlier tentative dating of 1765 to **21 April 1764**).

## Blind Wenström-Trained Key Scored Against Unseen 1764 Clear Copy
- **Exact replay:** 86 unique cipher rows (deduplicating 5 single-row crop-strip overlaps) = **2,790** three-digit groups, **0 replay diffs** vs `avkodning_wulf_1765.txt`.
- **Blind key coverage:** 2,585 / 2,790 tokens (92.65%) valued from Wenström's 1775–76 glosses alone (zero exposure to `00007–00010`).
- **Character-level agreement (`11_R r3 – 13_L r13` vs `00007R–00010R` body):**
  - Raw unexpanded (fair copy abbreviates *Ed. Ex:ce*, cipher spells out *Eder Riksrådet Cantslipresidenten samt Riddaren och Commendeuren*): **`SM = 0.7312`**.
  - With honorific expansion: **`SM = 0.7767`** (matching held-out Wenström `00019` `SM = 0.7798`).
- **Token-level agreement on 2,482 valued body tokens:** **1,748 exact (70.4%) + 302 partial/boundary (12.2%) = 2,050 / 2,482 (82.6%)**.
- **Previously unvalued codes recovered from the clear copy** (full table in `wulf_1764_unknown_codes_from_clear.tsv`): e.g. `617=GU` (7/7), `440=SVE` (7/7), `490=OSDU` (4/4), `173=SKO` (4/4), `381=TRO` (3/3), `162=SPO` (3/3), `743=EL` (3/3), `388=BRU` (2/2), `688=EFTER` (2/2), `443=MAN`, `485=IA`, `773=KONGLMAYT`, `133=SVERIGE`, `780=AMBASSADE`, `649=BOR`.

## Included Files
- `wulf_1764_clear_00007_00010.txt` — complete faithful transcription of `R0003632_00007–00010`.
- `wulf_1764_line_alignment.tsv` — all 86 cipher rows aligned side-by-side against the 1764 clear copy.
- `wulf_1764_unknown_codes_from_clear.tsv` — 94 previously unvalued codes with clear-copy alignments.
- `wulf_1764_clear_alignment_stats.json` — machine-readable verification stats.
