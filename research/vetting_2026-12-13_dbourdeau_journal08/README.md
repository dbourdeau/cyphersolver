# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 8](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_8.parquet). All 8 notices remain open. Gallica denied direct access (HTTP 403), so spellings and notice boundaries require checking against the page. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9638 | [1899-01-14](https://gallica.bnf.fr/ark:/12148/bpt6k7619069x) | 210 | 7117 | 260859:260955 | 88a33c16c79bf67bc8c1fe0e091bf1ffde32362923c6193739ca92a884dc32b6 | Two lines alternate digits and letters, with repeated 6m and uncertain O versus zero. |
| 9639 | [1899-01-14](https://gallica.bnf.fr/ark:/12148/bpt6k7619069x) | B. G. | 7117 | 261695:261803 | 7ef44c3da384b332c5ee8359caf176fca60fb77aa897ea587bce1c64571e35da | Two lines of groups with apostrophes and a closing pair of initials, after the Ebba notice. |
| 9640 | [1899-04-12](https://gallica.bnf.fr/ark:/12148/bpt6k76191557) | Elle | 376 | 263505:263586 | 2351a03f7b5681fd1cfbfad44f27168c93061cdd45dba9dc4d04ffa3f0e75207 | Two lines after Elle. The six-letter group nkbykz occurs twice on the first line. |
| 9641 | [1900-05-06](https://gallica.bnf.fr/ark:/12148/bpt6k7625306g) | G. (éviter le chiffre) | 665 | 175501:175708 | 6f20f727d83ce0a728555518fa5432835928f3159a115f66defca507f553174f | The message explicitly mentions cipher. A pair of long groups interrupts the French and shorter groups recur on the next line. |
| 9642 | [1900-05-06](https://gallica.bnf.fr/ark:/12148/bpt6k7625306g) | D. (Kf ejtbjt) | 665 | 175710:175932 | 74ee5eea2d996d3b12d6dc59b2d07f70d43e6b0688a03e3c82f63a56b74f2954 | A long stretch of grouped letters repeats rvf and df. The damaged opening label needs visual verification. |
| 9643 | [1901-08-13](https://gallica.bnf.fr/ark:/12148/bpt6k76241586) | Pierre 40 | 6745 | 225386:225507 | 6675963ed3598595bda72b6120fd0b12d68ee9389eb76b7fe0f26804279e0158 | Two lines of groups under Pierre 40. Both wpvt and wpjs occur in the opening. |
| 9644 | [1901-08-13](https://gallica.bnf.fr/ark:/12148/bpt6k76241586) | Vice | 6745 | 225858:225940 | 8e0be7c9f0b4167e7901c10b50b92d5da9db245648d2a986f820b9b5c8552ef9 | The two clusters after the exclamation and after A bient. appear among French phrases. Keep both together. |
| 9645 | [1901-08-13](https://gallica.bnf.fr/ark:/12148/bpt6k76241586) | H. Kps | 6745 | 226728:226776 | ffaa418418eae0b23039a5ecfc8bd0a1e262f940a922f2b1eec9a3ae14dc3980 | Several short grouped strings including qw and uwtu follow the initial H. The final punctuation is uncertain. |
