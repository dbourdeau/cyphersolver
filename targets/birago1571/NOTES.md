# Lodovico Birago → Duke of Nevers, 5 April 1571, BnF Français 3252 — ff36r–37r

Status: no write-up of our own (result by George Lasry, presented on docs/birago1571.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3252 — ff36r–37r): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 3/3 pages transcribed; 3/3 cipher pages deciphered in part
- Ciphertext-only: No
- Sender: Lodovico Birago
- Recipient: Duke of Nevers
- Date: 5 April 1571
- Key: 60 symbols: 56 letter signs, 1 word sign, 3 nulls
- Ciphertext: 923 elements transcribed, 805 identified (87.2%)
- Contents: Birago reports delayed infantry pay and troop movements, private diplomatic conversations, dealings over Finale and Savona, religious arrests, and a legal dispute.
- Method category (our classification): read after matching with key from external sources; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3252 — ff36r–37r
Contents: Birago reports delayed infantry pay and troop movements, private diplomatic conversations,
dealings over Finale and Savona, religious arrests, and a legal dispute.
3/3 pages transcribed; 3/3 cipher pages deciphered in part
Ciphertext-only: No
Sender: Lodovico Birago
Recipient: Duke of Nevers
Year: 5 April 1571
Key: 60 symbols: 56 letter signs, 1 word sign, 3 nulls
Ciphertext: 923 elements transcribed, 805 identified (87.2%)
Key elsewhere: Different volumes: Français 4702 f37 and Français 3251. Cryptiana’s Ceppo–Nevers
key. · Source · Cryptiana: Ceppo–Nevers key
Interlinear plaintext: Interlinear plaintext above the cipher signs, clearly visible in the native
manuscript scans. ·
Gallica 5 April1571 letter, ff36r–37r
· Source

Manuscript lines
f36r, upper cipher block
f36r, lower cipher block
f36v, upper cipher block
f36v, middle and final cipher blocks

f37r, final cipher lines
Excerpt and Translation
Excerpt
f36r, three complete cipher lines 7–9
…tempo che io ui dico questo il ? hauendomi riferto l'ho rimandato a Turino per uedere se li e
posible di cauarne qualche particolarita, ma la E.sa Vos…
Translation
…the time when I tell you this. The ? having reported it to me, I sent him back to Turin to see whether he
could obtain some details, but Your Excellency…
```

## Links

- <https://cryptiana.web.fc2.com/code/nevers.htm#BnFfr4702>
- <https://gallica.bnf.fr/ark:/12148/btv1b9060232m/f37.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b9060232m/f37.item> — image 37 is the letter itself, f36r (the report labels this link as the Fr. 4702 key)
- <https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9060232m/f37/full/1600,/0/default.jpg> — image checked in the spot-check

## Images

- `lasry_p132_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p132_2.png, p133_3.png, p133_4.png, p133_5.png, p133_6.png, p134_7.png, p134_8.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9060232m/f37/full/1600,/0/default.jpg
- Folio matches the report: yes; cipher present: yes
- What we checked: Canvas 37 shows f36r of the letter (Italian, "Il sig. Biagio..."), with cipher blocks identical to his crops; faint letter-by-letter interlinear visible over the signs, but I did not decode lines 7-9 sign by sign
- Verdict: **partly confirmed** (method read after matching with key from external sources, extent partial). The check is a sample, not a re-solution.
- Notes: Key matched from fr. 4702 f37 / fr. 3251 and the Cryptiana Ceppo-Nevers key; 87.2% identified. His meta labels the btv1b9060232m link as fr. 4702 key, but it is the letter itself.

## Notes and corrections

Gallica btv1b9060232m image 37 is the letter (f36r), not the Fr. 4702 key the report labels it as. Sibling of [targets/birago](../birago/NOTES.md) (Fr. 3251).

## Verification 4, 23 Oct 2026

The profile marks this document read, but its texts entry names no file. The reading is George Lasry's ("BnF cipher
research", 10 Oct 2026); the repository holds only his entry with one excerpt and its translation (`lasry_entry.md`), and
NOTES, README and the folder give no fuller text. His decryption is his to publish, so the entry stays an **external
pointer** to his decipherment, with a note saying so; it is not scored or reviewed here.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/56_francais-3252-ff36r37r.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/`. The page shows it at the top.
Measured: whole text 0.993 (v10_relabel.measure); deciphered passages alone 1.0. His report: 3/3 cipher pages deciphered in part. Outcome: read in part. He translates only the excerpt (`lasry/report/translation_excerpt.md`); no full translation.

## Remaining gaps

- ff36r-37r: 118 of 923 transcribed elements unidentified - blocker: no-key-material; no value in the Ceppo-Nevers key (Français 4702 f37, Français 3251) as he matched it.

## Escalation

- [x] siblings: neighbouring items of the volume belong to Lasry's BnF survey; his report uses what he found
- [x] clear-pages: the plaintext he names in his report (interlinear, margin or same-volume decipherment) is the material the key came from
- [x] known-keys: Lasry's reconstructed key is the key used; shown on the page
- [x] print: only the editions his report cites; none closes the unread groups (24 Oct 2026)
- [n/a] key-rebuild: the key reconstruction is George Lasry's, not this project's work
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them

## Independent verification (22 Dec 2026, Jakub Frąckiewicz)

- AI-assisted blind verification (`Gemini Helium High`, orchestrated by `Gemini Neon`; no human palaeographer check) against BnF OpenAPI IIIF v3 scans of Français 3252, ff. 36r–37r (`ark:/12148/btv1b9060232m`, canvases `f37` and `f38`, returned at 4296 × 2920 px).
- Blind transcription saved before opening any existing `targets/birago1571/` file: `verification_kubafracek/blind_transcription.txt` (LF SHA-256: `c161a54ff7320ad1491887831ec13abc257ebcc41293d0d50aa8ac97d0243149`, protected by `.gitattributes` `-text`). Note: the blind order rests on our own record, since the digest is first published together with the result in this PR.
- Script-verified results (`verification_kubafracek/compare_blind_kubafracek.py`): 28 cipher lines / 932 tokens (vs 923 reported by Lasry, +9) / 59 unique base signs (vs 60 reported, −1); 908 / 932 (97.4%) mapped through `lasry/report/images/key_2.png`. Strict single-value `key_2.png` replay aligned against the bold deciphered spans in `lasry/report/readable.md` yields **708 / 797 = 88.8%** (`f36r`: 436 / 494 = 88.3%; `f36v`: 243 / 268 = 90.7%; `f37r`: 29 / 35 = 82.9%).
- Nearly all single-character replay differences stem from visual polyphones (`≠` = `o`/`t`, single-bar `θ-` = `f` vs double-bar `θ=` = `r`, `b` = `s`/`l`/`m`, `Bbar` = `t`/`r`, `x` = `l`/`b`, plain `8` = `et`/`a`). Adjudication confirms Lasry's reading and notes extra readable cipher text omitted or left as `?` in `readable.md` (notably `f36r.2.10` after *non se* up to `◇`, `f36r.2.7` plain `8` between *il* and *hauendomi*, the unread signs `2 7` / `4 7` / `ng` in `f36v.1.6`, where `readable.md` already has *come noi*, and `f37r.1.1` 16 tokens before *et di subito sarebe*).
- Full report, crosswalk, mismatch table, and doubts: [verification_kubafracek/report.md](verification_kubafracek/report.md). Existing scores, readings, and files are unchanged.
