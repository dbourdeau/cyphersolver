# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. Compare 479su with the 13 June notice. The next two groups differ and the May text has a distinct second line before the medical heading. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10219 | [1914-05-09](https://gallica.bnf.fr/ark:/12148/bpt6k75373650) | t639r8 | [192](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_192.parquet) | 5060 | 184998:185089 | bc8d795bb7cfa3e325417e510413747d493bcda893b3bc84b96aeb9484335dd1 | Two lines ending m3ud86d. Check the euro sign and punctuation in the opening groups and the slash after 4um. |
