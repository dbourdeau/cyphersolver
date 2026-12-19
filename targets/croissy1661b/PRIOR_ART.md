# Prior Art & Repository Overlap Check — `croissy1661b`

**Target:** Charles Colbert de Croissy to Jean-Baptiste Colbert (`Monsieur mon frere`)
**Archive & Shelfmark:** Bibliothèque nationale de France (BnF), MS Baluze 178 (`ark:/12148/btv1b9001581s`)
**Target Leaves:** `f324`–`f327` (fols. 135v–137r), Rome, 17 January 1661 — 57 cipher-bearing lines, 601 numeric code groups (129 distinct codes), framed by clear opening `f323` (fol. 135r, `a Rome ce 17e Januier 1661`) and signed clear close `f328` (fol. 137v, signed `Colbert`).
**Sibling Target:** `targets/croissy1661` (PR #2822, `f309`–`f310` and `f314`–`f315`, fols. 128r–v and 130v–131r, Jan 1661).

**IIIF v3 Links (BnF Gallica):**
- `f323` (clear opening, fol. 135r): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f323/full/2000,/0/default.jpg`
- `f324` (cipher leaf, fol. 135v): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f324/full/2000,/0/default.jpg`
- `f325` (cipher leaf, fol. 136r): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f325/full/2000,/0/default.jpg`
- `f326` (cipher leaf, fol. 136v): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f326/full/2000,/0/default.jpg`
- `f327` (cipher leaf, fol. 137r): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f327/full/2000,/0/default.jpg`
- `f328` (signed clear close, fol. 137v): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9001581s/f328/full/2000,/0/default.jpg`

---

## 1. Live `cyphersolver` Repository Overlap (Checked 19 Dec 2026)

Checked against live `origin/main` HEAD `10b6e5bce2494d2f902a41d96afa4238842b3729`:
- **`docs/catalogue.json`**: 0 matches for `Baluze 178`, `btv1b9001581s`, `17 janvier 1661`, `f.135`, or `croissy1661b`.
- **`research/leads.json`**: 0 matches for `Baluze 178`, `btv1b9001581s`, or `croissy1661b`.
- **`targets/` & open PRs**: 0 overlap. Sibling PR #2822 (`targets/croissy1661`) covers only `f309`–`f310` and `f314`–`f315` and explicitly excludes `f324`–`f327`.
- **Repository verdict:** **CLEAR** (no overlap).

---

## 2. Prior Publication & Key Credit — S. Tomokiyo (Cryptiana) & Sibling PR #2822

- **Base Key:** S. Tomokiyo, *Ciphers of Louis XIV (Part 0)*, Cryptiana (`https://cryptiana.web.fc2.com/code/louisxiv0.htm`), **Colbert–Croissy Cipher (1660–1661), `DE=91`** (`louisxiv_0croissy1660.png`). Full credit for the base key belongs to **S. Tomokiyo (Cryptiana)**.
- **Sibling Key:** `targets/croissy1661/key.tsv` (PR #2822, 176 entries: Tomokiyo's base chart plus 16 primary-glossed extensions from sister leaves of BnF Baluze 178).
- **Coverage of Target Leaves on Cryptiana:**
  - **`f.135v` (`f324`):** S. Tomokiyo prints only a **9-word opening snippet** (`f.135 ("Monsieur le Cardinal Antoine et l'ambassadeur eussent renouvele ...")`).
  - **`f.136r–137r` (`f325`–`f327`):** **0 words** published on Cryptiana.
- **New Primary Key Extensions Confirmed Here (8 codes):** Direct visual inspection of 45 glossed sister leaves in BnF Baluze 178 confirmed 8 additional codes from contemporary interlinear glosses (`52=b`, `77=bu`, `194=su`, `300=vu`, `323=cardinal d'Este`, `372=lettre`, `394=ordre`, `435=tant`), raising `key.tsv` to **184 primary-grounded entries**. Four remaining unlisted codes (`129`, `364`, `368`, `371`) were not found on any inspected glossed leaf and are omitted from `key.tsv`.

---

## 3. Printed Editions & Secondary Literature Checked

- **BnF Gallica Catalogue:** `https://gallica.bnf.fr/ark:/12148/btv1b9001581s` — digital manuscript only, no published decipherment.
- **Catalogue des manuscrits de la Collection Baluze** (Auvray & Poupardin, 1921, `https://archive.org/download/cataloguedesmanu00baluuoft/cataloguedesmanu00baluuoft.pdf`) — calendars `17 janvier 1661 (fol. 135)` without printing the text.
- **Pierre Clément**, *Lettres, instructions et mémoires de Colbert* (Paris, 1861) & **Gabriel Hanotaux**, *Recueil des instructions: Rome* — no printed decipherment of the 17 January 1661 dispatch (`fols. 135v–137r`) located.

## 4. Overall Prior-Art Verdict

**PARTLY READ (9-word snippet on `f.135v` only):** Only a 9-word opening snippet of `f.135v` (`f324`) appears on S. Tomokiyo's Cryptiana page; no full transcription, decipherment, or translation of `f324`–`f327` (fols. 135v–137r) was found in `cyphersolver` or in print.
