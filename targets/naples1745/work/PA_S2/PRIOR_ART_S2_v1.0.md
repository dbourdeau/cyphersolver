# PA-S2 PRIOR ART v1.0, 22 Dec 2026 (internal)

Item: British Library Add MS 20620, letters in cipher of Cardinal Silvio Valenti Gonzaga (Secretary of State, Rome) to Luigi Gualterio, Archbishop of Myra, nuncio at Naples, 1744 to 1753. DECODE R8090 to R8145 (56 records). Task PA-S2, Code Breaking, P-CIPHER. Follows the project PRIOR-ART-CHECKLIST order. No key values in this file. Nothing sent, posted or published.

## 1. Verdict

1. [sourced] NOT FOUND: no published reading, edition or key for any letter of Add MS 20620 turned up in any source checked below. Every source that could find one returned its positive control.
2. [sourced] The verdict does not clear the item for filing. Two outside blockers remain:
   1. The BL says the volume itself holds "decipherings of letters". Neither the online catalogue nor the printed 1875 catalogue gives their folios, and none appear in the 101 DECODE images (RESULT_v1.0 s. 2.3).
   2. The full text of Lasry, Megyesi and Kopal, Cryptologia 45 (2021) could not be read. The publisher returned 403. The DiVA copy hit an Anubis bot check. A permission prompt for one WebFetch timed out. NOT CHECKED.
3. [sourced] New for the main session: the Gualterio papers have two sibling series that may hold the same texts in clear. These are the 24 volumes of Valenti's despatches (Add MS 20591 to 20614) and the nuncio's drafts "to be written in cipher, or in answer to letters in cipher" (Add MS 20634 to 20635). Neither has been seen. They are a plaintext route for checking our readings, and a risk if a historian has already used them (s. 4).
4. [measured] Cyphersolver already holds this volume as unvetted lead 11326, state "held": "The British Library says the volume holds decipherments." No reading is held there. The lead's title wrongly calls the nuncio "Giuseppe" Gualterio. The BL record says Luigi.

## 2. Checks, per item

Key: KNOWN = a reading or key for this volume is published; PARTLY = a related key or reading is published, or the source holds the same text in another form; NOT FOUND = searched with a working positive control, nothing found; NOT CHECKED = could not be searched.

