# Gil Blas, 1 May and 4 July 1914

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The May notice shares 68DP39P8 with 17 April and 13 June. The May continuation starts 2. P8UE8 and differs from both. The July closing groups following 5BDPS differ from April. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10151 | [1914-05-01](https://gallica.bnf.fr/ark:/12148/bpt6k7537357f) | 939P8D | [210](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_210.parquet) | 1410 | 169201:169359 | 3074e5b7f6b719b65b17e53f28e9404c8081dc0616ea876e946152d6b9abead1 | Four lines with 939P8D on the first and third lines. Check the joined groups after 3TT3VG8. |
| 10152 | [1914-07-04](https://gallica.bnf.fr/ark:/12148/bpt6k7534319t) | 536UD | [210](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_210.parquet) | 2095 | 169920:170040 | d9d4403fa546bc8defc745a01c99fca1737968f604e9982aefeb734b521a897a | Three lines ending P3UE8. Verify the escaped ampersand and the initial accented character. |
