# S2-01 PRIOR_ART v1.0, 22 Dec 2026 (quick check; internal)

Item: British Library Add MS 20620, letters in cipher from Cardinal Valenti (Secretariat of State, Rome) to the Archbishop of Myra, nuncio at Naples, 1744 to 1753. DECODE R8090 to R8145.

## Verdict

1. No published reading or key for this volume was found in the checks below. This is a quick check, not the full PRIOR-ART-CHECKLIST, and it does not clear the item for filing.
2. Two things weigh against calling the reading new. First, the volume itself holds 18th-century "decipherings" (BL catalogue), which I have not seen. Second, the DECODE records were created on 28 Aug 2024 by another DECODE user, who may hold unpublished work.

## Checks made

| # | Where | Query or page | Result | Tag |
|---|---|---|---|---|
| 1 | BL catalogue, searcharchives.bl.uk/catalog/040-002090951 | the record for Add MS 20620 | Scope note: "LETTERS in cipher, and decipherings of letters, of Card. Valenti to the Archbishop of Myra, while Papal Nuncio at Naples; 1 Jan. 1744-4 Sept. 1753. Ital. Paper. Quarto." No key described. No digitised content listed. | [sourced] |
| 2 | DECODE, de-crypt.org/decrypt-web/RecordsView/8142 (one record page, public metadata) | R8142 | Status N/A; cipher type unknown; symbol set numerical; no transcription; no key linked; inline cleartext and plaintext "No"; created 2024-08-28 by user "pabogi"; note says the manuscript has encrypted letters followed by plaintext letters in Italian. | [sourced] |
| 3 | DECODE metadata for all 56 records (file PH-C08-DL_S2_DECODE_metadata.csv, fetched by the download worker) | status and inline fields | All 56 status N/A; 16 "Inline Cleartext: Yes"; 0 "Inline Plaintext: Yes". | [sourced] |
| 4 | Local Cyphersolver checkout (as data) | grep for 20620, Gualterio, Valenti Gonzaga in catalogue.json, research/leads.json, targets/ | Add MS 20620 appears only in a BL catalogue harvest (research/venice_milan_print/bl_clean.json), with the same scope note. No target folder, no lead, no reading. Other Gualterio volumes are catalogued (for example Add MS 20504), none for this volume. | [measured] |
| 5 | Local Cyphersolver checkout | targets/nunzio1736/NOTES.md | A papal Secretariat cipher of 1736 (Rome to Madrid) is read there with a key of the same family (two-digit syllabary plus numbered nomenclator). The values quoted in those notes differ from ours, so it is not the same key. Positive control for the method: the search did find a related papal target. | [measured] |
| 6 | Cryptiana, cryptiana.blogspot.com/2021/12/papal-ciphers-from-16th-to-18th-century.html | page read through a summariser | Reports that Lasry, Megyesi and Kopal (Cryptologia vol. 45) studied Vatican archive ciphertexts and identified 16 keys. No mention of Valenti, Gualterio, Naples or Add MS 20620 was reported. | [sourced] |
| 7 | HistoCrypt 2022, ecp.ep.liu.se/index.php/histocrypt/article/view/401 | Lasry and Bonavoglia, "Deciphering a Short Papal Cipher from 1721" | A 1721 Brussels nuncio letter. Not this volume. | [sourced] |
| 8 | Web search | "Add MS 20620" Valenti Gualterio cipher; Bonavoglia Gualterio cifra; HistoCrypt 2025/2026 papal cipher Gualterio British Library; Gualterio nunzio Napoli cifre edizione | Only BL catalogue pages and the papers above came back. No edition or decipherment found. | [sourced] |

## NOT CHECKED

1. The full text of Lasry, Megyesi and Kopal, "Deciphering papal ciphers from the 16th to the 18th Century", Cryptologia 45 (2021): which 16 keys, and whether a Naples key of the 1740s is among them. Abstract-level only.
2. Whether DECODE holds a key record for the Naples nunciature under another name (a signed-in DECODE search was not made).
3. The "decipherings" inside Add MS 20620 itself, and the matching registers in the Vatican archive (Segreteria di Stato, Napoli), which may hold clear copies or minutes of the same letters.
4. Zenodo, GitHub (repos, code, issues, PRs), OSF, arXiv, OpenAlex and forums by shelfmark and names. Not run in this pass.
5. Printed editions of the Valenti to Gualterio correspondence and the Italian literature on the Naples nunciature of 1744 to 1753.
6. Tomokiyo's other Cryptiana pages on Vatican ciphers beyond the one page above.
7. A non-Anthropic prior-art check. Owed before any filing.

## Contamination note

The reader did not see any reading or key for this volume before or during the work. The only outside knowledge used was general: that papal ciphers of this period are numeric and mix syllables with a nomenclator. The 1736 Spain notes in the Cyphersolver checkout were opened only after the key was frozen and the decode run.

AI-checked; no person has checked this by hand.
