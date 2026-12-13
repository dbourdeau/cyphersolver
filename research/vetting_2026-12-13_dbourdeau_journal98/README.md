# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 98](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_98.parquet). All 5 notices remain open. Spellings and notice boundaries require checking against the page. Compare the 7 and 14 June numbers directly. The shared sequence is internal to different messages. The June 1902 selection ends at the second 11 before damaged account text. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9762 | [1901-07-13](https://gallica.bnf.fr/ark:/12148/bpt6k7624127n) | 874 | 464 | 327379:327458 | 9c5a35782a56b047552f3102fdc765df7739dfbd865512a514529091ade57ef0 | A single line closing with André. Several groups end in b and two end in gb. Check whether the initial 1 belongs with 874. |
| 9763 | [1901-02-15](https://gallica.bnf.fr/ark:/12148/bpt6k7628715r) | Qebu | 2727 | 215125:215366 | 416477b7a7d3d27ae79873bdba964efb97d33c6498a4e4dd27a0506b1d30e5c2 | The paired lines repeat norizk and kesqe. The closing Moi marks a boundary before the V. E. V. letter notice. |
| 9764 | [1901-10-05](https://gallica.bnf.fr/ark:/12148/bpt6k76242114) | M. M. M. | 5852 | 328047:328191 | be29a6b2612ca9b741c854eafe84d792d8f71b687b12f65ebf023dab735a4647 | A line of several sentences, two containing Kf near the beginning. It ends immediately before the notice addressed to Henri. |
| 9765 | [1902-06-13](https://gallica.bnf.fr/ark:/12148/bpt6k7626725h) | 0.11 | 5867 | 199280:199487 | 589c8b9487de46314ae1be61aae6edae3c7607473871cc54b86516e20945642a | Two lines have a closing 11 after vpvu. Check whether the initial mark is a zero or a letter and whether the account text belongs to this message. |
| 9766 | [1900-06-07](https://gallica.bnf.fr/ark:/12148/bpt6k7625338f) | El Biar 31 | 6279 | 183249:183765 | 53309b900d108ac9b1c6941135636d4edcfc0d752a1014ef87395a1677be664a | Nine lines with a shared run from 21. 8. 16. 21 through 14. 11. 7. 17. 6. 11. 14 in the 14 June notice, allowing for a damaged 12. The opening, surrounding numbers and ending differ. |
