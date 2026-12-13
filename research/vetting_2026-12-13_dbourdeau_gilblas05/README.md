# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The groups between the November and January dates include a pair ending in 3u9. A [same-issue clipping](https://commons.wikimedia.org/wiki/File:Extrait-Gil-Blas-04-12-1913.jpg) concerns theatre fashion and does not reproduce this notice. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9756 | [1913-12-04](https://gallica.bnf.fr/ark:/12148/bpt6k7530771x) | 23 e3 | [86](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_86.parquet) | 2037 | 176111:176293 | e0cb42f92594f398b793464fb943e8154ab01643eb699a45ca3014df44c8fc30 | Four lines end before a rule and the DIVERS section. The first two lines contain repeated 2 groups. Check the escaped ampersand and the case of cS66. |
