# Francesco Guicciardini? → Ferdinando I de Medici, Grand Duke of Tuscany, 10 May 1597, BnF Dupuy 155

Status: no write-up of our own (result by George Lasry, presented on docs/dupuy155.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Dupuy 155): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 2/9 pages transcribed; 1 more in part; 2/9 pages deciphered; 1 more in part
- Ciphertext-only: No
- Sender: Francesco Guicciardini?
- Recipient: Ferdinando I de Medici, Grand Duke of Tuscany
- Date: 10 May 1597
- Key: 41 codes: 20 letter signs, 19 in nomenclature, 2 unidentified
- Ciphertext: Transcribed passages: 1,952 elements, 1,946 identified
- Contents: The Tuscan ambassador and Don Juan discuss neutral custody of Chateau d'If. The Grand Duke cannot compel Bussetto or surrender the Italian garrison's position without breaking his promise.
- Method category (our classification): key recovered based on adjacent plaintext; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Dupuy 155
Contents: The Tuscan ambassador and Don Juan discuss neutral custody of Chateau d'If. The Grand Duke
cannot compel Bussetto or surrender the Italian garrison's position without breaking his promise.
2/9 pages transcribed; 1 more in part; 2/9 pages deciphered; 1 more in part
Ciphertext-only: No
Sender: Francesco Guicciardini?
Recipient: Ferdinando I de Medici, Grand Duke of Tuscany
Year: 10 May 1597
Key: 41 codes: 20 letter signs, 19 in nomenclature, 2 unidentified
Ciphertext: Transcribed passages: 1,952 elements, 1,946 identified
Interlinear plaintext: Interlinear Italian plaintext on the same pages.
Key elsewhere: Different volume: Dupuy 63, f48 (23 April 1597). Cryptiana's reconstructed key
matches 27 values in the two transcribed pages. · Source
Gallica f41r–45r
· Source

Excerpt and Translation
Excerpt
f41r, rows9-14
[ante]cessore et nel mio. Et se Vostra Altezza nel principio fusse contentata di por quel luogo in
mano di una terza persona confidente anbe le parti, perche lo conservassi a che fusse stato
legitimo et Catolico Re di Francia, come da Sua Maesta ella ne fu richiesta, che si saria rimediato
a molti inconvenienti et non sariano nati li a[ccidenti].
Translation
...my predecessor and in my own time. And if Your Highness had initially agreed to put that fortress in the
hands of a third person trusted by both sides, to preserve it for whoever became the legitimate Catholic King
of France, as His Majesty had requested, many difficulties could have been remedied and those incidents
would not have arisen.
```

## Links

- <https://cryptiana.web.fc2.com/code/guicciardini.htm>
- <https://gallica.bnf.fr/ark:/12148/btv1b10034035f/f77.item>

## Images

- `lasry_p055_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p055_2.png, p056_3.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b10034035f/f77.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f41r "Inserto alla lettera de X di maggio 1597", numeric cipher with full interlinear Italian: "et se V.A. nel principio si fusse contentata di por quel luogo in mano di una terza persona confidente ad ambe le parti perche lo conservassi a chi fusse stato legitimo et Catolico Re di Francia" = his excerpt; numbers not re-decoded
- Verdict: **confirmed** (method key recovered based on adjacent plaintext, extent partial). The check is a sample, not a re-solution.
- Notes: Full contemporary interlinear decipherment on the page, plus Cryptiana key (Dupuy 63) - essentially an existing decipherment. Only 2/9 pages done. Sender "Guicciardini?" uncertain.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF, extracted with `research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the full Readable text by folio). The page shows it at the top. Measured: whole text 1.0 (v10_relabel.measure), deciphered passages 1.0 (bare ? counted as unread). His status: 2/9 pages transcribed; 1 more in part; 2/9 pages deciphered; 1 more in part. Outcome: read in part.

## Remaining gaps

- 7 of 9 pages (ff42r-45r; one more in part): not transcribed or deciphered in full in Lasry's report - blocker: no-key-material; his report status says so; outside this project's work, no other key or plaintext known

## Escalation

- [x] siblings: neighbours belong to George Lasry's BnF survey; no sibling key found here
- [x] clear-pages: the report's pages and the manuscript on Gallica checked against his text; no further decipherment held
- [x] known-keys: Lasry's reconstructed key is the only key; shown on the page
- [x] print: no edition of the unread passages found
- [n/a] key-rebuild: the key reconstruction is George Lasry's, not this project's work
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them

## Independent verification (22 Dec 2026, Jakub Frąckiewicz)

AI-assisted independent blind verification (`Gemini Helium High`, orchestrated by `Gemini Neon`; no human palaeographer check) of `f77` (`fol. 41r`), the primary listed view of BnF Dupuy 155 (Gallica `ark:/12148/btv1b10034035f`, view `f77`, OpenAPI IIIF v3 anonymous `/max/` `2136 × 2777` px). Full write-up, comparison script, and frozen blind file are in `verification_kubafracek/`.

- **Frozen blind file:** `verification_kubafracek/blind_transcription.txt` (26 cipher lines `L01`–`L26`, `1659` digits; strict LF, `.gitattributes` `-text`), LF SHA-256 `49b3477d32923006181afa17ce786df23df27911c8f30cb2482357d712666a97` (blind order rests on our own record, published with this PR).
- **Script-verified match (`verification_kubafracek/compare_blind_kubafracek.py`):** `835 / 937` (`89.11%`) tokenized groups map directly in undotted base `key_2.png`; raw undotted-key decode vs `lasry/report/readable.md` (`f41r`) is `809 / 1168` (`69.26%`, `SequenceMatcher` ratio `0.7768`), because overdots were not encoded inline in the frozen blind file and due to blind cursive digit confusions (`8`↔`0` in `83=che`, `89=di`, `28=f`; `37`↔`32`; `4`↔`9`; `2`↔`7`).
- **Key finding on `50̇`:** both `?` marks in `lasry/report/readable.md` (`f41r`: `del medesimo di. ? Egli` at `L06L` and `che sono nati. ? Io replicai` at `L15M`) correspond directly to the same unidentified dotted sign `50̇` (`5` + dotted `0`) at sentence boundaries where the contemporary interlinear Italian has only a period (`.`) and no missing word — strongly suggesting `50̇` is a full-stop / sentence-break mark (or post-period null).
- **Minor discrepancies flagged in `lasry/report/readable.md` (`f41r`):** (1) `L11L` omits `ad` (`ad anbe le parti`, cipher `22 26 …`, interlinear `ad ambe`); (2) `L11R`–`L12L` reads `a che` instead of `a chi` (cipher ends `32 1`, crisp short `1`, interlinear `a chi`); (3) `L15L` reads `che sono nati` instead of `che son nati` (cipher `83 5 0 36 36 22 42 1`, interlinear `che son nati`). Elsewhere (`Dopo`, `de corrieri`, `quel particolar`, `che teneva`) Lasry matches the cipher over the interlinear gloss.
- **Scope:** `f77` (`fol. 41r`) only; `f78`–`f81` (`fol. 41v`–`43r`) continue the same letter and were not transcribed in this pass. Existing reading, key, scores, and `reading_review` are unchanged.
