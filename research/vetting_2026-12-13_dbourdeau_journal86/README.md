# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 86](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_86.parquet). All 5 notices remain open. Spellings and notice boundaries require checking against the page. The two messages of 23 October are separated by ordinary correspondence. The 25 C. text of March 1899 extends to a short closing line and is substantially longer than the notices under that label from 1900. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9757 | [1900-10-09](https://gallica.bnf.fr/ark:/12148/bpt6k7623289s) | H. Wpvt | 244 | 212306:212398 | 441567b142749b9f9455d09d247e29746b64a9c8fce3b225b26913d3066abdf5 | The capital group HBSF follows buufoesbj. Two numerals appear at the end of the first line. The second ends before 8. M. E. |
| 9758 | [1901-10-23](https://gallica.bnf.fr/ark:/12148/bpt6k7624229t) | 68 | 1304 | 304240:304403 | b360252380d9c453173b21e35e68ff3da4633ae2f3b2b8dd2ebc0257e7dd4648 | The long sequence at the head of the column features doubled vowels and repeated ovea endings. The following Bertha line returns to ordinary French. |
| 9759 | [1901-10-23](https://gallica.bnf.fr/ark:/12148/bpt6k7624229t) | D. U. | 1304 | 305623:305762 | 6ad8543f3e8c2264bcecd27ef591bb94f26f4766664dbadf0a19dd0cf66a71ce | The two lines ending in 21 include HC and several apostrophized groups. Check the initials and possible break within Qpvsrv. |
| 9760 | [1899-03-22](https://gallica.bnf.fr/ark:/12148/bpt6k7619136w) | 25 C. | 1886 | 165950:166540 | f741d8834fb06441b0bc728b9347054925351a387a4f788dcad2ef5abc993084 | Seven lines, with recurring bjnf and isolated x marks across several sentences, ending before X Z. Y. Keep as one message. |
| 9761 | [1902-03-16](https://gallica.bnf.fr/ark:/12148/bpt6k7626636z) | 507 | 3438 | 196489:196606 | eb1d2e97443fbf47da3601f47472c05838b55f552089dbbfedbc06101a3cf3b3 | The first line has alternating letters and digits within French. The second resumes the pattern around toujours. Check the escaped characters. |
