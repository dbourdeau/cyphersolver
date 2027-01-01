# Dispatch 1586 from Chicherin to Litvinov, 16 December 1919

Status: read in part.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The note for Milanova asks her to press for a prisoner exchange. Fainberg asks about a letter to his wife, then asks for size 38 boots. The note asks Litvinov to buy stationery and sealing wax and ends with the signature Ioehel.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Alignment and word counts](alignment.tsv).

## Cipher and key

The sender wrote transliterated Russian across a grid and sent down the columns in a permuted order. The final three digits of indicator 42300 give 300 positions. A ciphertext-only search recovered the 20-column order. Five-letter radio groups can cross word boundaries. The [key](key.json) records the alignment separately from the permutation. The digit indicator is the only one on the handwritten sheet. The 20-column permutation is distinct from the orders published for the later [ROSSIA traffic](../rossia1920/NOTES.md).

The grid preserves the literal handwritten group VATAS. Under this key it gives `prosia`, `ptru`, `voaem` and `litsinovu` at the second “asks”, “pair”, “eight” and “Litvinov”. All four words are bracketed. Three of them would appear exact if the group were first regularized to `vtas?`. Across the whole body, 38 of 50 words stand as received (76%), 12 are corrected and none remains unread. The 12 marked words account for all holes in the strict count. Each changes one cell. The count includes the transmitted word стоп and excludes seven name markers and the clear routing text.

Run `python targets/chicherin1919no1586/replay.py` to reconstruct the stream from the page file, decrypt and re-encipher all positions and measure the words against the displayed reading. `check_order.py` compares the full key with random orders and every single swap using the published Stomoniakov evaluation corpus through the ROSSIA replay. These controls compare permutations for the chosen alignment.

## Transcription doubts

- AEOFT WSTTO UESVI OOIAI TPNTE ORRRX (p. 77, opening line) - read: as transcribed; checked: image, decode, transcription; enlarged manuscript and typed relay support the opening.
- LETGN ... LITGN and NLPRT / NLPRL (p. 77, groups 16 and 18, 53 and 54) - read: all four forms in the page transcription; checked: image, decode, transcription; `letgn` and `nlprl` give the stronger reading with the indicated size. The other two are omitted from the grid as apparent near-repeats.
- VATAS (p. 77, group 33) - read: vatas; checked: image, decode, transcription; four letters differ from the reconstructed words when the original group is used.
- NECO (decrypted grid) - read: [него]; checked: image, decode, transcription; context favors “for him”. The g is supplied.

## Remaining gaps

- The 12 marked words, including the four involving VATAS, and the interpretation of the near-repeat groups - blocker: needs-physical-access. The typed relay has separate letter differences and derives from the same reception. A fresh reception or the sending copy could decide the original spellings and the repeat history.
- The signatory’s identity - blocker: needs-physical-access. The cells give IOEHEL. Other Moscow–Copenhagen traffic includes a similarly spelled signature. The identification remains unresolved.

## Escalation

- [x] siblings — Compared the handwritten sheet and its typed relay. The collation records differences between the two transcriptions. The wider volume and later ROSSIA traffic supply related correspondence.
- [x] clear-pages — Checked indicator, heading and closing on the manuscript and the relay. No key table or gloss for this dispatch is transcribed with either witness.
- [x] known-keys — Compared the recovered order against the accepted and pending ROSSIA orders. Every one has a different width.
- [x] print — Searched the editions and indexes listed in [PRIOR_ART.md](PRIOR_ART.md). The December file in British series HW 12 is catalogued by British serial and requires the decrypts themselves for comparison.
- [x] key-rebuild — Reconstructed and reversed the full grid with the literal handwritten group VATAS.
- [x] retry — The groups and the reading were checked on enlarged images of the station sheet and against the earlier relay transcription.

## Sources and credit

Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, Division II of the Polish Supreme Command, I.301.8.653/2, PDF p. 77 (field radio station no. 16) and p. 74 (typed relay). [Page 77](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=77) · [Page 74](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=74) · [Cyphersolver catalogue 6240](https://cyphersolver.com/solve/6240.html).

Daniel Bourdeau and contributors catalogued the Polish intercepts. The columnar search and controls build on the Stomoniakov work by tttzqw with Gemini 4 Carbon. [Stomoniakov study](../stomoniakov1921/NOTES.md).

AI tools were used under Craig Vander Galien’s direction. Claude Fable 5.2 transcribed the manuscript, recovered the order and made the reading. OpenAI GPT-6.3 Astra checked the order and tested the effect of VATAS. OpenAI GPT-6.2 Sol prepared the edition and its reproducibility checks. Craig Vander Galien takes responsibility for the submission.
