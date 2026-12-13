# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 25](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_25.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. The two passages of 25 November occur in separate notices. The short mixed letter and digit opening under Marry in the [24 May 1900 issue](https://gallica.bnf.fr/ark:/12148/bpt6k7625324d) was left out pending a facsimile check. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9683 | [1899-11-25](https://gallica.bnf.fr/ark:/12148/bpt6k7622690h) | J.A. 1899 | 5388 | 261875:262049 | e2880b959253599163a146c8df28c5325a477579b8fef907601f230d1f1f1dc4 | Three lines of letter groups include a question ending at Kpvsobm and a final pair of longer groups. |
| 9684 | [1899-11-25](https://gallica.bnf.fr/ark:/12148/bpt6k7622690h) | AB. R. | 5388 | 263663:263759 | 17ec53c342a68cd093488eebca3159bb587b089ad3c158b497106a9def44c549 | A short run of unusual groups follows the clear appeal ending Rien à esp. The break between the two lines needs checking. |
| 9685 | [1900-04-10](https://gallica.bnf.fr/ark:/12148/bpt6k7625280p) | 25 C. | 3329 | 228850:228898 | a4eaedcd2db8ae357d624a02562845374d86ad4ec74b2016db7c1781f9326d46 | Groups separated by stops inside a brief notice, between 25 U. and M. M. E. 66. The text differs from the June notice headed 25 C. |
| 9686 | [1901-06-30](https://gallica.bnf.fr/ark:/12148/bpt6k7628850j) | L. V. 350 | 486 | 191725:191883 | 5c82db038e9d2f6efa898863c2ff4ff2bc313d8f563bce99e826f70d7a359a19 | Three lines mix single letters with longer groups with a common bksb ending. Compare the September 350 notice. Its second initial is transcribed differently. |
