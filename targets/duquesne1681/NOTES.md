# Abraham Duquesne → Seignelay, 25 September 1681; later letter in the same September correspondence, BnF NAF 22736 — Duquesne, ff137r–138r and144v

Status: no write-up of our own (result by George Lasry, presented on docs/duquesne1681.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (NAF 22736 — Duquesne, ff137r–138r and144v): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 4/4 pages transcribed; 4/4 pages deciphered
- Ciphertext-only: No
- Sender: Abraham Duquesne
- Recipient: Seignelay
- Date: 25 September 1681; later letter in the same September correspondence
- Key: 97 codes
- Ciphertext: 751 elements, 743 identified (98.9%)
- Contents: Duquesne discusses negotiations with the Tripolins, the return of enslaved French subjects and captured ships, vessels suitable for use as fire-ships, treaty provisions and naval affairs. The later letter states the obligation to retain the position until express orders arrive and the hope of ending the campaign advantageously.
- Method category (our classification): key recovered based on adjacent plaintext; extent: complete

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
NAF 22736 — Duquesne, ff137r–138r and144v
Contents: Duquesne discusses negotiations with the Tripolins, the return of enslaved French subjects and
captured ships, vessels suitable for use as fire-ships, treaty provisions and naval affairs. The later letter states
the obligation to retain the position until express orders arrive and the hope of ending the campaign
advantageously.
4/4 pages transcribed; 4/4 pages deciphered
Ciphertext-only: No
Sender: Abraham Duquesne
Recipient: Seignelay
Year: 25 September 1681; later letter in the same September correspondence
Key: 97 codes
Ciphertext: 751 elements, 743 identified (98.9%)
Interlinear plaintext: Interlinear plaintext on the cipher pages.
Gallica ff137r–138r
Gallica f144v

Excerpt and Translation
Excerpt
f144v, first three cipher lines
…muler nous sommes obligez de ne pas abandonner ce poste ni ces lieux sans les ordres
expres
Translation
…we are obliged not to abandon this post or these places without express orders.
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b10027296v/f261.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b10027296v/f276.item>
- <https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10027296v/f276/full/1400,/0/default.jpg> — image checked in the spot-check

## Images

- `lasry_p110_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p111_2.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10027296v/f276/full/1400,/0/default.jpg
- Folio matches the report: yes; cipher present: yes
- What we checked: f144v lines 1-3: interlinear reads "dissimuler, Nous sommes obligez de ne pas abandonner ce poste sans des ordres expres"; his excerpt has "ce poste ni ces lieux sans les ordres expres" - extra words vs the interlinear (resolved by AI-agent comparison, 12 Dec 2026 (issue #1942): row 3 of f. 144v carries the groups for "ni ces lieux sans les ordres expres" (35 | 52 32 | xxvij 13 [u] 37 | 72 | xxvj 32 | 43 | 13 37 29 5-grave 57 32), so Lasry's text follows the cipher and the clerk's interlinear is shortened ("ce poste sans des ordres expres"))
- Verdict: **partly confirmed** (method key recovered based on adjacent plaintext, extent complete). The check is a sample, not a re-solution.
- Notes: Signed Duquesne; note at foot dated 25 Sept 1681. Lower half of f144v is show-through of another cipher page. 98.9% identified, all 4 pages.

## Notes and corrections

Lasry's excerpt is fuller than the contemporary interlinear: he gives "ce poste ni ces lieux sans les ordres expres", the interlinear reads "ce poste sans des ordres expres". This is resolved by AI-agent comparison, 12 Dec 2026 (issue #1942): row 3 of f. 144v carries the groups for "ni ces lieux sans les ordres expres" (35 | 52 32 | xxvij 13 [u] 37 | 72 | xxvj 32 | 43 | 13 37 29 5-grave 57 32), so Lasry's text follows the cipher and the clerk's interlinear is shortened ("ce poste sans des ordres expres"). The small stroke over a figure changes its value (grave stroke: 3 4 = ne; 1 3 = de; 5 2 = que, as read by the reporter); a faint stroke over 34 of "terminer" in row 5 is also noted.

## Verification 5, 23 Oct 2026

The plain-bar sweep scored `lasry_entry.md`, George Lasry's report entry (metadata, one excerpt and its
translation), which is not a reading of the document. His full decryption (BnF cipher research, 10 Oct 2026) is not in
the repository and is his to publish; the contemporary interlinear decipherment is on the Gallica images only. The
entry stays an **external pointer** to his decipherment, with a note saying so; not scored or reviewed here.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/46_naf-22736-duquesne-ff137r138r-and144v.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/`. The page shows it at the top.
Measured: whole text 0.995 (v10_relabel.measure); deciphered passages alone 0.993. His report: 4/4 pages deciphered; 743 of 751 elements identified. Outcome: read. He translates only the excerpt (`lasry/report/translation_excerpt.md`); no full translation.
