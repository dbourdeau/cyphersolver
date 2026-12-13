# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 115](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_115.parquet). All 5 notices remain open. Spellings and notice boundaries require checking against the page. The last two November messages are adjacent but have different labels. The 350 fragment at the start of the December column is too damaged for inclusion. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9814 | [1900-12-31](https://gallica.bnf.fr/ark:/12148/bpt6k7623372v) | B. Inceg | 1143 | 217971:218070 | a19f6b3496bd953cd1d0963707d9f28f4733e0200cafe21d074f798e7fc0d428 | Two lines with question marks after Vgpit and bu. Check the punctuation at the very end before the notice numbered 89. |
| 9815 | [1900-11-21](https://gallica.bnf.fr/ark:/12148/bpt6k7623332b) | S. Djx | 5946 | 252787:252992 | 9833cf1f9ac65ac159d5bbc8ad50d3812d1b97e8fc5337bc7117f466e6f91327 | A long passage repeats roch and idx and includes a numeral in dj1. The text differs from the S. notices of October and December. |
| 9816 | [1900-11-21](https://gallica.bnf.fr/ark:/12148/bpt6k7623332b) | No 33 | 5946 | 253520:253567 | 5f9b927b87a06050e471e52b598393def5ea5220274271a5ba284ff97ee985c0 | Four groups with frequent r and g letters before three G initials. Verify whether the following French line is a separate notice. |
| 9817 | [1900-11-21](https://gallica.bnf.fr/ark:/12148/bpt6k7623332b) | A. E. F. T. Q. M. | 5946 | 254361:254442 | 6a2b0b0df7071f8c510318e34a020bde6de8a93088c18a808d2ec6991a785d55 | The first line combines French and two groups ending in y. Keep the four groups after Dy. with this notice. |
| 9818 | [1900-11-21](https://gallica.bnf.fr/ark:/12148/bpt6k7623332b) | 20 A. L. | 5946 | 254444:254543 | abcd6d5f841354bf655ec9839ae1e673bfead15cfc8fd790ab872e38cf2e8cfc | Two lines include the number 8 and adjacent gmspq and rmsp. A later 27 A.L. message shares yxfqb but is shorter and has a different ending. |
