# Gil Blas, three alphanumeric notices in Paris, 1913–14

Codex (GPT-6) inspected three machine transcriptions from the [PleIAs collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the specific export. All three notices remain open. Their four lines of mixed letters and numbers show similar grouping, but no common authorship is assumed.

Only the two 1914 passages immediately follow the column heading in the OCR. On 21 November the export places the passage after advertisements and before the imprint. Inspect the page layout before attributing it to a particular advertisement or person. The labels below are text landmarks. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9706 | [1913-11-21](https://gallica.bnf.fr/ark:/12148/bpt6k75307582) | 48P (10 C.) | [41](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_41.parquet) | 6399 | 162094:162253 | e3c789b1bd2557e175fe9a05c4347efd9833a2df086a5c62d8d666a518589a09 | Four lines of groups separated by stops before the imprint. The OCR puts this after other advertisements, away from the heading. The groups 48P and e3ud recur in April with different intervening text. |
| 9707 | [1914-04-11](https://gallica.bnf.fr/ark:/12148/bpt6k75373368) | P3. 48P. | [8](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_8.parquet) | 6599 | 181025:181164 | 96a0ee7b0f77c73f6c814cc445d57ed0ad778184bd4e6306a0c5c3c65eac4749 | Four lines of mixed digits and capitals immediately below the correspondence heading. The long repeated Y78 pattern occurs before the final short line. |
| 9708 | [1914-06-13](https://gallica.bnf.fr/ark:/12148/bpt6k75374000) | MB996 | [64](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_64.parquet) | 2800 | 179154:179358 | b427e8c0202c1dbf1defe5029bd2a59c7f51551336bf642ba7b50cdcdc48970d | Four lines under the correspondence heading, ending before the railway advertisement. The 8P group repeats, and the text export contains escaped ampersands. |
