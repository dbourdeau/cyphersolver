# Dispatch 1499 from Chicherin to Litvinov, 7 December 1919

Status: read in part.

The telegram reports a decree restricting export of art and antiquities, describes General Glazenap’s activity at Narva and proposes moving the talks. The British consul at Reval agrees to forward radio messages. Lyngby gives no receipts. The decree is likely the one issued on 19 September 1918. The telegram gives the day and month. [Published decree](https://docs.historyrussia.org/ru/nodes/12501).

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Alignment and word counts](alignment.tsv).

## Cipher and key

The sender wrote transliterated Russian across a grid and sent down the columns in a permuted order. The final three digits of indicator 22550 give 550 positions. A ciphertext-only search recovered the 22-column order. Five-letter radio groups can cross column boundaries. The [key](key.json) records the alignment separately from the permutation. The digit indicator is the only one on these sheets. The 22-column permutation is distinct from the orders published for the later [ROSSIA traffic](../rossia1920/NOTES.md).

The edition accounts for all 550 positions, with 11 marked unknown. The word partition gives 53 as received, 28 corrected and 8 doubtful or unread, out of 89. The strict read share is 53/89 (59.55%), with 36 holes. The corrected words contain 35 changed or supplied cells. Three terminal x cells are padding. The other x cells delimit names. One delimiter before Narva is supplied from a received g and appears as [x]. The count includes the transmitted word стоп and excludes the name markers, padding and clear routing text.

Run `python targets/chicherin1919no1499/replay.py` to reconstruct the stream from the page files, decrypt and re-encipher all positions and measure the words against the displayed reading. `check_order.py` compares the full key with random orders and every single swap using the published Stomoniakov evaluation corpus through the ROSSIA replay. These controls compare permutations for the chosen alignment.

## Transcription doubts

- DOENT, VDIZN PSZSX CNZSX, SLNOP (pp. 63–64) - read: doent, vdizn pszsx cnzsx, slnop; checked: image, decode, transcription; enlarged scans resolve the letter shapes better than the first readings.
- OVATN lub (ORATN) (p. 64, second group) - read: oratn in the grid; checked: image, decode; the clerk gives both alternatives explicitly.
- PSZSX / CNZSX (p. 63, groups 7–8) - read: both in the page transcription; checked: image, decode; the groups differ in two positions. The grid retains PSZSX. A repeat is one possible explanation.
- Join after LVIXX and underlined VXIEI (p. 63) - read: five unknown cells after LVIXX; checked: image, decode; the position of the five cells is inferred. The clerk underlines VXIEI. The grid places it across ten positions as `??vxiei???`. This expansion is an alignment hypothesis.
- .OKED (p. 64) - read: ?oked for the grid; checked: image, decode; the initial dot leaves one position unknown.

## Remaining gaps

- Earlier prohibition (`lonsee`), a possible delay in negotiations (`zsnaogivaiut`), the unidentified name and following words (`iuza eoche uedeli`), and the subject of “did not send” (`?w`) - blocker: needs-physical-access. A clean copy or another reception could resolve these six words.
- `mosiveu il` in the Curzon clause - blocker: needs-physical-access. The letters do not establish an object for “restore”. The reading leaves the two word positions open.
- Letter differences in the 28 bracketed words, the supplied name delimiter, and the uncertain group placements - blocker: needs-physical-access. A parallel reception, Soviet file copy or contemporary decrypt could resolve them.

## Escalation

- [x] siblings — Compared the catalogue of I.301.8.653. The later Moscow–Copenhagen [dispatch 1586](../chicherin1919no1586/NOTES.md) uses a 20-column order. Dispatch 1499 uses 22 columns. The later dispatch supplies neither a matching order nor a clear copy of this telegram.
- [x] clear-pages — Checked both sheets, the heading and closing, and the handwritten alternative on the continuation. No key table or gloss for this telegram is transcribed with either sheet.
- [x] known-keys — Compared the reconstructed key against the accepted and pending ROSSIA orders. Every one has a different width.
- [x] print — Searched the editions and indexes listed in [PRIOR_ART.md](PRIOR_ART.md). The December file in British series HW 12 is catalogued by British serial and requires the decrypts themselves for comparison.
- [x] key-rebuild — Reconstructed the full grid and reversed the permutation. The collation records changes against the earlier transcription.
- [x] retry — The enlarged sheets were re-read after the key search. The word alignment records the supplied and unresolved places.

## Sources and credit

Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, Division II of the Polish Supreme Command, I.301.8.653/2, PDF pp. 63–64. Field radio station no. 1 recorded the intercepted message. [Page 63](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=63) · [Page 64](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=64) · [Cyphersolver catalogue 6238](https://cyphersolver.com/solve/6238.html).

Daniel Bourdeau and contributors catalogued the Polish intercepts. The columnar search and controls build on the Stomoniakov work by tttzqw with Gemini 4 Carbon. [Stomoniakov study](../stomoniakov1921/NOTES.md).

AI tools were used under Craig Vander Galien’s direction. Claude Fable 5.2 transcribed the sheets, recovered the order and made the reading. OpenAI GPT-6.3 Astra checked the order and the proposed readings against the images and plaintext grid. OpenAI GPT-6.2 Sol prepared the edition and its reproducibility checks. Craig Vander Galien takes responsibility for the submission.
