# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 74](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_74.parquet). All 5 notices remain open. Spellings and notice boundaries require checking against the page. The May notices are separated by several French messages. Exclude the damaged March 1902 passage and the few unclear words before the 4 February 1901 feuilleton. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9733 | [1901-12-06](https://gallica.bnf.fr/ark:/12148/bpt6k76242737) | R. L. | 997 | 188587:188862 | 39bdc0e31057d81701eccfcc293a9e4b6c105c52e5eca248b2d89973d34e56eb | Two long lines closing with 5 M. The opening t may be part of the label. The body differs from both later December R. L. passages. |
| 9734 | [1900-04-27](https://gallica.bnf.fr/ark:/12148/bpt6k7625297z) | 2S C. | 1100 | 216232:216320 | fb6cfb701fe32d9607be764b07b71866c9643884d227ad9361571d5f2ad1d114 | A French acknowledgment precedes two lines of letter groups. The second character of the label may be a 5. The text differs from the 10 April passage. |
| 9735 | [1901-09-23](https://gallica.bnf.fr/ark:/12148/bpt6k76241994) | 9 (c45ch) | 2733 | 210780:210933 | 3a3ae04748f0abccd0ef933b42f3342920240560042ca153d42270ef5913b218 | Mixed letter and number groups interrupt French phrases in both the first and last lines. The middle line continues the first before the question Quand. |
| 9736 | [1901-05-10](https://gallica.bnf.fr/ark:/12148/bpt6k7628799f) | Bob | 4410 | 193411:193490 | 306c561eba6bd35fc21b2e52af8d4c2fe156475f0544a6651cf2b347b1077fe6 | Two lines signed Bob. The first contains several clusters ending in f. Check the apparent stray letters at the line break. |
| 9737 | [1901-05-10](https://gallica.bnf.fr/ark:/12148/bpt6k7628799f) | H. Ktok | 4410 | 193889:193936 | dea5707be8b077a34f3826141335d0d40b312dd04262af925ab4b7766a99db89 | A separate line after the Mars notice, with the repeated gb ending and a short closing Co. |
