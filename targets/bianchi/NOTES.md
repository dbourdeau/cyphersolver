# Antonio Bianchi (XXIII); Piero Lusco (XXXI), as written in the visible subscriptions → Signor Castrino / Castrini, as written, XXIII: Venice, 3 February 1610; XXXI: Ferrara, 3 August 1610, BnF Italien 2061 — ff72v–73r, 95v–96r, 97v–98r

Status: no write-up of our own (result by George Lasry, presented on docs/bianchi.html)

**25 Dec 2026: twelve more letters, and an edition in print.** The writer behind the false names is Paolo Sarpi. Jacob Houtrouw (issue #3903) read the rest of the cipher in Italien 2061 with the same code book: `houtrouw_3903/`. All the letters, George Lasry's included, were printed deciphered by M. D. Busnelli in 1928 and 1931, so no text here is read for the first time; see `houtrouw_3903/NOTES.md`.

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Italien 2061 — ff72v–73r, 95v–96r, 97v–98r): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 6/6 pages transcribed; 6/6 pages deciphered
- Ciphertext-only: No
- Sender: Antonio Bianchi (XXIII); Piero Lusco (XXXI), as written in the visible subscriptions
- Recipient: Signor Castrino / Castrini, as written
- Date: XXIII: Venice, 3 February 1610; XXXI: Ferrara, 3 August 1610
- Key: 95 accepted codes: 20 letter codes, 68 word/month codes, 7 nulls
- Ciphertext: 256 elements, 254 identified (99.2%)
- Contents: Italian diplomatic correspondence on Spanish funds and troops, papal involvement, France and Venice, ambassadors, and the Duke of Savoy.
- Method category (our classification): read with known key; extent: complete

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Italien 2061 — ff72v–73r, 95v–96r, 97v–98r
Contents: Italian diplomatic correspondence on Spanish funds and troops, papal involvement, France and
Venice, ambassadors, and the Duke of Savoy.
6/6 pages transcribed; 6/6 pages deciphered
Ciphertext-only: No
Sender: Antonio Bianchi (XXIII); Piero Lusco (XXXI), as written in the visible subscriptions
Recipient: Signor Castrino / Castrini, as written
Year: XXIII: Venice, 3 February 1610; XXXI: Ferrara, 3 August 1610
Key: 95 accepted codes: 20 letter codes, 68 word/month codes, 7 nulls
Ciphertext: 256 elements, 254 identified (99.2%)
Key in the same volume: Original matching codebook in the same volume, PDF 129–131 (Gallica
views 126–128).
Plaintext in another folio of the same volume: Corresponding historical plaintext for letter XXIII,
f131r (PDF 136, right face).
Gallica ff72v–73r
Gallica ff95v–96r
Gallica ff97v–98r

Excerpt and Translation
Excerpt
f73r, first five complete body lines
per questa volta, et dirli con queste sole parole Che Dal Villeroy et Dal Amb.r Del Re Qui E Con
querimonia Che F.P. Communica Con Riformati Di Francia causa Perche Non scriue Di sua mano
resto tutto
Translation
For this occasion, I will say only this: Villeroy and the king’s ambassador here complain that F.P.
communicates with the Reformed in France; this is why he does not write in his own hand. I remain wholly …
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b10033498f/f74.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b10033498f/f97.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b10033498f/f99.item>
- <https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10033498f/f74/full/1600,/0/default.jpg> — image checked in the spot-check

## Images

- Further images in the report, not copied here: p126_1.png, p127_2.png, p128_3.png, p129_4.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10033498f/f74/full/1600,/0/default.jpg
- Folio matches the report: yes; cipher present: yes
- What we checked: f73r: after clear "per questa volta et dirli con queste sole parole": u35 u32 / m13 u2 u32 t41 u31 t38 u18 -> Che Dal / [Villeroy] et Dal [Amb.] Del [Re] Qui; u-codes checked against the original codebook page in his crop (u2 et, u18 Qui, u31 Del, u32 Dal, u35 Che) = his excerpt
- Verdict: **confirmed** (method read with known key, extent complete). The check is a sample, not a re-solution.
- Notes: Original codebook in the same volume (views 126-128) and a clear copy of letter XXIII at f131r; signed Antonio Bianchi, Venice 3 Feb 1610, to Castrino. 99.2%.

## Verification 4, 23 Oct 2026

The profile marks this document read, but its texts entry names no file. The reading is George Lasry's ("BnF cipher
research", 10 Oct 2026); the repository holds only his entry with one excerpt and its translation (`lasry_entry.md`), and
NOTES, README and the folder give no fuller text. His decryption is his to publish, so the entry stays an **external
pointer** to his decipherment, with a note saying so; it is not scored or reviewed here.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/53_italien-2061-ff72v73r-95v96r-97v98r.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/`. The page shows it at the top.
Measured: whole text 0.999 (v10_relabel.measure); deciphered passages alone 1.0. His report: 6/6 pages deciphered; 254 of 256 elements identified with the codebook in the same volume. Outcome: read. He translates only the excerpt (`lasry/report/translation_excerpt.md`); no full translation.
