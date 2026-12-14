# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, source files](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204). All 2 notices remain open. Check the OCR and boundaries against the page. The medical column and the addresses for replies identify Le Supplément despite the La Lanterne dataset label. On February 1 the writer describes a method without supplying the private words to number. The two notices contain different number sequences.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10582 | [1906-02-01](https://gallica.bnf.fr/ark:/12148/bpt6k7526033d) | Ka (Loupchic) | [144](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_144.parquet) | 1657 | 106279:106659 | 84b589c39dd3828225fedd5637a20b852d23e0a730dd52c180786a2296ad47bc | An instruction to number the letters of a first name, surname and street precedes three numeric runs. The combined name and address are absent. Check the apparent 30 and the signature Loupchic before PEINE. |
| 10583 | [1906-02-10](https://gallica.bnf.fr/ark:/12148/bpt6k75260372) | Ka (Merci) | [184](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_184.parquet) | 4890 | 117616:117874 | 81cd5ef8a16d76ac46da0d3dda92b3b9c15fd4f45e8ec132655572f1bec2ab5e | Several numeric groups interrupt French sentences after Merci. Compare February 1 for a possible indexing rule. Check 29 in two runs and the final m before the medical column. |

## Numeric review after the French newspaper screen

The original letter-only screen cannot test the numeric passages. Rechecked both source slices against the full OCR and the adjacent notices. Treat the printed directions as evidence for a private index. The actual sequence of indexed letters remains unknown.

* February 1 has three numeric runs of 8, 27 and 16 positions, reaching 30. The signature ends the notice before PEINE.
* February 10 has seven runs of 6, 6, 7, 8, 7, 3 and 3 positions, reaching 29, plus an isolated final 21. The medical heading starts the next section. The same salutation supports comparison but does not establish a shared key.

We tested both signs and all 26 offsets on the numbers modulo 26. The best French four-letter scores began OUMBHOVI and TSAJBC, with no coherent continuation. We also fitted a free letter per number, allowing repeated values, on the two notices separately and together. The search used 120 starts for each seed (19, 73), 15,000 single-position trials per start and a penalty of three per pair assigned the same letter. Scores used log(0.1 + frequency) for overlapping four-letter strings inside runs, trained on the 70 issues in the French shift audit with spaces removed. Different seeds produced inconsistent fragments. No candidate explains the surrounding French across runs. This limited search cannot rule out a private key or OCR errors.