| # | Source | Query / page | Verdict | Short quote (<15 words) or result | Positive control |
|---|---|---|---|---|---|
| 1 | BL catalogue JSON, searcharchives.bl.uk/catalog/040-002090951.json | the Add MS 20620 record, every field | PARTLY (decipherings exist in the volume; no folios given) | "LETTERS in cipher, and decipherings of letters, of Card. Valenti" | Same API returned the parent record and 5 neighbour records (Add MS 20617-20621) |
| 2 | BM, *Catalogue of Additions to the MSS 1854-1860* (1875), Internet Archive OCR, p. 206 | the entry for 20,620 | PARTLY (same wording as BL online, no folios) | "Letters in cipher, and decipherings of letters, of Card. Valenti" | The same OCR gives folio-level detail for Add MS 20621 ("ff. 1, 5, 7"), so the catalogue gives folios where it has them |
| 3 | BL catalogue, Add MS 20591-20614 (036-002090920) | the despatches series | PARTLY (likely clear despatches of the same years; not seen) | "DESPATCHES of Card. Silvio Valenti ... Twenty-four volumes" | found via the parent record's hierarchy |
| 4 | BL catalogue, Add MS 20634-20635 (036-002090968) | the nuncio's cipher drafts | PARTLY (the other direction of the cipher line, in clear; not seen) | "to be written in cipher, or in answer to letters in cipher" | as 3 |
| 5 | DECODE public list search (de-crypt.org/decrypt-web/RecordsList, cmd=search) | "Add MS 20620"; "Valenti"; "Gualterio"; "Napoli"; "Naples"; "pabogi"; "Pope"; "Papal"; pages of "Add MS 20" (640 rows) | NOT FOUND (no key or decrypted record for the volume or the Naples nunciature) | 56 records R8090-R8145, all status N/A, type Cipher | "Add MS 20681" returned its 10 known records, including key R8371 |
| 6 | DECODE, BL Gualterio volumes on DECODE | Add MS 20359, 20360, 20361, 20443, 20563, 20620, 20681 | PARTLY (one key in the family, for a different correspondent and system) | only key: R8371, Add MS 20681 (Furietti to Gualterio, 1746-47) | as 5 |
| 7 | DECODE record page R8142 | public metadata | NOT FOUND (no key or transcription linked) | "Created by: pabogi"; Owner 243; created 2024-08-28; access "Authentication required" | page renders full metadata |
| 8 | DECODE associated records and documents for R8090 and R8142 | AssociatedRecordsList / DocumentsList | NOT CHECKED (302 to sign-in) | needs Malcolm's DECODE sign-in | n/a |
| 9 | DECODE, Naples keys of the period | rows with Naples and 1730-1769 | PARTLY (keys exist, but for the Neapolitan court, not the papal line) | BL Add MS 32297 keys (Fogliani 1755, San Severino 1757, Tanucci 1757-66) | n/a |
| 10 | Lasry, Megyesi, Kopal, "Deciphering papal ciphers from the 16th to the 18th Century", Cryptologia 45 (2021), doi 10.1080/01611194.2020.1755915 | full text: which keys, any Naples 1740s | NOT CHECKED (full text); abstract read | abstract: "we were able to recover most of the keys" | Semantic Scholar and OpenAlex returned the record and abstract |
| 11 | Cyphersolver targets built on Lasry's papal keys (fresh shallow clone, HEAD 87e8c02, 22 Dec 2026 13:19 UTC) | NOTES of targets naming nuncio / Segreteria, 1730-1760 | PARTLY (18th-c. Lasry keys on record are other nunciatures) | nunzio1718 (Spagna 364D), nunzio1736 (Spagna 423), acciaiuoli1757 (Portogallo 117) | grep found these known papal targets |
| 12 | Cryptiana (Tomokiyo), "Papal ciphers from 16th to 18th century" (Dec 2021) | whole post | NOT FOUND (no Naples, Valenti, Gualterio) | "identified no less than 16 keys" | page loaded; names the Lasry paper |
| 13 | Cryptiana, "George Lasry's paper on syllabic cipher" (Jul 2024) | whole post | NOT FOUND | "breaking ten ciphertexts (including five with known keys)" | page loaded |
| 14 | Cyphersolver lead 11326 vetting (research/leads.json) | Tomokiyo GL.htm and italian.htm, earlier grep | NOT FOUND (second-hand) | "No Naples, Valenti or Gualterio entry on GL.htm, italian.htm" | lead record found by shelfmark grep |
| 15 | HistoCrypt 2019 and 2020 (full proceedings PDFs) and 2023 (issue 77 PDF) | grep Napl, Napoli, Gualterio, Valenti, Myra | NOT FOUND | 2019: only "Valentin Montmirail"; 2023: Naples hits are unrelated (Porta, viceroy) | grep hits on unrelated names show the text layer works |
| 16 | HistoCrypt 2021 (issue 15) and 2022 (issue 49) | article title lists (19 and 23 items) | NOT FOUND | only papal item: Lasry and Bonavoglia, "Deciphering a Short Papal Cipher from 1721" | the 1721 paper is listed |
| 17 | Lasry and Bonavoglia 2022 (HistoCrypt, 1721) | full text | NOT FOUND (Brussels nuncio 1721) | "Source: ASV - Arch. Nunz. Colonia / 5" | n/a |
| 18 | HistoCrypt 2024 (DSpace Tartu collection) | title list | NOT FOUND in 20 of 33 titles; 13 not seen | "Deciphering Historical Syllabic Ciphers" has no papal case (s. 19) | listing returned 20 titles |
| 19 | Lasry, "Deciphering Historical Syllabic Ciphers", HistoCrypt 2024 | full text via WebFetch summary | NOT FOUND | no mention of papal, Vatican, nuncio, Naples (summariser) | listed its 10 cases (Milan 1457 to Dresden 1813) |
| 20 | HistoCrypt 2025 (DSpace Tartu collection) | title list (20 entries) | NOT FOUND | papal items: Antonio Elio (16th c.) only | listing returned 20 titles |
| 21 | Zenodo API, explicit AND | "20620" AND Gualterio; Gualterio AND cipher; Gualterio AND (cifra OR cifre OR deciphered); "Valenti Gonzaga" AND (cipher OR cifra); Valenti AND Gonzaga AND (cipher OR cifra OR nunzio); nuncio AND Naples AND cipher; Napoli AND nunzio AND (cifra OR cipher); Naples AND (1745 OR 1746 OR 1752) AND cipher; "Add MS 20620"; "Archbishop of Myra"; "decode" AND R8142; Lasry AND papal | NOT FOUND (all 0) | "Gualterio" alone: 3 unrelated hits | Carafa AND cipher = 2 (1625 nuncio paper); papal AND cipher AND nuncio = 3; Lasry AND cipher = 9 |
| 22 | GitHub repositories | Gualterio; papal cipher | NOT FOUND (0) | n/a | code search below finds cyphersolver files |
| 23 | GitHub issues (is:issue) and PRs (is:pr) | Gualterio; Valenti Gualterio; 20620; R8142; Naples nuncio cipher | NOT FOUND for this volume | Gualterio hits are Botti 1710 (#799, #824, #880, #925) and Furietti 1747 (PR #1931) | Gualterio is:pr found PR #1931 (Add MS 20681) |
| 24 | GitHub code | "Add MS 20620"; Gualterio Valenti cipher | PARTLY (lists only) | cyphersolver sweep logs, COVERAGE.md, leads; NoAutopilot/cipher-lab catalogue TSV | nunzio1736 code search = 61 files |
| 25 | AI-agent repo NoAutopilot/cipher-lab (shallow clone, HEAD 5ef8e65, 22 Dec 2026 13:08 UTC) | ciphers/bl-gualterio-1700 | NOT FOUND (catalogue level only) | lists 20620 as "with decipherings"; "No leaf images" | the folder holds the 20582 key-book list |
| 26 | Cyphersolver repo (fresh clone) | 20620, R8090, R8142 | NOT FOUND (no reading); lead held | COVERAGE.md: "45 of 55 records unseen" | grep finds lead 11326 and the furietti1747 target |
| 27 | OSF (SHARE index API) | Gualterio; Valenti Gonzaga; nuncio Naples cipher | NOT FOUND (0) | n/a | "cipher" = 151 hits |
| 28 | arXiv API | all:Gualterio; abs:papal AND abs:cipher | NOT FOUND (0) | n/a | abs:historical AND abs:cipher = 20 (Segmenting Numerical Substitution Ciphers) |
| 29 | OpenAlex | Gualterio nunzio Napoli; Luigi Gualterio nunziatura; Valenti Gonzaga Gualterio; Valenti Gonzaga segretario di stato cifra; papal cipher nuncio Naples; nunziatura di Napoli Benedetto XIV; Benedict XIV Tencin correspondence Morelli | NOT FOUND for this cipher | nearest: Pacheco 2025 on Fogliani's Neapolitan cipher of 1747 (s. 30) | "papal ciphers Lasry" returned the 2021 paper first |
| 30 | Pacheco, "Estudio de la cifra y contracifra ... Fogliani ... en 1747", Estudios Románicos 34 (2025) 127-135 | full text | NOT FOUND (Naples court cipher, a three-digit nomenclator; not the papal line) | "cardenales Valenti (260)" is one of its code entries | n/a |
| 31 | Web search (several engines' results) | "Add MS 20620"; Gualterio arcivescovo di Mira nunzio Napoli cifra; Valenti Gonzaga cipher nuncio Naples HistoCrypt; Treccani "Gualterio, Luigi"; AAV Segreteria di Stato Napoli 1745 cifre | NOT FOUND | only BL catalogue pages, SNAC, catholic-hierarchy | "Add MS 20620" query returned the BL record first |
| 32 | Editions: Benedict XIV to Tencin (ed. Morelli); Naples nunciature 1744-53 (ASV/AAV Segr. Stato, Napoli); studies of Luigi Gualterio | OpenAlex and web search | NOT CHECKED in print | no online edition of the 1744-53 Naples nunciature found | n/a |
| 33 | Schmeh's blog, Lasry's 2019 Vatican challenge | whole post | NOT FOUND | "Vatican nuncio in France on March 14, 1625" | page loaded |
| 34 | DiVA (Uppsala) open copy of the 2021 papal paper, listed by Unpaywall | urn:nbn:se:uu:diva-429019 | NOT CHECKED (Anubis bot check) | n/a | n/a |

## 3. Where in Add MS 20620 are the "decipherings"?

1. [sourced] Not stated in any public source found. The online record gives no folios and no digitised content ("Digitised Content" empty). The 1875 printed catalogue entry is one line with no folio list.
2. [sourced] The DECODE note on R8142 says the encrypted letters are "followed by plaintext letters in Italian". The 16 records marked "Inline Cleartext: Yes" carry clear words inside the cipher, not decipherings (RESULT_v1.0 s. 2.3).
3. [derived] So the decipherings are most likely leaves that DECODE did not photograph, perhaps after each cipher letter, as the DECODE note suggests. This is a guess, not a finding. Only the BL (folio list or reading room) can settle it. Sibling volume Add MS 20681 has the same catalogue wording, and Cyphersolver's furietti1747 notes say DECODE's photographs there "show none" either.

## 4. What this means for the S2_01 lead

1. [derived] There is no published key or reading for the Rome to Naples line of 1744 to 1753 in the sources searched, and no DECODE key for it. The ciphertext-only key in S2_01 may be the first on record. It stays a lead until items 2.1 and 2.2 of the verdict are closed.
2. [derived] Contamination: none of the sources found holds this key or text. The 18th-century Lasry keys on record (Spain 1718, Spain 1736, Portugal 1758) are other nunciatures. RESULT_v1.0 says S2_01 met the 1736 key only after its freeze.
3. [derived] Furietti's key (R8371) is a different system by structure: four-digit codes beginning with 5 and the figure 4 for nulls (cyphersolver targets/furietti1747/NOTES.md). S2_01 has 9xxx codes and a terminator digit. I did not compare values: the S2_01 key file is INTERNAL and outside this brief. A scripted overlap count by the main session is owed before filing.
4. [derived] Add MS 20634 to 20635 (nuncio's drafts for cipher) and Add MS 20591 to 20614 (despatches) may give clear text for the same dates. They are the best outside check after the in-volume decipherings, and need the BL reading room or BL imaging.

## 5. For Malcolm: HathiTrust / Google Books phrases

1. "Add. MS. 20620" and "Add. 20620" (with and without "Gualterio")
2. "Gualterio" "nunzio" "Napoli" "cifra"
3. "lettere in cifra" "Valenti" "Napoli"
4. "Valenti Gonzaga" "Gualterio" "nunziatura"
5. "arcivescovo di Mira" "nunzio" "Napoli"
6. "Luigi Gualterio" "nunzio" (biography; any study using the BL papers)
7. "Gualterio papers" "British Museum" (any historian who used Add MS 20584-20686)
8. "nunziatura di Napoli" "1745" or "1746" "cifra"
9. "Benedetto XIV" "Gualterio" "Napoli" "lettere"
10. "Deciphering papal ciphers from the 16th to the 18th" full text: is any Naples key of the 1740s among its keys (Tables of keys and sources)?

## 6. NOT CHECKED (open)

1. Full text of Lasry, Megyesi and Kopal 2021 (403 at the publisher, Anubis at DiVA, a WebFetch permission prompt that timed out).
2. DECODE signed-in views: associated records and documents for R8090 to R8145; whether owner 243 ("pabogi") has an unpublished transcription or key.
3. HistoCrypt 2024: 13 of 33 titles not listed. Full text of HistoCrypt 2021, 2022 and 2025 papers not grepped (titles only). HistoCrypt 2018 not checked.
4. Printed editions and Italian literature on the Naples nunciature, 1744 to 1753, and on Luigi Gualterio (s. 5).
5. AAV Segreteria di Stato, Napoli registers for 1744 to 1753 (the Rome-side minutes and cipher registers).
6. The BL folio list for the decipherings in Add MS 20620.
7. A non-Anthropic prior-art check (Perplexity / GPT / Gemini / Grok). Owed before filing.
8. Re-check on filing day.

## 7. Evidence kept

Saved copies of third-party pages are not held here. Sources: British Library catalogue, Add MS 20620 https://searcharchives.bl.uk/catalog/040-002090951 ; parent fonds Add MS 20584-20686 https://searcharchives.bl.uk/catalog/032-002090911 ; Add MS 20591-20614 https://searcharchives.bl.uk/catalog/036-002090920 ; Add MS 20634-20635 https://searcharchives.bl.uk/catalog/036-002090968 ; BM Catalogue of Additions to the MSS 1854-1860 (1875), p. 206 (Internet Archive OCR; no URL recorded) ; DECODE public list search https://de-crypt.org/decrypt-web/RecordsList ; Zenodo records API https://zenodo.org/api/records ; Tomokiyo, Cryptiana, papal cipher posts (no URL recorded) ; repository clones https://github.com/dbourdeau/cyphersolver and https://github.com/NoAutopilot/cipher-lab .

AI-checked; no person has checked this by hand.
