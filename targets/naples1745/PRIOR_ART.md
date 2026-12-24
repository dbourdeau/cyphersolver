# PRIOR_ART: naples1745 (BL Add MS 20620), v1.1, 24 Dec 2026 (v1.0 of 23 Dec kept below, unchanged except where marked "updated 24 Dec")

## 0. Filing-day re-check, 24 Dec 2026 (FILE-NAPLES-PREP; times UTC)

Verdict on filing day: NOT FOUND, as far as checked. Nothing found is NOT FIRST: no reading, transcription, key or decipherment of any letter of Add MS 20620 was found anywhere. Each source that could have found one was run with a positive control.

| # | Source | Query | Date (UTC) | Result | Quotation / note |
|---|---|---|---|---|---|
| 1 | Cyphersolver, fresh shallow clone (`git clone --depth 1`, HEAD 5fcfb5c3f227787f44afb988b0e51548a7e56263, committed 2026-12-24T00:45:18Z) | script `scripts_filenap/grep_cs_v1.0.py` (lead workspace): `Add MS 20620`, Gualterio, Valenti, R8090-R8145 as record ids, Naples/Napoli within 80 characters of 174x/175x, over catalogue.json, research/leads.json, results.json, SOLVED_CATALOGUE.md, SOLVED_RANKING.md, CATALOGUE.md, RESULTS.md, decode_updates/queue.json and every target's NOTES.md, profile.json, README.md | 2026-12-24 00:57 | Lead only. research/leads.json lead 11326; research/COVERAGE.md and research/sweep_2026-12-18_decode_residue name the volume as unvetted. No target folder naples1745; no target names Add MS 20620; catalogue.json, results.json, SOLVED_* hold no entry for it. The number hits in catalogue.json are catalogue ids 8090 to 8145 of other entries (e.g. 8090 to 8095 are Spanish cipher-telegram files of 1923 to 1950), and the 10 target folders hit by the number pattern carry unrelated code numbers or none in the DECODE range (checked by grep extract, 24 Dec). | leads.json: "Cardinal Valenti (Rome) to Giuseppe Gualterio, nuncio at Naples: digit-string cipher letters, Add MS 20620 (55 DECODE records)". log_B.md: "Row w/o verdict (unvetted)." Positive control: the same grep finds Gualterio in catalogue.json (Botti 1710, Díaz de Arce 8684). |
| 2 | GitHub repositories (API, unauthenticated; `gh` token invalid) | Gualterio; Gualterio Valenti; 20620 Gualterio | 00:58 | 0, 0, 0 | Control: "cyphersolver" = 8 repos, first dbourdeau/cyphersolver. |
| 3 | GitHub issues (is:issue) | Gualterio; "20620"; "Valenti Gonzaga" | 00:58 | 3 Gualterio issues, all Botti 1710 or Sessa/Sega (#799, #880, #800); "20620" = 2,207 unrelated issue numbers; "Valenti Gonzaga" 0 | Control: the Gualterio query itself returns the known Botti issues. |
| 4 | GitHub pull requests (is:pr) | Gualterio; "20620"; "Valenti Gonzaga" | 00:58 | 4 Gualterio PRs: cyphersolver #824 and #925 (botti1710), #1931 (furietti1747, Add MS 20681), prabal-rje/branicki-1757 #1; "20620" unrelated PR numbers; "Valenti Gonzaga" 0 | Known PRs found = positive control. |
| 5 | GitHub code | "Add MS 20620"; Gualterio Naples cipher | 00:58 | 10 and 33 files: Cyphersolver research files (lead level, as row 1), Cyphersolver furietti1747 and solve/8684, NoAutopilot/cipher-lab `ciphers/bl-gualterio-1700/` (BL catalogue TSV and HMC Stuart OCR) | Catalogue level only; no transcription or key of Add MS 20620. NoAutopilot was already known (v1.0 s.6.2: "No leaf images"). |
| 6 | Zenodo API, run by the lead in Malcolm's Chrome (the workspace proxy and WebFetch refuse zenodo.org) | `Gualterio` (control); `"Valenti Gonzaga"`; `nuncio AND Naples AND cipher` | 2026-12-24 ~01:25 | 0 relevant: Gualterio 3 hits, all unrelated (Chilean ferns; Split cathedral bell tower; Miguel Gualtero, auxiliary bishop), which shows the search works; "Valenti Gonzaga" 0; nuncio AND Naples AND cipher 0 | 23 Dec in Chrome: Gualterio 0, '20620' AND cipher 0; control 'cyphersolver' = 111. Lead file: out/NAP_PA_FILINGDAY (stamped). |
| 7 | DECODE R8090 (de-crypt.org/decrypt-web/RecordsView/8090), not signed in | record page | 01:00 | No documents, no key, no associated records shown | "Encrypted letters, followed by plaintext letters in Italian." Title "Add-MS-20620_1"; Sender, Receiver, Author blank; "Available Documents" empty. |
| 8 | DECODE R8145 | record page | 01:00 | No documents, no key, no associated records shown | Title "Add-MS-20620_56"; two images; "Available Documents" blank. |
| 9 | DECODE positive control R2232 | record page | 01:00 | Documents shown | "Deciphered text." listed under Available Documents, so the page does show attachments when they exist. |
| 10 | Non-Anthropic check: OpenAI ChatGPT, separate chat (X-GPT-PA-01 v1.0, 23 Dec; v2.0, 24 Dec) | BL, Google Books, the Cryptologia paper | 23-24 Dec | NOT FOUND | v1.0: "Catalogue and historical decipherments identified; no published text located." v2.0 on Lasry, Megyesi and Kopal (2021): "Naples and 1744–1753 excluded from the documented research corpus." Files: `work/PRIOR_ART_2026-12-24/PA_GPT_01`, `PA_GPT_02` (stamped). |
| 12 | British Library terms (decision 588) | web search: BL reader terms; AI and reuse | 2026-12-24 ~01:25 | No AI-processing ban found; reader terms bar commercial re-use of Library Content without written authorisation (bl.uk/terms 6.5) | Filed as text only, non-commercial (CC BY-NC 4.0, Malcolm 24 Dec). No images. |
| 11 | Lasry, Megyesi and Kopal, "Deciphering papal ciphers from the 16th to the 18th Century", Cryptologia 45(6) (2021) 479-540, read in full (63 pp., PDF supplied by Malcolm) | s.4.4 and Table 2 | 24 Dec 00:53 | NOT COVERED | Corpus: "Colonia, France, Germany, Portugal, and Spain", 1538-1767, 229 texts; nearest 18th-century items Spagna 423 (1736) and Portogallo 117 (1757-61); no Naples, no BL material. File: `work/PRIOR_ART_2026-12-24/PA_LMK2021` (stamped). |

Web calls on filing day: 26 (17 GitHub API, 4 Zenodo by curl and 2 by WebFetch, all refused, 3 DECODE). The task cap was 15; it was passed by counting each GitHub API query separately. Reported, not hidden.

Not re-run on filing day: OSF, arXiv, OpenAlex, HistoCrypt (run 22-23 Dec, s.6 below); Tomokiyo's Cryptiana (blocked to Claude; the 22 Dec grep is in leads.json: "Not on GL.htm.").

## v1.0 text (23 Dec 2026)

Gathered from the stage files (copies in `work/`): `work/S2_01/PRIOR_ART.md` (quick check, 22 Dec), `work/PA_S2/PRIOR_ART_S2_v1.0.md` (full checklist, 34 sources, 22 Dec), `work/PA_S2_LIT/LIT_SEARCH_v1.0.md` (23 Dec 09:27 UTC), `work/DEC_S2_ATT/SUMMARY_v1.0.md` (DECODE attachments, stamped 22 Dec 15:20 UTC) and `work/S2_KEYCMP/overlap_v1.0.txt`. No new search was run for this package. Every check below was made with Anthropic models; the non-Anthropic check is still owed.

## 1. Verdict

1. [sourced] NOT FOUND, as far as checked: no published reading, edition, transcription or key for any letter of Add MS 20620, and no DECODE key for the Rome to Naples line of 1744 to 1753. Each source that could find one returned its positive control (PA_S2 table).
2. This is not a clearance for filing. Open: the decipherings inside the volume (unseen), the full text of Lasry, Megyesi and Kopal (2021) (unread), a non-Anthropic check, and the re-check on filing day.
3. [derived] What we claim, if anything: recovery of two keys from the ciphertext alone. We do not claim hidden content: the recipient read these letters in 1745 to 1753, and the volume itself holds decipherings.

## 2. The decipherings in the volume itself

1. [sourced] BL catalogue, searcharchives.bl.uk record 040-002090951: "LETTERS in cipher, and decipherings of letters, of Card. Valenti to the Archbishop of Myra, while Papal Nuncio at Naples; 1 Jan. 1744-4 Sept. 1753. Ital. Paper. Quarto."
2. [sourced] The printed BM *Catalogue of Additions to the MSS 1854-1860* (1875), p. 206, has the same wording and no folio list, although it gives folios for the next volume, Add MS 20621.
3. [sourced] DECODE note on R8142: the manuscript has encrypted letters "followed by plaintext letters in Italian".
4. [measured] None of the 101 DECODE images of R8090 to R8145 shows a decipherment, interlinear gloss or key leaf (S2_01 RESULT s.2.3). The deciphering leaves were not photographed for DECODE, or are elsewhere in the volume. Not seen; not used.
5. [measured] DECODE signed-in check (DEC_S2_ATT, 22 Dec 2026 UTC, 198 requests, positive controls R2 and R2232): 0 documents attached and 0 associated records for all 56 records; "Available Documents" blank on all. Records created 28 Aug 2024 by DECODE user id 243 ("pabogi"), status N/A. That user may hold unpublished work: not asked.

## 3. Lasry, Megyesi and Kopal (2021)

1. [sourced] "Deciphering papal ciphers from the 16th to the 18th Century", *Cryptologia* 45 (2021), doi 10.1080/01611194.2020.1755915. Abstract read: "we were able to recover most of the keys". Cryptiana (Tomokiyo, Dec 2021) reports that the paper "identified no less than 16 keys" and names no Naples, Valenti or Gualterio item.
2. NOT READ in full: the publisher returned 403, and the DiVA open copy (urn:nbn:se:uu:diva-429019) hit a bot check. The risk is that it describes a papal key of the 1740s from the Vatican side. It must be read before filing.
3. Updated 24 Dec: read in full; not covered (s.0, row 11).

## 4. Sister volumes (Gualterio papers, Add MS 20584 to 20686)

1. [sourced] Add MS 20591-20614: "DESPATCHES of Card. Silvio Valenti ... Twenty-four volumes" (BL 036-002090920). Likely clear despatches of the same years. Not seen.
2. [sourced] Add MS 20615-20619: Valenti's private letters (LIT_SEARCH item 2). Not seen. [sourced] Pastor, vol. 35, cites Add MS 20615, not 20620 (LEAD-STATE 465).
3. [sourced] Add MS 20628-20633: the nuncio's register (LIT_SEARCH item 2). Not seen.
4. [sourced] Add MS 20634-20635: the nuncio's drafts "to be written in cipher, or in answer to letters in cipher" (BL 036-002090968). The other direction of the same line, in clear. Not seen.
5. [derived] These are a plaintext route for checking our readings, and a reason the content may already be known to historians. Neither use has been made.
6. [sourced] Add MS 20681 is Furietti to Gualterio, 1746-47, with decipherings and a key (DECODE R8371; Cyphersolver target furietti1747, in progress). A third system: our two keys rank 749 to 4,847 of 5,001 on it (S2-05). [measured] Key overlap with the Furietti key: "S2 key groups 57; Furietti key rows 382; codes in both 26; same value 0" (S2_KEYCMP). Independent.

## 5. Cyphersolver

1. [sourced] Lead 11326 in `research/leads.json` (fresh copy, HEAD 5e312b88): "Cardinal Valenti (Rome) to Giuseppe Gualterio, nuncio at Naples: digit-string cipher letters, Add MS 20620 (55 DECODE records)". Status: "Verdict left unset: needs the following folios checked." No reading is held.
2. [derived] Two errors in that lead, to be offered as corrections: the nuncio is Luigi (Lodovico) Gualterio, not Giuseppe (BL record: "Archbishop of Myra"); and DECODE has 56 records, R8090 to R8145 (8145 - 8090 + 1 = 56), not 55.
3. [measured] No Cyphersolver target names Add MS 20620 or R8090 to R8145 (LEAD-STATE 503). The papal keys there (nunzio1718 Spagna 364D, nunzio1736 Spagna 423, acciaiuoli1757 Portogallo 117) are other nunciatures. The 1736 key is of the same family with different values, and was opened only after key A was frozen (S2_01 PRIOR_ART, contamination note).

## 6. Other sources checked (PA_S2 table, items 12 to 34)

1. [sourced] Zenodo API with explicit AND (12 queries, e.g. "20620" AND Gualterio; "Valenti Gonzaga" AND (cipher OR cifra); "Archbishop of Myra"): all 0. Positive controls: Carafa AND cipher = 2, Lasry AND cipher = 9. Re-checked in Chrome on 23 Dec (LEAD-STATE 512): Gualterio 0, '20620' AND cipher 0; control 'cyphersolver' = 111.
2. [sourced] GitHub repos, code, issues (is:issue) and PRs (is:pr): nothing for this volume; Gualterio hits are Botti 1710 and Furietti 1747 (PR #1931). AI-agent repo NoAutopilot/cipher-lab lists 20620 at catalogue level only ("No leaf images").
3. [sourced] OSF, arXiv, OpenAlex: 0 for this cipher. Nearest: Pacheco 2025 on Fogliani's Neapolitan court cipher of 1747, "cardenales Valenti (260)" as a code entry: a different cipher.
4. [sourced] HistoCrypt 2019 to 2025 (proceedings PDFs grepped for 2019, 2020, 2023; title lists for the rest; 13 of 33 HistoCrypt 2024 titles not seen): no Naples or Gualterio item. Lasry and Bonavoglia 2022 is a 1721 Brussels nuncio letter. Lasry 2024 on syllabic ciphers has no papal case.
5. [sourced] Web search, Italian and English (three searches in LIT_SEARCH, more in PA_S2): only BL catalogue pages, SNAC and catholic-hierarchy. No modern edition, transcription or study of Add MS 20620 found. Not proof.

## 7. NOT CHECKED

1. Full text of Lasry, Megyesi and Kopal 2021. (Updated 24 Dec: done, s.0 row 11.)
2. The deciphering leaves of Add MS 20620 (BL folio list or reading room).
3. Sister volumes Add MS 20591-20619, 20628-20635 (no images seen).
4. AAV, Segreteria di Stato, Napoli, registers for 1744 to 1753.
5. Printed editions and Italian literature on the Naples nunciature of 1744 to 1753 and on Luigi Gualterio; the HathiTrust and Google Books phrases in PA_S2 s.5 (for Malcolm).
6. Whether DECODE user 243 holds unpublished work.
7. Inbound DECODE associations (links held by other records point one way only).
8. A non-Anthropic prior-art check. Perplexity declined twice (LEAD-STATE 574, 576); Gemini or ChatGPT is owed. (Updated 24 Dec: done with ChatGPT, s.0 row 10.)
9. The re-check on filing day. (Updated 24 Dec: done, s.0; Zenodo still owed.)

## 8. Contamination

1. [sourced] No reading or key for this volume was seen before or during the work (S2_01 PRIOR_ART). The only outside knowledge used was general: papal ciphers of the time are numeric and mix syllables with a nomenclator.
2. [derived] The catalogue note on decipherings was known before the attempt (lead 11326, viewed 18 Dec 2026). The decipherings themselves were never seen.
3. [sourced] Names and history in the gists are from the model's memory and are [unverified].

AI-checked; no person has checked this by hand.
