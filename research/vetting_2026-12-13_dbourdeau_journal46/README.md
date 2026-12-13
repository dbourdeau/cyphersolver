# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 46](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_46.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. The 350 label is also found on 30 June and 26 September 1901. These three texts have different group sequences. A few mixed digits in the 19 July 1900 L.5. notice remain ambiguous and were excluded. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9691 | [1900-06-13](https://gallica.bnf.fr/ark:/12148/bpt6k76253445) | V. 350 | 767 | 297737:297835 | 4ec5b8f811e1c0823bd8d7ac4e03c93b18397cb735d5cd10ad9d3492d7a9bea2 | Two lines alternate very short and longer groups. The first mark before V. looks like a numeral in OCR. Compare the two different 350 messages from 1901. |
| 9692 | [1900-06-13](https://gallica.bnf.fr/ark:/12148/bpt6k76253445) | LOIR | 767 | 297950:298050 | f795be3803c807565fbe811ad899b15209f760fbac0bd74caa0f37b48158c42c | Two lines with a run of single letters and repeated kun. The intervening D. 301 notice separates it from V. 350. |
| 9693 | [1902-06-27](https://gallica.bnf.fr/ark:/12148/bpt6k7626739j) | 6 (rvboe) | 7321 | 225980:226082 | 8bd9ac2014796095b38b1fedaa614611a8359287f17b49ea79f6bf56933d4e18 | An abbreviated French line precedes the sequence beginning rvboe with two isolated x groups. The heading attachment is tentative. |
| 9694 | [1902-06-27](https://gallica.bnf.fr/ark:/12148/bpt6k7626739j) | B.K. | 7321 | 226378:226432 | 69b340fe97566b45322098645c2a5b0e6d11b66572475bf535270652869b20d1 | Two short sequences separated by a stop, with an apostrophe in the second. The text immediately follows the Almiée notice. |
