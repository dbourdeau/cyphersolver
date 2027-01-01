# Renard → King of Spain, 14 December 1556, BnF Français 20991 — Renard, ff217v–218r

Status: no write-up of our own (result by George Lasry, presented on docs/renard1556.html)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 20991 — Renard, ff217v–218r): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 2/2 pages transcribed in part; 2/2 cipher pages deciphered in part
- Ciphertext-only: No
- Sender: Renard
- Recipient: King of Spain
- Date: 14 December 1556
- Key: 66 recovered forms: 24 letter signs, 40 syllables, 2 word codes
- Ciphertext: 456 elements, 346 identified (75.9%)
- Contents: Renard reports papal negotiations with the Duke of Alba and French military preparations.
- Method category (our classification): read from existing decipherment; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 20991 — Renard, ff217v–218r
Contents: Renard reports papal negotiations with the Duke of Alba and French military preparations.
2/2 pages transcribed in part; 2/2 cipher pages deciphered in part
Ciphertext-only: No
Sender: Renard
Recipient: King of Spain
Year: 14 December 1556
Key: 66 recovered forms: 24 letter signs, 40 syllables, 2 word codes
Ciphertext: 456 elements, 346 identified (75.9%)
Plaintext in the margin or below: Contemporary decipherment below the cipher on f218r.
Plaintext in another folio of the same volume: Same volume, f218v: continuation of the
corresponding decipherment.
Key in the same volume: Same volume, f218r: original alphabet fragment; A, C, D and E match the
running cipher.
Gallica ff217v–218r
Excerpt and Translation
f218r, lines 1–3 — historical decipherment
f218r — cipher lines 1–3
[de Sel]va et de Lansac. Sur lequel advis led[it] s[ieu]r Roy manda querir le nonce du pappe
estant pardeça, et se plaignit à luy de ces desseins, et qu’il trou[voit].
Translation
[De Sel]va and de Lansac. On receiving this information, the King summoned the papal nuncio, who was
here, complained to him about these plans, and said that he found…
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b90643415/f351.item>
- <https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90643415/f351/full/1600,/0/default.jpg> — image checked in the spot-check

## Images

- `lasry_p130_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p130_2.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90643415/f351/full/1600,/0/default.jpg
- Folio matches the report: yes; cipher present: yes
- What we checked: f217v: heading "Double dune depesche de lambassadeur Renard ... au Roy" and margin "cest une partie de la lre en chiffre dud. Renard dont le dechiffre est apres", followed by 6 rows of mixed letter/syllable signs (que, fo, ma, ta...); excerpt rests on the contemporary decipherment on f218r, which I did not fetch; no sign-level decode done
- Verdict: **partly confirmed** (method read from existing decipherment, extent partial). The check is a sample, not a re-solution.
- Notes: Simon Renard, imperial/Spanish ambassador in France 1556; contemporary decipherment on f218r-v. 75.9% of signs identified. Possibly calendared in CSP Spain XIII (Tomokiyo lists Renard 1556).

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/54_francais-20991-renard-ff217v218r.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/`. The page shows it at the top.
Measured: whole text 0.918 (v10_relabel.measure); deciphered passages alone 1.0. His report: 2/2 cipher pages deciphered in part (346 of 456 elements identified). The extractor found no excerpt (his excerpt is the plain historical decipherment of f218r lines 1-3, not in bold); added by hand to excerpt.md, translation_excerpt.md and report.json. Outcome: read in part. He translates only the excerpt (`lasry/report/translation_excerpt.md`); no full translation.

## Remaining gaps

- ff217v-218r: 110 of 456 cipher elements unidentified; the running cipher lines read only in fragments - blocker: no-key-material; his 66-form key and the f218r alphabet fragment leave them open; the contemporary decipherment (f218r-v) carries the sense.

## Escalation

- [x] siblings: neighbouring items of the volume belong to Lasry's BnF survey; his report uses what he found
- [x] clear-pages: the plaintext he names in his report (interlinear, margin or same-volume decipherment) is the material the key came from
- [x] known-keys: Lasry's reconstructed key is the key used; shown on the page
- [x] print: only the editions his report cites; none closes the unread groups (24 Oct 2026)
- [n/a] key-rebuild: the key reconstruction is George Lasry's, not this project's work
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them
