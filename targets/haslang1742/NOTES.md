# haslang1742 (Leads #12911 & #12910) — Notes & Forensic Summary

Status: read

## Provenance
- **Target (`#12911`, genuinely bare passage):** Bayerisches Hauptstaatsarchiv (BayHStA), Munich, *Gesandtschaft London 206* (1742), view `132` left bottom, item `6.` (4 lines, 30 cipher groups; no contemporary decipherment on `v132` or `v133`). METS: `https://www.gda.bayern.de/mets/a34dab61-b509-4689-bb83-bae5de737128`.
- **Companion lead (`#12910`, offset-glossed):** BayHStA Munich, *Gesandtschaft London 205* (Emperor Charles VII to Baron Josef Franz Xaver von Haslang, Frankfurt, 30 June 1742), views `32–35`. METS: `https://www.gda.bayern.de/mets/ef01ac9e-9686-4ebd-a7a5-59d02d46fc36`. Full-size inspection and mechanical decoding with the same 507-code table confirm that the five apparently unglossed blocks (`v032L`, `v032R`, `v033R`, `v034L`, `v034R`, `v035L`) are contemporaneously deciphered 5–10 lines earlier in the same paragraphs (the secretary's interlinear French ran ahead of the number lines).
- **External training source (507 codes, 0 parameters fitted on `#12911`):** Contemporaneously interlinear-glossed dispatches across BayHStA *Gesandtschaft London 205* (`v019–025`, `v030–035`, `v089`) and *Gesandtschaft London 206* (`v132R–133`, `v150–152`, `v252–255`, `v291–293`, `v299–301`, `v324–327`, `v337–339`, `v360–362`, `v372`).
- **Positional underline morphology (verified on training pages):** A trailing single underline (`N_`) drops 1 final character (e.g., `63=ils` → `63_=il`, `87=sont` → `87_=son`, `83=celles` → `83_=celle`, `709=avoir` → `709_=avoi`, applied mechanically to `332=ans` → `332_=an` in `l'an-ne`); double/triple trailing underlines drop 2–3 characters (`756=vouloir` → `756≡=voul`); a leading underline (`_N`) drops an initial article/character (`262=l'Empereur` → `_262=Empereur`); `112` serves as a null/stop.

## Transcription doubts
All visual transcriptions of BayHStA *Gesandtschaft London 205* and *206* (including `v132L` item 6 at 2× zoom) and the extraction of the 507-code table were performed by AI vision sessions (`Gemini / Antigravity`); no person has yet compared individual digits directly against the BayHStA scans.

- L01 token 4 (`788`, initially misread as `738` in a quick first pass) - read: 788; checked: image, decode, transcription; 2x zoom of London 206 v132L clearly shows two closed figure-eight loops (`788`), matching `788 = toujours` attested on London 206 v254 line 5.
- L03 token 4 (`332_` with short horizontal bar directly below final digit `2`) - read: 332_; checked: image, decode, transcription; 2x zoom confirms crisp single underline beneath `2`, applying the cipher's regular trailing-underline truncation rule (`332 = ans` attested on London 206 v324R -> `332_ = an` in `l'-an-ne`).
- L04 token 1 (`745`) - read: 745; checked: image, decode, transcription; digits `7`, `4`, `5` are sharp in ink on 2x zoom of v132L, and checked against the 507-code glossed table (absent from all training pages across London 205 and 206); left bracketed as `[745]`.
- L04 token 7 (`169`) - read: 169; checked: image (maintainers' review, 30 Dec 2026); the sheet has a short line under the 9, like the one under `332_`, which the transcription does not show. With it the group would be `169_`, and the value on the unmarked group would be `ire` (one of the two notes in the key table gives `ire`), so `169_` = `ir` and the reading *plaisir* stays the same. Open until the glossed pages are looked at again.
- L01 token 5 (`710 = extreme`) & L03 tokens 3-5 (`90 332_ 21 = l'-an-ne`) - read: 710, 90 332_ 21; checked: image, decode; digits are crisp in ink; scribal omission of adverbial `-ment` (`29`) and silent final `-e` is noted explicitly in brackets in `reading_en.md`.

## Remaining gaps
- 1 single-occurrence nomenclator code (`745` on L04; 1 of 30 tokens, 1 of 21 word-groups) - blocker: workable; code `745` did not appear among the ~45 glossed spreads harvested across London 205 and London 206; surveying the remaining uninspected glossed pages of London 206 (`v119–372`) or the rest of the 1742 Haslang series in BayHStA may attest it verbatim.
- Independent human palaeographic comparison of signs against the BayHStA scans - blocker: workable; all visual readings so far were produced by AI vision sessions.

## Escalation
- [x] siblings: checked companion volume BayHStA *Gesandtschaft London 205* (`#12910`, 155 views) and *Gesandtschaft London 206* (`#12911`, 413 views), confirming both share the exact same 1742 1–999 Bavarian Imperial diplomatic nomenclator and harvesting 507 verified codes across ~45 glossed spreads.
- [x] clear-pages: checked surrounding clear French text on London 206 `v132L` (items 3–5 above item 6) and `v132R–133` (confirming item 6 has no period decipherment anywhere on those leaves) and verified that London 205 views `32–35` (`#12910`) are offset-glossed 5–10 lines earlier in the same paragraphs.
- [x] known-keys: extracted and cross-verified the 507-code table across three independent harvesting batches of London 205 and London 206, and validated mechanically on London 206 `v132L` item 6 (`29/30 = 96.67%` tokens, `20/21 = 95.24%` word-groups; external French 4-gram and lexicon 1,000-shuffle controls `p = 0.001`).
- [x] print: checked Cyphersolver `catalogue.json`, `research/leads.json`, `targets/`, and open PRs on `origin/main` (no prior target or published reading for `#12911` or `#12910`; comparison against DECODE R8000/R8003 not yet performed).
- [x] key-rebuild: 507 codes reconstructed strictly from external glossed dispatches in London 205 and London 206; 1 remaining code (`745`) left bracketed without guessing.
- [x] retry: deterministic replay (`verify_replay.py`) verifies `decryption.txt` byte-for-byte against `key_haslang_1742.tsv` and runs 1,000-shuffle external French lexicon control.
