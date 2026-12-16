# Vicomte de Turenne → The Grand Master, 1 June 1528, BnF Français 2999 — Turenne, ff13r–13v

Status: no write-up of our own (result by George Lasry, presented on docs/turenne1528.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 2999 — Turenne, ff13r–13v): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 2/2 pages transcribed; 1/2 pages deciphered; 1 more in part
- Ciphertext-only: No
- Sender: Vicomte de Turenne
- Recipient: The Grand Master
- Date: 1 June 1528
- Key: 46 symbols: 31 letter signs, 4 in nomenclature, 6 nulls, 5 unidentified; 2 further sign readings uncertain.
- Ciphertext: 785 elements, 775 identified (98.7%)
- Contents: Turenne reports on papal negotiations, revenge against the Florentines and the duke of Ferrara, and royal assistance. His postscript discusses André Doria’s intended change of allegiance.
- Method category (our classification): key recovered based on adjacent plaintext; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 2999 — Turenne, ff13r–13v
Contents: Turenne reports on papal negotiations, revenge against the Florentines and the duke of Ferrara,
and royal assistance. His postscript discusses André Doria’s intended change of allegiance.
2/2 pages transcribed; 1/2 pages deciphered; 1 more in part
Ciphertext-only: No
Sender: Vicomte de Turenne
Recipient: The Grand Master
Year: 1 June 1528
Key: 46 symbols: 31 letter signs, 4 in nomenclature, 6 nulls, 5 unidentified; 2 further sign readings uncertain.
Ciphertext: 785 elements, 775 identified (98.7%)
Interlinear plaintext: Interlinear plaintext on the same selected pages, f13r–v. ·
Gallica Gallica — f13r
Excerpt and Translation
Excerpt
f13r, three complete consecutive rows2–4
ne qu’il face, ie pance que le vouloir qu’il a de se vanger des Florentins et du duc de Ferrare lui
feroist faire beaucoup de choses qui par advanture
Translation
nor whatever he does, I think that his wish to take revenge on the Florentines and the Duke of Ferrara would
make him do many things that perhaps …
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b90599722/f13.item>
- <https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90599722/f13/full/1600,/0/default.jpg> — image checked in the spot-check

## Images

- `lasry_p131_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p131_2.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90599722/f13/full/1600,/0/default.jpg
- Folio matches the report: yes; cipher present: yes
- What we checked: f13r cipher rows 2-4: contemporary interlinear "...pance que le vouloir quil a de se vanger des Florentins et du duc de Ferrare luy feroist beaucoup de choses qui par advanture" = his excerpt; sign-level decode not done
- Verdict: **confirmed** (method key recovered based on adjacent plaintext, extent partial). The check is a sample, not a re-solution.
- Notes: f13v only in part (1/2 pages fully deciphered) though 98.7% of elements identified. Docket "1528 Italie". Turenne (Francois de La Tour) in Rome 1528 fits.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/55_francais-2999-turenne-ff13r13v.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/`. The page shows it at the top.
Measured: whole text 1.0 (v10_relabel.measure); deciphered passages alone 0.994. His report: 1/2 pages deciphered, 1 more in part. Outcome: read in part. He translates only the excerpt (`lasry/report/translation_excerpt.md`); no full translation.

## Image check (issue 2389, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all internal) compared the first six cipher-bearing rows of f. 13r with George Lasry's chart, readable text and the interlinear French. The folder holds only Lasry's excerpt for rows 2-4 (`lasry_excerpt_reading.md`); his C2-C4 reading (*ne qu'il face, ie pance que le vouloir qu'il a de se vanger des Florentins et du duc de Ferrare lui feroist faire*) agrees with it, but his table was not otherwise reproduced and the scan was not opened. He proposes two clear-text readings across the C5-C6 break, *avons* where Lasry's report has *a bons ?* and *aussi bien affaire quil* for the word left open after *aussi bien*. That is a proposal (not checked against the scan), not applied here; the proposed value of the chart signs is unchanged. No key or reading change.

His "human review" is his own check with AI tools, not a second independent reader.

## Remaining gaps

- f13v: 10 of 785 elements unidentified (5 unidentified signs, 2 uncertain readings); page deciphered in part - blocker: no-key-material; no value in his 46-symbol key; the interlinear plaintext does not cover them.

## Escalation

- [x] siblings: neighbouring items of the volume belong to Lasry's BnF survey; his report uses what he found
- [x] clear-pages: the plaintext he names in his report (interlinear, margin or same-volume decipherment) is the material the key came from
- [x] known-keys: Lasry's reconstructed key is the key used; shown on the page
- [x] print: only the editions his report cites; none closes the unread groups (24 Oct 2026)
- [n/a] key-rebuild: the key reconstruction is George Lasry's, not this project's work
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them
