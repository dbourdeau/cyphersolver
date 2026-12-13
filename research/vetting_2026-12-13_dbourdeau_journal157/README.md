# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 157](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_157.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. The two October groups have different headings and are separated by Lulu and Mme Dhuys. The February column is damaged. Do not count the earlier 1:1 fragment separately. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9874 | [1902-02-22](https://gallica.bnf.fr/ark:/12148/bpt6k7626614c) | Ki (cppvmf) | 541 | 334779:335103 | 6b6214c71709ea3075f49c972454af9029934c2e31aaae0bd38e842bfd63abd8 | Two lines finish with qpvnïf and 20. Another fragment earlier in the same issue starts near 20 and may belong with these lines. Count only this passage pending page comparison. |
| 9875 | [1902-02-22](https://gallica.bnf.fr/ark:/12148/bpt6k7626614c) | V. 527 | 541 | 335526:335655 | 820bd0261127f000f80800a0060be54e80e7ead7d7fdf756c575c6b16021912c | Alternating French and digit groups with recurring 3 and 5. Verify the escaped sign and the apparent ligature before accepting individual characters. |
| 9876 | [1901-10-12](https://gallica.bnf.fr/ark:/12148/bpt6k76242181) | D. 11 | 817 | 329467:329727 | f4891cf838d198e183bd3a9a59477acbeb82e92d6212633aca6c9f902f4c212e | A long passage with repeated bepsf ef upvt and a closing 10. The text differs from the messages on 16 October. |
| 9877 | [1901-10-12](https://gallica.bnf.fr/ark:/12148/bpt6k76242181) | P. L. 13 | 817 | 329831:330085 | e100c567c5f1b0687d5edbb8fcfd358c0ea1e597151569250c20ef05d5df0d6d | The extended passage has mixed digits and letters including two occurrences of 1084. Compare the different September 1900 text under P. L. 13. |
