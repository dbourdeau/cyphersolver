# Sidónio Pais Berlin Legation Telegrams (January–June 1915)

- **Status:** in progress
- **Catalogue entries:** `7440`, `7441`, `7442`, `7443`, `7444`, `7445`, `7446`, `7447`, `7448`, `7449` (Issue `#3320`)
- **Correspondents:** Sidónio Pais (Portuguese Minister in Berlin) ↔ Ministry of Foreign Affairs (Lisbon), routed via Bern and The Hague
- **Source of target ciphertexts:** Politisches Archiv des Auswärtigen Amts (PAAA Berlin) / George Lasry WWI Cipher Repository (intercepted Jan–Jun 1915 cables previously listed as unidentified)
- **Measured verbatim coverage:** **464 of 951 groups (48.8%)** — `456` direct from `codes_816.tsv`, `3` from `bridged_ahpr1918.tsv`, and `5` clear numerals (`2`, `2`, `42`, `52`, `91`); `487` groups remain unread (`51.2%`)
- **Verified values of George Lasry (30 Dec 2026):** `84` more groups (`548 of 951`, `57.6%`) — values of his that recur in two or more cables and fit the page order (`lasry_verification.tsv`)
- **Extent:** Decoded in part (not yet read; all 10 entries remain open)
- **Method:** External key matched / key partly recovered from surviving decoded controls of the same legation (`PT/MPR/ASP`, Museu da Presidência da República)
- **Credit:** `joaocpst-code` (https://github.com/joaocpst-code)
- **Tools / AI Model:** Antigravity (`Gemini Neon`), Python 3 (`apply_table.py`)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Cipher System Identified

All 10 previously unidentified PAAA Berlin cables (`#7440–#7449`) use the **1914–1916 Portuguese Ministry of Foreign Affairs (MNE) 5-digit `RR PPP` diplomatic codebook** held by the Portuguese Legation in Berlin under Sidónio Pais:

- **Structure:** Each 5-digit codegroup splits into **`RR` (rows `00–99`, alphabetical within each page)** + **`PPP` (3-digit page number, 100 entries/page)**, accompanied by 2-digit punctuation markers (`01`, `02`, `03 = ,`, `05 = :`, `06 = .`, `08 = —`, `09 = "`).
- **Linear Calendar Laws (Verified in `apply_table.py`):**
  - January (`PPP = 431`): `RR = day + 2` (`21431 = 19 de Janeiro`, `24431 = 22 de Janeiro` → `10431 = 8 de Janeiro`)
  - February (`PPP = 500`): `RR = day + 40` (`47500 = 7 de Fevereiro`, `63500 = 23 de Fevereiro`, `66500 = 26 de Fevereiro`, `68500 = 28 de Fevereiro`)
  - March 1–14 (`PPP = 853`): `RR = day + 85` (`88853 = 3 de Março`, `91853 = 6 de Março`)
  - March 15–31 (`PPP = 783`): `RR = day - 15` (`10783 = 25 de Março`)

---

## 2. Archival Controls & Verification

### Primary Controls (`codes_816.tsv` — 816 Zero-Collision Codes)
Harvested from **22 decoded/glossed 1914–1916 Sidónio Pais Berlin legation dispatches** in the Arquivo Sidónio Pais (`PT/MPR/ASP`, Museu da Presidência da República, Lisbon), indexed in `controls/controls_index.tsv`.
- **Viewer access note:** The Museu da Presidência da República online viewer (`arquivo.museu.presidencia.pt/viewer`) is closed to automated tools by the site's robots.txt. The review opened three controls through the museum's public file service: `133186`, `133153` (groups agree) and `133023` (the form has `45435` where the file has `65435`). The other 19 were not compared with the scans by the review. No archival images are included in this folder.
- **Side-by-side controls included:** Full raw ciphertexts, attached chancery clear decodings, and token-by-token tables for five high-yield controls (`controls/133186.md`, `controls/133023.md`, `controls/133153.md`, `controls/133155.md`, `controls/133257.md`).
- **Control-list completeness fix:** Following maintainer review on `#3320`, the `controls` column in `codes_816.tsv` now merges all control IDs across all 22 controls and explicitly names `133186` for all 70 distinct held-out codes present on `133186` p. 1.

### Leave-One-Out Holdout Test (`controls/133186_p1.txt`)
Running `python targets/pais1915/apply_table.py` drops all codes whose sole control is `133186` and decodes `133186` p. 1 (25 March 1915, 172 tokens) strictly from the other 21 controls:
- **Result:** **96 of 172 tokens (55.8%, 70 distinct codes)** receive a value, in the order of the clear text on `133186` p. 3. One value is wider than the clear text: `33244` *Governo portuguez* stands where it has only *Governo*.
- **Review of PR #3473 (24 December 2026):** page 1 was compared with the scan. Eight of the 172 groups had been copied wrongly and are corrected here (before: 93 tokens, 66 codes). `79143` in this telegram stands for *mas não* in the clear text, which confirms that value of `bridged_ahpr1918.tsv`. The end of the clear text in `controls/133186.md` did not follow the page and was replaced.

### Separate 1918-AHPR Page-Bridge Table (`bridged_ahpr1918.tsv` — 15 Bridged Codes)
Kept strictly separate from `codes_816.tsv` because it rests on cross-edition structural evidence: 54 pages of the 1914–1916 Berlin codebook share identical row numbers (`RR`) with the 1918 Paris MNE codebook attested in Arquivo Histórico da Presidência da República (`AHPR id=135218`, 10 December 1918), yielding **15 bridged codes** (`3` of which occur once each across `#7440`, `#7444`, and `#7447` — see `bridged_ahpr1918.tsv`).

---

## 3. Per-Cable Breakdown & Strictly Decoded-Only Summaries

*(Only verbatim words from `codes_816.tsv`, `*bridged*` words from `bridged_ahpr1918.tsv`, and clear numerals are reported below; contextual guesses are excluded.)*

| Catalogue ID | Date (1915) | Verbatim / Total | Direct | Bridged | Numerals | Decoded-Only Highlights |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **#7440** | 21 Jan | `56 / 108` (`51.9%`) | 53 | 1 | 2 | `alemães publica ... 19 de Janeiro ... Inglaterra ... 8 de Janeiro ... jornal ... para *nós* do ... incidente Naulila ... portuguesas ... autoridade mandou ... medida ... e mais 2 alemães para irem Naulila ... um official portuguesas ... tambem mortos ... 2 alemães ... hontem` |
| **#7441** | 2 Feb | `7 / 15` (`46.7%`) | 7 | 0 | 0 | `recebeu hoje ... que ... ou ... Governo portuguez e ... Lisboa` |
| **#7442** | 2 Jun | `12 / 24` (`50.0%`) | 11 | 0 | 1 | `portuguesas ... alemães ... tendo ... em ... Parece ... e ... comuniquei em ... 42 ... tambem resposta Governo alemão` |
| **#7443** | 4 Jun | `2 / 6` (`33.3%`) | 2 | 0 | 0 | `portuguesas ... por` |
| **#7444** | 8 Jun | `49 / 76` (`64.5%`) | 48 | 1 | 0 | `na conversa de ... com Secretario d'Estado ... na ... incidente *colonial* dizendo que Governo alemão não ... ainda ... noticia ... que nos ... incidente . sua ... ser dar nos uma ... ainda ... 25 de Março . ... tambem de ... ao facto ... para Resolução incidente . ... ou se ainda prévia Governo alemão ... apresentado ... reclamação ... Lisboa e que nenhuma` *(cross-archive carbon copy in MPR `id=133207` p. 3)* |
| **#7445** | 9 Jun | `66 / 105` (`62.9%`) | 66 | 0 | 0 | `Hontem á noite ... um telegrama de ... dizendo que ... recebeu ... preparar tropas para ... da ... alemã ... no ... em que ... reclamação ... esta noticia que nos ... aqui em ... Governo alemão ... ou que nova reclamação ... na guerra , e ... que Governo portuguez tem ainda intenções intervir ... Deu a entender na ... conversa . hoje tambem Jornaes aqui ... prévia Governo portuguez ... eu ao ... diz que ... hontem e hoje ... prisioneiros` |
| **#7446** | 9–10 Jun | `87 / 225` (`38.7%`) | 86 | 0 | 1 | **Letter No. 72 (`41/110`, `37.3%`):** `Governo portuguez ... alemães ... da nota ... tratado ... nos responsabilidade ... sem ... accentuem ou ... indemnisação ... noticia ... reclamação ... Governo alemão ... navios ... questão`. **Telegram No. 52 (`46/115`, `40.0%`):** `No. 52 ... recebeu agora ... alemães em ... prévia em ... a Lisboa ... não ... com as ... posso tambem ... Assim ... comunicar ... ao Governo alemão ... aqui ... alemães e ainda de ... Governo alemão ... indemnisação ... esta ... por ... e alemães`. |
| **#7447** | 11 Jun | `127 / 244` (`52.0%`) | 125 | 1 | 1 | `hoje ... Legação um ... do ... me para quando ... no Ministerio ... me *seriam* ... explicações sobre ... que ... pelo Secretario d'Estado me ... seguinte Governo alemão ... aqui ... de ... navios ... Assim ... que ... muito ... um ... facto nenhum ... alemães se ... ao Governo portuguez ... lhe mais ... que ... conduzir ... responsabilidade ... que não ... termos direito a indemnisação ... deve ... proprietarias navios e ... póde ... interesse e ... Berlim segundo lei alemães ... á nota ... a V. Ex.ª pelo ... 91 ... resposta ... não ... de que resposta ... que seria enviado ... tornar possivel ... Secretario d'Estado não ... possa ... mais tempo sem dar ... Esclarecimentos ... foi ... a ... com que Governo alemão ... da nota ... sobre ... hoje ... só ... saber` |
| **#7448** | 12 Jun | `38 / 109` (`34.9%`) | 38 | 0 | 0 | `telegrama ... Governo alemão foi ... intenções nos ... proceder ... incidente ... da nota ... declaração ... direito ... artigo ... lei ... navios ... bem ... da nota ... não ... certo sua ... me ... indemnisação Esclarecimentos do Governo alemão ... explicações ... navios ... artigo ... declaração ... lei ... alemães` |
| **#7449** | 12 Jun | `20 / 39` (`51.3%`) | 20 | 0 | 0 | `da nota ... está ... em ... por ... amigavel . ... no ... de ... e ... entre Alemanha e Inglaterra para ... guerra ... maritima ... publicadas` |
| **TOTAL** | **Jan–Jun 1915** | **`464 / 951` (`48.8%`)** | **`456`** | **`3`** | **`5`** | — |

---

## 4. What Remains Open & Next Steps

- **Open groups:** `487 / 951` codegroups (`51.2%`) across `#7440–#7449` remain unattested (top recurring unread groups include `23741` [8×], `60329` [7×], `89487` [5×], `59691` [5×], `23469` [4×], `15911` [4×], `79019` [4×], `09263` [4×], `87638` [4×], `88698` [4×], `00195` [4×], `64778` [4×]).
- **Recommended next steps to close the remaining gaps:**
  1. Harvest additional decoded 1915 dispatches from `PT/MPR/ASP` (`CX025–CX026`, Museu da Presidência da República) to expand `codes_816.tsv`.
  2. Check printed Portuguese WWI diplomatic collections (*Livro Branco* / MNE *Documentos Relativos à Guerra Europeia*) for published clear texts of Berlin Telegrams Nos. 50–54 (June 1915).

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his, except by the values verified in the last section.

- PAAA RZ 201/20567, image 229, January 21, 1915 — paaa-rz201-20567-img229-unidentified: https://www.ww1ciphers.com/m/12177 (Code groups read: ww1ciphers 109, Cyphersolver 56, total 109). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)
- PAAA RZ 201/20567, image 238, February 2, 1915 — paaa-rz201-20567-img238-unidentified: https://www.ww1ciphers.com/m/12178 (Code groups read: ww1ciphers 15, Cyphersolver 7, total 15). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)
- PAAA RZ 201/20570, image 061, June 2, 1915 — paaa-rz201-20570-img061-unidentified: https://www.ww1ciphers.com/m/12179 (Code groups read: ww1ciphers 24, Cyphersolver 12, total 31). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)
- PAAA RZ 201/20570, image 169, June 8, 1915 — paaa-rz201-20570-img169-unidentified: https://www.ww1ciphers.com/m/12182 (Code groups read: ww1ciphers 76, Cyphersolver 49, total 76). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)
- PAAA RZ 201/20570, image 170, June 9, 1915 — paaa-rz201-20570-img170-unidentified: https://www.ww1ciphers.com/m/12183 (Code groups read: ww1ciphers 105, Cyphersolver 66, total 105). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)
- PAAA RZ 201/20188, images 023–028, June 10, 1915 — paaa-rz201-20188-img023-unidentified: https://www.ww1ciphers.com/m/11652 (Code groups read: ww1ciphers 297, Cyphersolver 87, total 297). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)
- PAAA RZ 201/20570, image 159, June 11, 1915 — paaa-rz201-20570-img159-unidentified: https://www.ww1ciphers.com/m/12180 (Code groups read: ww1ciphers 244, Cyphersolver 127, total 244). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)
- PAAA RZ 201/20570, images 163–164, June 12, 1915 — paaa-rz201-20570-img163-unidentified: https://www.ww1ciphers.com/m/12181 (Code groups read: ww1ciphers 179, Cyphersolver 38, total 179). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)
- PAAA RZ 201/20570, image 173, June 12, 1915 — paaa-rz201-20570-img173-unidentified: https://www.ww1ciphers.com/m/12185 (Code groups read: ww1ciphers 39, Cyphersolver 20, total 39). Credit asked: João Costa (code table and first partial decoding, 24 Dec 2026); Prilep and George Lasry (full reading, ww1ciphers, 26 Dec 2026)

## Verification of George Lasry's readings (30 December 2026)

His readings of nine cables (all but 7443) were aligned on our ciphertexts and checked against codes_816.tsv
(`lasry_verification.tsv`, `lasry_verification.md`). 84 of his values for groups without a value here stand in two or
more cables with the same value and fit the alphabetical order of their page: verified, now counted. 399 are plausible
(most stand in one cable only), 11 differ from a value of codes_816.tsv and are not taken. Ours before / his claim /
verified, all cables: 464 / about 945 / 84. fraction_read 0.488 -> 0.576 (548 of 951). The 403 open groups remain the
gap; his values for them are leads.

## Credit order (31 December 2026)

The ww1ciphers.com readings of the ten cables, catalogue 7440 to 7449, are by Prilep and George Lasry together. Both are credited. (request R011 in `research/ww1ciphers_lasry_2026-12-31/`)

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Francisco Teixeira de Queiroz, Foreign Minister, Lisbon, to Sidónio Pais, Portuguese minister, Berlin, 4 June 1915](https://www.ww1ciphers.com/m/12184) (his count: 6 of 6 (deciphered)). Short text (6 groups) on João Costa's table, first credited in this folder to Prilep and George Lasry; one group stays open. The target as a whole is not read.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Sidónio Pais, Portuguese minister, Berlin, to António Maria Bartolomeu Ferreira, Portuguese minister, The Hague, 21 January 1915](https://www.ww1ciphers.com/m/12177). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Sidónio Pais, Portuguese minister, Berlin, to Portuguese minister, The Hague, 2 February 1915](https://www.ww1ciphers.com/m/12178). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Sidónio Pais, Portuguese minister, Berlin, to Francisco Teixeira de Queiroz, Foreign Minister, Lisbon, 2 June 1915](https://www.ww1ciphers.com/m/12179). 82% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Francisco Teixeira de Queiroz, Foreign Minister, Lisbon, to Sidónio Pais, Portuguese minister, Berlin, 4 June 1915](https://www.ww1ciphers.com/m/12184). 90% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Sidónio Pais, Portuguese minister, Berlin, to Portuguese legation, Bern, for the Foreign Minister in Lisbon, 8 June 1915](https://www.ww1ciphers.com/m/12182). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Sidónio Pais, Portuguese minister, Berlin, to Portuguese legation, Bern, for the Foreign Minister in Lisbon, 9 June 1915](https://www.ww1ciphers.com/m/12183). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Sidónio Pais, Portuguese minister, Berlin, to Francisco Teixeira de Queiroz, Foreign Minister, Lisbon, 10 June 1915](https://www.ww1ciphers.com/m/11652). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Sidónio Pais, Portuguese minister, Berlin, to Portuguese legation, Bern, for the Foreign Minister in Lisbon, 11 June 1915](https://www.ww1ciphers.com/m/12180). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Sidónio Pais, Portuguese minister, Berlin, to Francisco Teixeira de Queiroz, Foreign Minister, Lisbon, 12 June 1915](https://www.ww1ciphers.com/m/12181). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Sidónio Pais, Portuguese minister, Berlin, to Portuguese legation, Bern, for the Foreign Minister in Lisbon, 12 June 1915](https://www.ww1ciphers.com/m/12185). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
