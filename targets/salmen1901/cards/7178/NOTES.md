# Franziska ("Fränz") Braun to Fritz Salmen, Dortmund Fredenbaum Postcard (5 July 1900; Catalogue #7178 / HCPortal 1084)

Status: read in part (46 of 49 cipher words read verbatim, `0.939`; 197 valued cipher code units plus 3 watermark-obscured holes; `first_break: false`, `read with known key`). Recovers the full multi-panel reading order (right margin `L01`–`L04` → bottom margin `L05`–`L09` → top sky margin `L10`–`L13`) and resolves the adjoining numerical body left unread in earlier summaries.

## 1. Archival & Postal Context
- **Object:** Illustrated streetcar postcard *Gruss aus Dortmund / Dortmund, Fredenbaum* (Heinrich Cramer, Dortmund), Tobias Schrödel collection, HCPortal 1084 (`cpc_1900-07-05_DE_Dortmund_DE_Hier_fritzsalmen-05`), Cyphersolver catalogue `#7178`.
- **Addressee & Postmark:** Addressed in pencil Kurrent to *Herrn Fritz Salmen, Hier, Hafen*, postmarked `DORTMUND -5. 7. 00. 11-12V`.
- **Interspersed Clear German Time Phrases:** Franziska wrote two clock phrases directly in clear Kurrent inside the cipher stream rather than encoding fractions/numerals: *1/2 1 Uhr zu* ("at 12:30 to [table/lunch]") in `L06` and *zwei Uhr* ("two o'clock") in `L10`.

## 2. Cryptographic & Paleographic Findings
- **Three-Panel Wrap-Around Layout:** Because the Fredenbaum illustration occupies the center-left, Franziska began below *Gruss aus Dortmund* (`L01` *Lieber Fritz!*), continued across the bottom white band (`L05`–`L09`), and finished at the top sky edge (`L10`–`L13`: *Komme aber um zwei Uhr an unserm Hause vorbei, viele Grüsse und Küsse, d. Fränz.*).
- **Red-Channel Watermark Separation:** Separating the red channel (`(linked via HCPortal URL in sources.tsv; scan not republished)`) suppresses pale background tint and recovers `211592513;` (*bleiben;*), `8125. 411313.` (*habe dann*), and `420. 101412121819.` (*du kommst.*) inside the circular HCPortal stamp, while three faint pencil groups directly beneath heavy dark letters of `HCPORTAL` / `OF HIST` (`L03`, `L04`, `L09`) are conservatively left as `[...]`.

## Transcription doubts
- `211592513;` (`L05` group 2) - read: `bleiben;`; checked: image, decode, transcription; leading `2` (`b`) touches the inner ring of the HCPortal watermark before clear `11-5-9-2-5-13`.
- `420. 101412121819.` (`L08` groups 6–7) - read: `du kommst.`; checked: image, decode, transcription; inverted watermark text `Schrödel` crosses the middle digits of `kommst`, verified on red-channel plate `(linked via HCPortal URL in sources.tsv; scan not republished)`.
- `4118.` (`L09` group 1) - read: `Das`; checked: image, decode, transcription; heavy pencil retracing on `18` (`s`) at lower-left corner.

## Remaining gaps
- `L03` middle group, `L04` line under `CIPHERS . Collection`, and `L09` short group under `OF HIST` (`3` cipher word positions out of `49`) - blocker: illegible; heavy dark digital watermark lettering (`HC`, `CIPHERS`, `OF HIST`) directly overlies faint pencil strokes on the scan, requiring an unwatermarked photograph of the physical card.

## Escalation
- [x] siblings: cross-checked Dortmund siblings `#7175`, `targets/salmen1901` (`#7176`), `targets/salmen1902` (`#7177`), `targets/braun1901` (`#7179`), and `#7180` (confirming Franziska's retail shop employment *im Geschäft*, i.e., Wolff's Schuhwaarenhaus)
- [x] clear-pages: inspected full 3468×2298 master scans of both faces (`media/3312` and `media/3313`)
- [x] known-keys: applied the shared 25-letter `I/J=9` Dortmund numerical alphabet (`first_break: false`, `offgramercy` credited)
- [x] print: checked CrackCiphers problem 134 solution 1 and Klausis Krypto Kolumne 2020 notes (earlier summaries captured the afternoon/clock phrases without full multi-panel alignment)
- [n/a] key-rebuild: all 46 legible cipher words decode cleanly under the established 25-letter alphabet
- [x] retry: applied red-channel contrast enhancement to read through the circular digital watermark on `L05`–`L08`
- [ ] physical: an unwatermarked scan from the Tobias Schrödel collection would resolve the 3 faint pencil groups under `HCPORTAL` / `OF HIST`


## Prior work & contribution
- **Eugen Antal** (`HCPortal_FritzSalmen_05_report.pdf`, 3 Nov 2026) already read the top note and parts of the body.
- **Lisa** (Cipherbrain comment, 11 Feb 2020, linked in `targets/salmen1901/NOTES.md`) read both 1900 Salmen cards using the same alphabet.
- **This contribution (`agp1p7`):** full digit-by-digit transcription, mechanical replay, and completion of the remaining body lines (46 of 49 words read, 3 open).
