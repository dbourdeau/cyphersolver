# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 108](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_108.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. The normalized heprf hits cross word boundaries in English notes about PR files. The seofu substring in the June 1900 registry belongs to a longer group under 25 C. Neither reproduces these messages. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9819 | [1901-02-07](https://gallica.bnf.fr/ark:/12148/bpt6k76287076) | A. E. F. T. Q. M. | 5259 | 207632:207719 | fe375738b67782ec00ef5f0ab9f6dd4454c034cca26ec110073a1ec81793753e | A two-line passage repeats nie. The August message under the same label shares vbyley and gih but has a different continuation. |
| 9820 | [1901-02-07](https://gallica.bnf.fr/ark:/12148/bpt6k76287076) | Nid | 5259 | 207832:207884 | 17bf5bab3bd3750ef058572bcb56a71e95a346a422f79170e71c033ea9d0d8ac | Letter groups around 7, 2 and 30 precede a second sentence starting Nbjt. This differs from the December text under Nid. |
| 9821 | [1901-02-07](https://gallica.bnf.fr/ark:/12148/bpt6k76287076) | A.L. | 5259 | 208204:208306 | dbb3b18fcbd8ddd2b293ea4ce1a682356260babbe0c086f3e743cbb38751eead | Two lines of groups after a short acknowledgment. Several end in q. Check the damaged characters before A.L. |
| 9822 | [1901-02-07](https://gallica.bnf.fr/ark:/12148/bpt6k76287076) | S.M.E. | 5259 | 208308:208412 | b5bfdc2847788af52a4efbdd1bfe1ea3d2223c809d9a305f0264b8a3a5a2d3fd | The second line alternates unusual groups with abbreviated French. The last group also appears in a shorter October message. |
