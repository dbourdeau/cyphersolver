# R3-019 prior art (step 0), 12 Dec 2026 UTC

AI work (Claude Opus sub-agent). No person checked each record by hand.

## Verdict: CLEAR for a census of cipher passages in the Edizione Nazionale Epistolario; NOT reached: DECODE (login redirect), HathiTrust/Google Books (blocked, to Malcolm's sheet)

## Queries (this run)
| source | query | date UTC | hits | relevant |
|---|---|---|---|---|
| Zenodo API | Mazzini AND (cipher OR cifra OR cifrario) | 2026-12-12T04:5xZ | 0 | none |
| OpenAlex | Mazzini cifrario | 2026-12-12 | 7 | none relevant (titles on Dante, masonry, Verona) |
| OpenAlex | Mazzini cipher | 2026-12-12 | 110 | Life and writings of Joseph Mazzini (1890); 'High Towers and Black Chambers' (2025, postal interception, not a census) |
| GitHub repos | mazzini cipher | 2026-12-12 | 0 | none |
| Cyphersolver (github.com/dbourdeau/cyphersolver) issues and PRs | mazzini | 2026-12-12 | 0 issues, 0 PRs | none |
| Cyphersolver code | mazzini | 2026-12-12 | 33 files | targets/soglia1848 (1848 Card. Soglia dispatch printed in Mazzini's paper L'Italia del Popolo: a different item, filed); research/sweep_2026-12-07_500_risorgimento_bluejay README: Risorgimento museum catalogue lists "Two undated copies of Giuseppe Mazzini cipher keys" (Fondo Jessie White Mario b. 438 fasc. 25 doc. 1) and a Dolfi cipher enclosure (b. 98 fasc. 60 doc. 1a). No census of the printed Epistolario. |
| DECODE (de-crypt.org) | RecordsView | 2026-12-12 | HTTP 302 (login) | NOT REACHED: live check in Malcolm's Chrome before any filing |
| Web | Mazzini cifrario lettere in cifra chiave versi inno Manzoni | 2026-12-12 | 18 | none on Mazzini's cipher passages (Gutenberg Risorgimento histories; school crypto notes) |
| Web | Mazzini corrispondenza cifrata cifrario studio crittografia Risorgimento | 2026-12-12 | 10 | none specific (Luzio, Mazzini e il partito 2007: general) |
| Web | HistoCrypt Mazzini cipher Risorgimento | 2026-12-12 | 19 | HistoCrypt proceedings (Bonavoglia on Venetian ciphers, Giannone poem, Franceschi): none on Mazzini |
| Web fetch | Bonavoglia 2021 Padua lecture | 2026-12-12 | 1 | Venetian "cifra delle caselle" only; no Mazzini |

Earlier pass (PA_R3-019.md, 11-12 Dec): Zenodo, arXiv, OpenAlex 0 relevant; verdict CLEAR.

## What the edition itself says (premise check) [measured, OCR of vol. 65 = Epistolario XXXVIII, 1933]
- p. 192 (letter MMCCCCXCIV, 1859): numeric cipher printed; footnote: "Avverte il Valleggia che la chiave di queste cifre era nei primi otto versi dell'Inno; e che va letto: moto in Bologna di popolo e volontari col grido giù Cipriani, viva Garibaldi. Subito dopo dittatura sua proclamata ordine da lui di marciare oltre." (editor-resolved)
- p. 193: two short cipher words with editors' bracketed readings [moto], [popolo].
- p. 284: Mazzini himself explains the system: two strophes of Manzoni's hymn; example "martedì" from line 1 "S'ode a destra uno squillo di tromba" = 1. 27. 5. 10. 9. 4. 3. 18. (line number, then letter positions within the line).
So the method is a verse book cipher: Roman numeral = line of the key poem, Arabic numbers = letter positions in that line. The editors often print the reading; the open question is how many passages they leave bare.

## Not checked
Italian monographs on Mazzini's secret correspondence (Menghini; Luzio) beyond titles; HathiTrust and Google Books phrase searches ("Mazzini" "cifrario" "versi") go on Malcolm's prior-art sheet; DECODE live.
