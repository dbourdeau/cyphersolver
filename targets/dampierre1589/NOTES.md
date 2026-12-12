# Dampierre → Duke of Nevers, 5 November 1589, BnF Français 3414 — Dampierre, ff125r–125v

Status: no write-up of our own (result by George Lasry, presented on docs/dampierre1589.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3414 — Dampierre, ff125r–125v): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 2/2 pages transcribed; Deciphered
- Ciphertext-only: No
- Sender: Dampierre
- Recipient: Duke of Nevers
- Date: 5 November 1589
- Key: 39 symbols: 33 letter signs, 6 in nomenclature.
- Ciphertext: 67 elements, 67 identified (100.0%).
- Contents: Dampierre reports news of the King of Navarre’s army and says the legates will arrive too late; he will not move without the Duke’s advice and command.
- Method category (our classification): key recovered based on adjacent plaintext; extent: complete

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3414 — Dampierre, ff125r–125v
Contents: Dampierre reports news of the King of Navarre’s army and says the legates will arrive too late; the
he will not move without the Duke’s advice and command.
2/2 pages transcribed; Deciphered
Ciphertext-only: No
Sender: Dampierre
Recipient: Duke of Nevers
Year: 5 November 1589
Key: 39 symbols: 33 letter signs, 6 in nomenclature.
Ciphertext: 67 elements, 67 identified (100.0%).
Interlinear plaintext: Interlinear plaintext on the same page, f125r. ·

Excerpt and Translation
Excerpt
f125r, complete first paragraph: three cipher rows with surrounding cleartext
f125r, complete closing, date and signature (cleartext)
Vous verrez, Monseigneur, par les nouvelles que vous envoye monsieur de Launay l'estat de l'armée du
Roy de Navarre. Les legats viendront trop tart je sera icy d'ou je n'y bougeray sans vostre aduis et
commandement. Si tost que nous aurons plus de nouvelles nous ne faudrons de vous en mander, sur
ce je prie Dieu. Monseigneur, qu'il vous doint en santé heureuse et longue vie. Ce 5 de Novembre
1589. Vostre bien humble et affectionné serviteur Dampierre
Translation
You will see, Monseigneur, from the news Monsieur de Launay sends you, the state of the King of Navarre’s
army. The legates will arrive too late. I will be here, from where I will not move without your advice and
instructions. As soon as we have further news, we shall not fail to send it to you. With that I pray to God.
Monseigneur, may He grant you a happy and long life in good health. 5 November 1589. Your very humble
and devoted servant, Dampierre.
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b525187326/f261.item> — Fr. 3414 f125r, image 261 (no link in the report)
- <https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525187326/f261/pct:5,10,90,18/2000,/0/default.jpg> — image checked in the spot-check

## Images

- `lasry_p082_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p083_2.png, p083_3.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525187326/f261/pct:5,10,90,18/2000,/0/default.jpg
- Folio matches the report: yes; cipher present: yes
- What we checked: f125r (canvas 261, ark found via repo sweep list): 56 ∇φ5ϥBR / HZ..mDfπσ / 95 B9Eσ / 51 / 94 -> les legats viendront trop tart je sera, codes 56/95/51/94 per his table; interlinear agrees
- Verdict: **confirmed** (method key recovered based on adjacent plaintext, extent complete). The check is a sample, not a re-solution.
- Notes: No Gallica link in dossier; fr. 3414 = ark btv1b525187326. Dated 5 Nov 1589 in clear, signed. Only 67 cipher elements.

## Notes and corrections

Fr. 3414 is Gallica ark btv1b525187326; the letter is image 261.

Verification of 11 Dec 2026 (issue #1895, ajbeling; AI agent, no person checked the images): the whole cipher of f. 125r (67 elements) was transcribed blind and deciphered with Lasry's key; every element agrees, no key change; f. 125v (address) not compared. Corrections to our project text: (1) the contents line copied from Lasry's metadata ("the cipher ends with advice and instructions") now reads "he will not move without the Duke’s advice and command"; (2) the clear-text closing is corrected from the image (openapi.bnf.fr, canvas 261) from "ne fauldrons" to "ne faudrons" and from "qu'il vous donne en santé" to "qu'il vous doint en santé". Lasry's verbatim files (lasry/report/, lasry_entry.md, lasry_excerpt_reading.md) keep his spellings as filed. The interlinear "dau" versus "d'ou" question was declined: "d'ou" stands (the same sign is o elsewhere).

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/32_francais-3414-dampierre-ff125r125v.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the
full Readable text by folio). The page now shows it at the top. Measured: whole text 0.991 (v10_relabel.measure),
deciphered passages 1.0. His status: 2/2 pages transcribed; Deciphered. Outcome: read. He translates the excerpt only
(`lasry/report/translation_excerpt.md`).
