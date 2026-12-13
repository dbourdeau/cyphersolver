# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 131](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_131.parquet). All 3 notices remain open. Spellings and notice boundaries require checking against the page. Exclude the 27 March 1902 Lotte passage (bpt6k7626647r). Its opening, line order and closing match the 28 March selection #9825 despite OCR differences. Do not count a second print as a second message. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9836 | [1900-11-02](https://gallica.bnf.fr/ark:/12148/bpt6k76233130) | 8. M. E. | 934 | 227226:227331 | d07002e501510cf5e75e00f0563bf4e3c3dd71808bea14a557e79953ae33ee17 | Two long groups surround the pair uf fu, followed by French abbreviations before the 62 notice. Verify whether the opening digit is a letter. |
| 9837 | [1902-06-20](https://gallica.bnf.fr/ark:/12148/bpt6k7626732n) | D. U. 18 | 1691 | 245828:246051 | a82455108785b524962822e896fb3b748a1e50d1fcf7b0bffd6cbdecbbff596b | Two lines beginning with 18. The second includes dibrvf kpvs and ends with gj bjnf. The punctuation and capitalization are damaged. |
| 9838 | [1901-10-20](https://gallica.bnf.fr/ark:/12148/bpt6k7624226k) | A. L., 20 | 7018 | 230374:230758 | 99e2da07dcc29c70c81a7233e33a88d17979317bbf2d6740af654c8c51d603e3 | Five lines with many short groups separated by stops. The closing B. precedes a separate M. P. 20 message. The text differs from November 1900 under similar initials. |
