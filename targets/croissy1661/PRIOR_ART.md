# Prior Art & Repository Overlap Check — `croissy1661`

**Target:** Charles Colbert de Croissy to Jean-Baptiste Colbert / Cardinal Mazarin  
**Archive & Shelfmark:** Bibliothèque nationale de France (BnF), MS Baluze 178 (`ark:/12148/btv1b9001581s`)  
**Target Leaves:**
- **Letter 1:** `f309`–`f310` (fols. 128r–128v), undated (just before 10 January 1661) — 37 cipher-bearing lines, 508 numeric groups
- **Letter 2:** `f314`–`f315` (fols. 130v–131r), Rome, 10 January 1661 — 28 cipher-bearing lines, 290 numeric groups  
*(Note: Later bare cipher leaves in the same volume, such as `f324`–`f327` / fols. 135v–137r, are excluded from this target folder.)*

**IIIF v3 Links (BnF Gallica):**
- `f309`: `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f309/full/2000,/0/default.jpg`
- `f310`: `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f310/full/2000,/0/default.jpg`
- `f314`: `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f314/full/2000,/0/default.jpg`
- `f315`: `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f315/full/2000,/0/default.jpg`

---

## 1. Live `cyphersolver` Repository Overlap (Checked 19 Dec 2026)

Checked against live `origin/main` HEAD `10b6e5bce2494d2f902a41d96afa4238842b3729` (2026-12-19T19:17:51Z):
- **`docs/catalogue.json`** (7,552 entries): 0 matches for `Baluze 178`, `btv1b9001581s`, `Colbert 1661`, `Retz 1661`. `Croissy` matches only one unrelated 1688 entry (`id: 8828`). `Chigi` matches only unrelated entries (`2371`, `4199`, `4744`, `4749`, `8782`, `8785`).
- **`research/leads.json`** (1,346 leads): 0 matches for `Baluze 178`, `btv1b9001581s`, or Croissy 1661 (`Chigi` matches only unrelated lead `2549`).
- **`targets/`** (1,571 folders) & **87 open PRs**: 0 matches for `Baluze 178` or `croissy1661`. (`targets/colbert` covers Mélanges de Colbert 127, 168bis, and 172 from 1665–1675 — a different series and cipher.)
- **Repository verdict:** **CLEAR** (no overlap).

---

## 2. Prior Publication & Key Credit — S. Tomokiyo (Cryptiana)

- **Source:** S. Tomokiyo, *Ciphers of Louis XIV (Part 0)*, Cryptiana (`https://cryptiana.web.fc2.com/code/louisxiv0.htm`; first posted 4 December 2017, Colbert section added 2021, last modified 7 December 2025).
- **Published Key:** S. Tomokiyo reconstructed and published the base key chart `louisxiv_0croissy1660.png` (**Colbert–Croissy Cipher (1660–1661), `DE=91`**) from glossed Roman-mission letters in BnF Baluze 178 (citing collective mission letters `f.79, f.84 [Modena, 10 Nov 1660], f.88, f.106, f.114, f.121 (undeciphered copy at f.126), etc.`). Full credit for the base key belongs to **S. Tomokiyo (Cryptiana)**.
- **Coverage of Target Leaves on Cryptiana:**
  - **`f.128` (`f309`–`f310`):** Does **not** appear on Cryptiana.
  - **`f.130` (`f314`):** Cited by S. Tomokiyo with **only a 5-word opening snippet** (`"la maladie du pape continue ..."`), without specifying recto vs. verso or printing the remainder of the dispatch.
  - **`f.131` (`f315`):** Does **not** appear on Cryptiana.
- **Key Extensions Beyond Tomokiyo's Chart:** 16 codes missing from or uncertain on `louisxiv_0croissy1660.png` (`53=d`, `114=gu`, `117=ha`, `123=ho`, `312=audience`, `314=advis`, `324=Cardinal Chigi`, `345=Espagne`, `350=estat`, `392=neveu`, `400=pape`, `411=quelque`, `414=Roy`, `422=raison`, `426=S. E.`, `431=sieur`), plus `73=bo`, were confirmed directly from contemporary interlinear glosses on sister `DE=91` leaves across BnF Baluze 178 (`f261`–`f487`).

---

## 3. Printed Editions & Secondary Literature Checked

- **BnF Gallica Catalogue:** `https://gallica.bnf.fr/ark:/12148/btv1b9001581s` — digital manuscript only, no full transcription or decipherment published.
- **Pierre Clément**, *Lettres, instructions et mémoires de Colbert*, Tome I (Paris, 1861) — cites Baluze 178 among its sources (`https://www.chateauversailles-recherche.fr/corpus/article727.html`); no printed decipherment of fols. 128r–v or 130v–131r found in indexed searches (note: full page-by-page inspection of Tome I p. 365 was not manually paged).
- **Gabriel Hanotaux**, *Recueil des instructions données aux ambassadeurs et ministres de France: Rome* (`https://books.openedition.org/efr/2014`) — no printed edition of these two cipher dispatches located.
- **NetDBA Biography of Charles Colbert de Croissy:** `https://www.alsace-histoire.org/netdba/colbert-charles-marquis-de-croissy/` — no text of these dispatches.
- **Exact-Phrase Web Search:** Exact-phrase query for the deciphered Latin quotation in Letter 2 (`"aegre patimur quod semper eximia virtus tua persecutionem patiatur"`) returned **0 matches** in print or online.

## 4. Overall Prior-Art Verdict

**PARTLY READ (5-word snippet only):** Only the 5-word opening of `f.130` (`"la maladie du pape continue ..."`) appears on S. Tomokiyo's Cryptiana page; no full transcription, decipherment, or translation of `f309`–`f310` (fols. 128r–v) or `f314`–`f315` (fols. 130v–131r) was found in `cyphersolver` or in print.
