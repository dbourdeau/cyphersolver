# Prior Art & Repository Overlap Check — `croissy1661c`

**Target:** Charles Colbert de Croissy to Cardinal Mazarin (`Monseigneur`; marginal docket `Duplicata de la l.re de V.E. du 17.e Januier 1661`)
**Archive & Shelfmark:** Bibliothèque nationale de France (BnF), MS Baluze 178 (`ark:/12148/btv1b9001581s`)
**Target Leaves:** `f331`–`f334` (fols. 138r–139v), Rome, 17 January 1661 — 39 cipher-bearing lines across `f331`–`f333` (538 numeric code groups, 130 distinct codes), with clear-text opening on `f331` ll. 1–13 and clear-text close on `f334` (fol. 139v).
**Sibling Targets:**
- `targets/croissy1661` (PR #2822: `f309`–`f310`, `f314`–`f315`, fols. 128r–v and 130v–131r, Jan 1661).
- `targets/croissy1661b` (PR #2828: `f324`–`f327`, fols. 135v–137r, 17 Jan 1661, Croissy to Jean-Baptiste Colbert).

**IIIF v3 Links (BnF Gallica):**
- `f331` (fol. 138r, clear opening + cipher L14–L24): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f331/full/1500,/0/default.jpg`
- `f332` (fol. 138v, cipher L01–L16, L20 + clear transition): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f332/full/1500,/0/default.jpg`
- `f333` (fol. 139r, clear transition + cipher L10–L20): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f333/full/1500,/0/default.jpg`
- `f334` (fol. 139v, clear-text close): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f334/full/1500,/0/default.jpg`

## 1. Live `cyphersolver` Repository Overlap (Checked 20 Dec 2026)

- **`targets/croissy1661c`**: HTTP 404 on live GitHub repository (`no existing target`).
- **Open PRs (100 open PRs checked)**: Only sibling PR #2822 (`croissy1661`, `f309`–`f315`) and PR #2828 (`croissy1661b`, `f324`–`f327`) touch BnF MS Baluze 178 / Croissy; neither covers `f331`–`f334` (fols. 138r–139v).
- **`docs/catalogue.json`**: 0 matches for `croissy1661c` or fols. 138r–139v.
- **Stop Rule (±20 canvases in BnF MS Baluze 178)**: No contemporary interlinear decipherment or clear-text copy of `f331`–`f334` sits within ±20 canvases (`f311`–`f354`); `f331`–`f333` are entirely unglossed cipher leaves.
- **Repository verdict:** **CLEAR** (no overlap).

## 2. Prior Publication & Key Credit — S. Tomokiyo (Cryptiana) & Sibling PRs #2822 / #2828

- **Base Key:** S. Tomokiyo, *Ciphers of Louis XIV (Part 0)*, Cryptiana (`https://cryptiana.web.fc2.com/code/louisxiv0.htm`), **Colbert–Croissy Cipher (1660–1661), `DE=91`**. Full credit for the base key belongs to **S. Tomokiyo (Cryptiana)**.
- **Sibling Key Used Unchanged:** `targets/croissy1661b/key.tsv` (PR #2828, 184 primary-grounded entries: Tomokiyo's base chart + 16 primary-glossed extensions from PR #2822 + 8 primary-glossed extensions from sister leaves of Baluze 178 verified in PR #2828). Used **unchanged** here; zero context-only values were added.
- **Coverage of Target Leaves on Cryptiana:** S. Tomokiyo lists `f.138` among the undeciphered pieces that his reconstructed `DE=91` key allows reading, and prints only its **opening words** (`f.138 ("que pour luy il ne jugeoit pas ...")`, 7 words). No further words of `fols. 138r–139v` (`f331`–`f334`) are printed or deciphered on Cryptiana.

## 3. Printed Editions & Secondary Literature Checked

- **BnF Gallica Catalogue:** `https://gallica.bnf.fr/ark:/12148/btv1b9001581s` — digital manuscript only, no published decipherment.
- **Catalogue des manuscrits de la Collection Baluze** (Auvray & Poupardin, 1921) — calendars the 17 January 1661 Rome letters in Baluze 178 without printing the cipher text.
- **Pierre Clément**, *Lettres, instructions et mémoires de Colbert* (Paris, 1861) & **Gabriel Hanotaux**, *Recueil des instructions: Rome* — no printed decipherment of `fols. 138r–139v` located.

## 4. Overall Prior-Art Verdict

**PARTLY READ (opening words of `f.138` only):** S. Tomokiyo (Cryptiana) names `f.138` as readable with his `DE=91` key and prints its first 7 words; the base key was extended by primary glosses in sibling PRs #2822 and #2828. No full transcription, decipherment, or translation of `fols. 138r–139v` (`f331`–`f334`) was found in `cyphersolver` or in print.
