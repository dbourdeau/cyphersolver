# Independent Verification & Fuller Reading: `targets/biglia1565` (Catalogue 1338)

**Target:** `targets/biglia1565` — Melchiorre Biglia (Vienna) → Rome, Biblioteca Ambrosiana, `Trotti 22`, `cc. 6v–7v` (Nov–5 Dec 1565)  
**Images:** Biblioteca Ambrosiana IIIF v3 (`https://digitallibrary.unicatt.it/veneranda/data/public/manifests/0b/02/da/82/80/49/7f/41/0b02da8280497f41.json`, canvases 24–26; no images reproduced here per repository policy).  
**Contributor:** `agp1p7` (with Antigravity AI agents, 16 Dec 2026).

---

## Summary of Contributions

This folder provides an independent, ciphertext-only verification of `targets/biglia1565` (originally contributed by Brice Dudout on 29 Oct 2026) together with **five substantive additions/corrections** that close the open Remaining Gaps in `targets/biglia1565/NOTES.md`:

1. **Unpublished Letter 1 (`fol. 6v` – `7r` l. 27, 72 lines, 794 tokens):** Complete transcription (`letter1_transcription.txt`, preserving overhead dot diacritics) and automated Viterbi reading (`decryption_full.txt`, **685/794 = 86.3%** resolved; heading `530014'00` → `al [14'0]`).
2. **Overhead Dot System (`diacritics: used = true`):** 3x IIIF zoom inspection confirms explicit ink dots above digits in Sinonimi and syllabic codes (`9'7=che`, `5'9=qua`, `6'9=que`, `1'9=per`, `4'9=non`, `30'/3'0=questo`, `40'/4'0=quello`, `1'1=N.S./Papa`, `2'1=Imperatore`, `8'7=connubio`, `1'5=Turco`, `9'4=pace`, `4'5=V.S.`), matching Aloys Meister (1906) *Die Geheimschrift im Dienste der päpstlichen Kurie*, Key 26 (*"Avvertire di mettere i punti dove vanno"*).
3. **Correction of `1'1` vs. `2'1` Referent Inversion:** Because `2'1` carries an overhead dot, it is distinct from undotted `21` (`se`). In Letter 2, Dudout misread dotted `2'1` as `se` five times (`7r 43`, `7v 2`, `7v 14`, `7v 16`, `7v 20`) and consequently inverted `1'1` as Emperor `S.M.`. Cross-checking Letter 1 (`6v` ll. 1–5) proves **`2'1` = Emperor Maximilian II (`Imperatore / S.M.`)** and **`1'1` = Pope Pius IV (`N.S. / Papa`)**.
4. **Syllable `6'9 = que` & Exact Date Proof (`5 Dec 1565`):** Independently confirmed in `6'934` (`quelli`, `6v 21`), `6'937` (`quello`, resolving Dudout's `‹…›` on `7v 9`), `6356'9` (`dunque`, correcting Dudout's `fundo` on `7v 9`), and both occurrences of `1456'9` (`c-i-n-que = cinque`, `7v 23`), directly establishing **`vienna alli cinque di decembre del sesanta cinque` (5 December 1565)**.
5. **True Key Architecture & Terminal Consonant Nulls (`1886`, `10869`):** Shows the cipher is a **10-digit paired-letter cipher** (`Cifra a dieci numeri` with *non usare doppie*, same family as Meister 1906 Key 26), not a 100-cell syllabic grid; resolves **11 of Dudout's 19 `‹…›` gaps** in Letter 2 (including `7r 38` `questo`, `7r 41–42` `veramente intesi in quel senso le due cose`, `7v 2` `all'Imperatore`, `7v 8–9` `ho detto` + `quello`, `7v 19` `viste`), and identifies `1886` (`7v 22`) and `10869` (`7v 23`) as pure-consonant terminal nulls (`1,0,8,6,9`, zero vowels) per Meister 1906.

## Validation

- **Synthetic Control:** 8-thread C# simulated annealing on 450 Italian words encrypted with Meister 1906 Key 26 recovered **21/21 letters (100.0%)** in 43.0s.
- **Blind Held-Out Validation (`fol. 6v`):** Key fitted solely on `fol. 7r–7v`, then frozen and evaluated blind on `fol. 6v` (272 undotted tokens of 3+ digits against an 8,000-word 16c Italian base list): **172/272 (63.24%)** vs. 1,000 random balanced keys (mean **6.26%**, std **3.33%**, max **20.96%**), **`Z = 17.11`**.
- **Automated Coverage:** Letter 1 **685/794 (86.3%)**, Letter 2 **396/413 (95.9%)**.

## Summary of Letter 1 (Unpublished, `fol. 6v`–`7r` l. 27)

Biglia reports his audience the previous day with Emperor Maximilian II (*"Ieri ebbi audienza dall'Imperatore"*), conveying Pope Pius IV's refusal of the Emperor's request for clerical marriage (*connubio*) due to strong opposition among the cardinals, while assuring the Emperor of the Pope's goodwill in all other matters. The Emperor responds at length about religious divisions in Germany (*tante diverse sette*, danger of *paganesmo* and loss of souls), citing precedents under Charles V and Ferdinand I, before turning to negotiations over papal military aid against the Turks (*quattro mila fanti ovvero tre mila cavalli*), troop nationality, and financing.
