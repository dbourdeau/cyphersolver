# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 64](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_64.parquet). All 5 notices remain open. Spellings and notice boundaries require checking against the page. The two notices of 21 January have separate headings and intervening French text. The R.T. notice ends before the furniture heading. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9701 | [1901-01-11](https://gallica.bnf.fr/ark:/12148/bpt6k76286800) | B. B. B. | 4293 | 224393:224487 | 32a71f88d760df1b4c85e6a5b9c8f89d860bb6c26f3f201d3e2907bba4a80b33 | A triple initial opens two lines. The group upj recurs in each. Check whether the extra B at the break belongs to the body. |
| 9702 | [1901-01-21](https://gallica.bnf.fr/ark:/12148/bpt6k7628690c) | 19. A. L. | 7446 | 219586:219734 | fd19e41e64bbd10c04864db8a9eaa97abc495f0c0a53606f2b65c71e07eb7b1e | Two lines with recurring ow endings. A dollar sign and digits on the second line need checking. Different opening and body from 17 January. |
| 9703 | [1901-01-21](https://gallica.bnf.fr/ark:/12148/bpt6k7628690c) | Cy_m | 7446 | 219971:220060 | 35d91700393981af1abcb0e609f9e4e4ee03701cd8a602daa78078bc7ebf9c6f | Three groups interrupt French text. Two of them occur within the question on the second line. Verify the opening label. |
| 9704 | [1901-12-10](https://gallica.bnf.fr/ark:/12148/bpt6k7624277w) | R.T. | 6080 | 188703:189055 | 56bac332d84127341aab29d17ed4a5332595580ac49ac5f83196f5a5de50060b | A sustained passage of letter groups with punctuation and a dash before Tpohf, just above the furniture sale heading. |
| 9705 | [1902-08-29](https://gallica.bnf.fr/ark:/12148/bpt6k7626058g) | D. 11 | 4259 | 214871:215350 | 4736a3071ff114df29b3fbe7806eaf429a8a225f3c5cbc9ba8c031bdf95ed53e | An extended paragraph with apostrophes and several similar long groups beginning pggj. Distinct from the shorter 27 February 1901 D. 11 notice. |
