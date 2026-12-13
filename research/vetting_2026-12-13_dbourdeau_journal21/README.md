# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 21](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_21.parquet). All 3 notices remain open. Spellings and notice boundaries require checking against the page. The two 8 July selections are separated by other notices. Exclude the unclear parenthesis after pirtaym and the I. J. K. message before B.K. in 1902. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9797 | [1900-07-08](https://gallica.bnf.fr/ark:/12148/bpt6k76231970) | Gosse | 403 | 217949:218055 | 04ebd4e5049712eacbf3bf077740294f00c0d710c1985baf68da061782c1ae49 | The first line turns from abbreviated French to letter groups after abomin. The second continues with several groups ending in q before the M. P. notice. |
| 9798 | [1900-07-08](https://gallica.bnf.fr/ark:/12148/bpt6k76231970) | A. E. F. T. Q. M. | 403 | 218797:218988 | ca73fdfb4aa32ca4414be4f50e4a7b44f1924d68fc3c634f0d46e773dd69f020 | French declarations alternate with groups including ioufeys. Keep the final exclamation with the preceding two lines pending a page check. |
| 9799 | [1902-07-03](https://gallica.bnf.fr/ark:/12148/bpt6k7626001p) | B.K. | 3976 | 205017:205069 | 9337ca7d23abeb92ee6575efefff6dcd6dc3a37a20690b55eb8e7b3cbc1e379f | The export joins two notices after écris Journal. Retain only the B.K. portion, with unusual punctuation between Cbjtfst and xpot and the closing B-ggo. |
