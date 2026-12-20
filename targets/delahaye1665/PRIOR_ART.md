# Prior Art & Repository Overlap — `delahaye1665`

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
- **Round-2 gloss search:** Per tasking instructions, the Round-2 search across surrounding Colbert volumes for additional primary clerk glosses is not repeated here; see sibling PR #2839 (`delahaye1666/NOTES.md`) for the 7 additional primary clerk glosses verified directly on BnF MS Mélanges de Colbert 144, fols. 483r–484v (`b=e`, `59/60/61=null`, `83=Candie`, `87¨=ou`, `99¨=qui`), which are carried directly into `key.tsv`.
