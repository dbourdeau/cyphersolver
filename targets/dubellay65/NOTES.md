# Jean, cardinal Du Bellay → The Constable, Undated, BnF Français 3142 — Du Bellay, ff65–66

Status: no write-up of our own (result by George Lasry, presented on docs/dubellay65.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3142 — Du Bellay, ff65–66): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

Report slug: `dubellay1555b`.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 4/4 pages transcribed; 1/4 pages deciphered; 3 more in part
- Ciphertext-only: Yes
- Sender: Jean, cardinal Du Bellay
- Recipient: The Constable
- Date: Undated
- Key: 43 symbols
- Ciphertext: 851 elements,547 identified (64.3%)
- Contents: Du Bellay complains to the Constable about efforts to remove him from Rome and a dispute over the bishopric of Bazas.
- Method category (our classification): key recovered from ciphertext-only; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3142 — Du Bellay, ff65–66
Contents: Du Bellay complains to the Constable about efforts to remove him from Rome and a dispute over
the bishopric of Bazas.
4/4 pages transcribed; 1/4 pages deciphered; 3 more in part
Ciphertext-only: Yes
Sender: Jean, cardinal Du Bellay
Recipient: The Constable
Year: Undated
Key: 43 symbols
Ciphertext: 851 elements,547 identified (64.3%)
Gallica — f65r
Excerpt and Translation
Excerpt
f66r, cipher lines 10–12
à ses freres et aux gens de Burgos les raisons qui luy poisent sur le cueur il les veult payer de
bourdes [?] devant eulx pource [?]
Translation
To his brothers and the people of Burgos, the reasons that weigh on his heart; he wishes to fob them off with
tales [?] before them because [?].
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b9060320r/f68.item>

## Images

- `lasry_p034_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p034_2.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b9060320r/f68.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f65r: mixed clear/cipher, clear names "monsr le connestable", "pape Julio"; cipher sign set (#, /, ψ, ∞-like, ≡) matches his 43-sign table; f66r excerpt lines not decoded at this resolution
- Verdict: **partly confirmed** (method key recovered from ciphertext-only, extent partial). The check is a sample, not a re-solution.
- Notes: Only 64.3% identified, 1/4 pages fully deciphered. Clear text names Pope Julius (III), so the "undated" letter is 1550-55, consistent with slug 1555.

## Notes and corrections

Folder renamed from the report's slug dubellay1555b (ff. 65–66). The clear text names Pope Julius (III), which dates the letter 1550–55.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF, extracted with `research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the full Readable text by folio). The page shows it at the top. Measured: whole text 0.909 (v10_relabel.measure), deciphered passages 0.835 (bare ? counted as unread). His status: 4/4 pages transcribed; 1/4 pages deciphered; 3 more in part. Outcome: read in part.

## Blind shape check, questions for George Lasry (issue #1122, plate 153)

Brice Dudout (with Claude) put three doubtful places of f. 65r to a blind shape plate on 30 Nov 2026 (one sign per
question, thumbnails taken elsewhere in the same hand with no value shown, rule and criteria hashed before the thumbnails,
three hidden controls, 3 of 3 passed; the plate and hashes are with him, not in the repository). Recorded here by Claude
(AI agent) for Daniel Bourdeau, 5 Dec 2026, as questions only: no reading, key, count or class changes, and
`lasry/report/readable.md` is not edited. The shapes and the key image (`lasry_p034_1.png`) were not looked at here.
Credit, if used: "blind shape check, Brice Dudout, plate dubellay65-3011 (plate 153)".

- "a moy": the plain c is a separate shape from the c with a stroke; the value a of the sign rests on context only.
- "de France [?]": the double cross is a sign of its own (seen 3 times). Question for George Lasry: what is its value?
- "[?] des medecins": both signs are the small x, which is not in his table. Question for George Lasry: what is its value?

## Remaining gaps

- ff65r-66v: unread groups between the deciphered runs - blocker: no-key-material; left as George Lasry marks them; no other key or plaintext known; his decipherment is the only one
- 3 of 4 pages, deciphered in part: not transcribed or deciphered in full in Lasry's report - blocker: no-key-material; his report status says so; outside this project's work, no other key or plaintext known

## Escalation

- [x] siblings: neighbours belong to George Lasry's BnF survey; no sibling key found here
- [x] clear-pages: the report's pages and the manuscript on Gallica checked against his text; no further decipherment held
- [x] known-keys: Lasry's reconstructed key is the only key; shown on the page
- [x] print: no edition of the unread passages found
- [n/a] key-rebuild: the key reconstruction is George Lasry's, not this project's work
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them
