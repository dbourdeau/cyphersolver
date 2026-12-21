# Earlier work — `delahaye1665` (four letters of La Haye-Vantelet, 1665–1666, one cipher)

Credit for the key: S. Tomokiyo, Cryptiana (https://cryptiana.web.fc2.com/code/louisxiv0.htm), whose chart of the Colbert–De la Haye cipher is named there for these letters and quotes the opening words of each. Letters 3–4 were first submitted as `delahaye1666` (PR #2839).

## Letters 1–2 (Colbert 134bis)

**Verdict:** `PARTLY READ` (external prior art limited to two short opening snippets on Cryptiana; **0% repository overlap — CLEAR**).

## 1. Repository Overlap Check (`dbourdeau/cyphersolver`)

- Checked live `origin/main` (`10b6e5bce`), `catalogue.json`, `research/leads.json`, `targets/`, `research/`, and all open pull requests (100 open PRs on page 1, 0 on page 2): **zero overlap** for `delahaye1665` or BnF MS Mélanges de Colbert 134bis, fols. 693–709.
- **Sibling target:** Pull Request #2839 (`delahaye1666`, branch `willwilliams111:delahaye1666`, commit `ebf22d607287725afdcb00d7acf10e20a1f7b38f`, `read in part`, 92.4% token coverage) deciphers two later letters in the same Colbert–De la Haye cipher from BnF MS Mélanges de Colbert 138 (27 May and 11 June 1666). PR #2839 is untouched and cited here as the sibling target.

## 2. S. Tomokiyo (Cryptiana)

- **Source:** S. Tomokiyo, *Cipher of Colbert and De la Haye (1665–1667)*, Cryptiana (`https://cryptiana.web.fc2.com/code/louisxiv0.htm`; key chart at `https://cryptiana.web.fc2.com/code/louisxiv_0delahaye1667.png`).
- Tomokiyo reconstructed the 1665–1667 base key chart from contemporary interlinear clerk glosses on a later letter in BnF MS Mélanges de Colbert 144, fol. 483 (30 July 1667).
- On the same page, Tomokiyo explicitly lists **Mélanges de Colbert 134bis, f.693 and f.707** as **"undeciphered text"**, quoting only two brief opening snippets:
  - 23 December 1665 (fol. 693): `"je juge qui'l estoit des..."`
  - 25 December 1665 (fol. 707): `"le seul cle de plasir que j'ay de ..."`
- No full transcription, decryption, or translation of the 28 cipher-bearing pages (fols. 694v–705v and 707r–709r) appears on Cryptiana.

## 3. Historical Scholarship & Printed Editions

- **Özkan Bardakçı (2025):** *"La mission de Denis de La Haye-Vantelet à Constantinople (1665–1670)"*, *Dix-Septième Siècle*, 2025/2, n° 307, pp. 295–312 (`https://shs.cairn.info/revue-dix-septieme-siecle-2025-2-page-295?lang=fr`; full text behind Cairn paywall, checked via indexed search snippets and sibling `delahaye1666/PRIOR_ART.md`). Studies the diplomatic context of La Haye's 1665–1670 embassy using clear-text correspondence; no full decipherment or edition of the cipher passages in Mélanges de Colbert 134bis fols. 694v–709r is published.
- **Manuscript inspection:** Visual inspection of BnF Gallica IIIF v3 scans `f268`–`f287` (`ark:/12148/btv1b100356263`, fols. 692v–710r) confirms that neither Letter 1 (copy of 23 December 1665 to Louis XIV, fols. 693r–705v) nor Letter 2 (duplicata of 25 December 1665 to Colbert, fols. 707r–709v) carries contemporary interlinear clerk glosses or an accompanying clear-text decipherment in this volume.
- **Gloss search:** the search of surrounding Colbert volumes for glossed letters of this cipher was made for letters 3–4 (below); it found the 7 glosses on Colbert 144, fols. 483r–484v, which are in `key.tsv`.

## Letters 3–4 (Colbert 138)

**Target:** Denis de La Haye-Vantelet (French Ambassador to the Sublime Porte) to Jean-Baptiste Colbert
**Archive & Shelfmark:** Bibliothèque nationale de France (BnF), MS Mélanges de Colbert 138 (`ark:/12148/btv1b10035618k`)
**Target Leaves:**
- **Letter 1 (11 June 1666):** cipher on `fol. 438r` (`f443` right, 8 cipher lines, 159 tokens); cleartext opening on `fol. 437r–v` (`f442` right, `f443` left), cleartext continuation `f444`, dated and signed close on `fol. 439v` (`f445` left: `a Pera de Constantinople le 11e Juin 1666`, `De la Haye`).
- **Letter 2 (27 May 1666):** cipher on `fol. 441r` (`f446` right, 7 cipher lines), `fol. 441v` (`f447` left, 13 cipher lines separated by 5 cleartext lines), and `fol. 442r` (`f447` right, 3 cipher lines above dated/signed close `a Pera de Constantinople le 27e May 1666`, `De la Haye`); 23 cipher lines, 404 tokens.
- **Total:** 31 cipher-bearing lines, **563 cipher tokens** (110 distinct).

**IIIF v3 Links (BnF Gallica):**
- `f442` (clear opening Letter 1, fol. 437r): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10035618k/f442/full/2000,/0/default.jpg`
- `f443` (fol. 437v clear / fol. 438r cipher, Letter 1): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10035618k/f443/full/2000,/0/default.jpg`
- `f444` (clear cont., fols. 438v–439r): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10035618k/f444/full/2000,/0/default.jpg`
- `f445` (signed clear close Letter 1, fol. 439v): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10035618k/f445/full/2000,/0/default.jpg`
- `f446` (fol. 441r cipher, Letter 2): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10035618k/f446/full/2000,/0/default.jpg`
- `f447` (fol. 441v–442r cipher & signed close, Letter 2): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10035618k/f447/full/2000,/0/default.jpg`

---

## 1. Live `cyphersolver` Repository Overlap (Checked 19 Dec 2026)

Checked against live `origin/main` HEAD `10b6e5bce2494d2f902a41d96afa4238842b3729`:
- **`docs/catalogue.json`**: 0 matches for `La Haye`, `Vantelet`, `Colbert 138`, `btv1b10035618k`, or `delahaye1666`.
- **`research/leads.json`**: 0 matches for `La Haye`, `Colbert 138`, `btv1b10035618k`, or `delahaye1666`.
- **`targets/` & open PRs**: 0 overlap.
- **Repository verdict:** **CLEAR**.

---

## 2. Prior Publication & Key Credit — S. Tomokiyo (Cryptiana)

- **Base Key:** S. Tomokiyo, *Ciphers of Louis XIV (Part 0)*, Cryptiana (`https://cryptiana.web.fc2.com/code/louisxiv0.htm`), **Colbert–De la Haye Cipher (1665–1667)** (`https://cryptiana.web.fc2.com/code/louisxiv_0delahaye1667.png`), reconstructed from a glossed 30 July 1667 letter in **BnF MS Mélanges de Colbert 144**, fol. 483 (`ark:/12148/btv1b10035611f`). Full credit for the base key belongs to **S. Tomokiyo (Cryptiana)**.
- **Coverage of Target Leaves on Cryptiana:** S. Tomokiyo explicitly lists `Mélanges de Colbert 138`, fols. 437 and 441 as `"undeciphered text"` and prints only the 4–7 opening words of each cipher passage (`"il estoit a souhetter ..."` for 11 June 1666; `"me fist dire le ministre de la republique ..."` for 27 May 1666) to illustrate that his 1667 chart applies. No full decipherment is published on Cryptiana.

---

## 3. Secondary Literature & Archives Checked

- **Özkan Bardakçı (2025)**, *"Les ambassades tumultueuses de Jean et Denis de La Haye-Vantelet à la Sublime Porte. Une amitié confrontée aux guerres (1639-1670)"*, *Dix-Septième Siècle* 2025/2 (n° 307), pp. 295–312 (`https://shs.cairn.info/revue-dix-septieme-siecle-2025-2-page-295?lang=fr`): Indexed full-text snippets for footnotes `[78]`, `[79]` (`fol. 437v°`, 11 June 1666), `[80]` (`fol. 441r°`, misdated `24 juin 1666` by Bardakçı), and `[84]` (`fol. 438r°`, 11 June 1666) confirm that Bardakçı quotes **only cleartext lines** (for example, `"cet argent de leur bien gré, ainsi qu'il est veritable, ses pauvres capitaines s'imaginoient avoir le lendemain la permission de partir mais le caimacan..."` from `fol. 437v` cleartext) and publishes **zero decipherment** of the cipher passages.
- **±5 Leaves Visual Check (`f438`–`f452` of BnF MS Mélanges de Colbert 138):** All 15 consecutive Gallica openings (`f438` through `f452`, five openings before `f443` and five after `f447`) were downloaded and visually inspected via contact sheets. Zero contemporary clear copies and zero contemporary interlinear clerk glosses appear anywhere in `f438`–`f452`.
- **Sister-Volume Primary Gloss Sweep (`BnF MS Mélanges de Colbert 144`, `ark:/12148/btv1b10035611f`, fols. 483r–484v / `f497`–`f499`):** Direct visual inspection of the fully glossed 30 July 1667 De la Haye letter confirmed **7 additional primary-glossed codes** absent from Tomokiyo's chart (`b=e`, `59=null`, `60=null`, `61=null`, `83=Candie`, `87¨=ou`, `99¨=qui`).

---

## 4. Overall Prior-Art Verdict

**CLEAR** — No full decipherment or printed edition of the cipher passages on `BnF MS Mélanges de Colbert 138`, fols. 438r and 441r–442r (`f443`, `f446`, `f447`) has been published, and no contemporary clear copy or clerk gloss exists in the surrounding leaves (`f438`–`f452`).

## All four letters

| Source | Searched | Result |
|---|---|---|
| DECODE (de-crypt.org) | 21 Dec 2026, for Mélanges de Colbert 134bis, 138 and 144 and for De la Haye | No record of these letters or of the Colbert–De la Haye cipher. |
| S. Tomokiyo, Cryptiana (`louisxiv0.htm`) | read, 19–21 Dec 2026 | Key chart (from Colbert 144, f.483, 30 July 1667) used as the base key; names Colbert 134bis f.693/707 and Colbert 138 f.437/441 as undeciphered text readable with it, and quotes only their opening words. Credited in `profile.json`. |
| Originals of letters 1 and 2 | not looked for | Letter 1 is Colbert's copy of the dispatch to the King, letter 2 a duplicata. The originals (likely in the Archives des Affaires étrangères, Correspondance politique, Turquie) were not searched; if they carry a decipherment they would close the open codes. |
