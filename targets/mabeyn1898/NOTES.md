# Catalogue No. 2575 (`mabeyn1898`) — `HPBK 772` <-> `727` & `HPBK 688` <-> `687` (`18 Dec 1898`)

Status: in progress (maintainer review, round 28, 9 Dec 2026: 100 of 109 cipher words, 0.917, below the read bar; see "Maintainer review" at the end). The contributor's status line below is kept as submitted.

- **Contributor's status (as submitted):** read in part — whole-target word-level coverage **`103/109` cipher words (`94.50%`)** across both sheets of Catalogue No. 2575 (`HPBK 772`: `14/17` = `82.35%`, `3` holes; `HPBK 688`: `89/92` = `96.74%`, `3` holes). Raw token coverage in `word_audit.tsv`: `380/386` (`98.45%`; `HPBK 772`: `23/26` = `88.46%`; `HPBK 688`: `357/360` = `99.17%`). Distinct open symbol types: `5` (`3` on `772` + `2` on `688`; `6` open token occurrences).
- **Catalogue:** No. 2575 (`HPBK 772` five-digit System A sheet + contemporary fair copy `HPBK 727`; `HPBK 688` 1898 reversible-pair 2-digit sheet + contemporary glossed continuation `HPBK 687`; `HPBK 533` already moved to `hpbk1896`).
- **Prior claim disclosure:** GitHub issue `#1454` (`gokalpselamet`, reserved `2026-12-07` to `2026-12-21`) claims catalogue 2575; per maintainer note on `#1454`, reservations hold back nobody else's result.
- **Holdout provenance disclosure:** No retroactive `tools/holdout` freeze is claimed here. `HPBK 772` and `HPBK 688` were already rendered and transcribed during `mabeyn1901` (`#2647`) and `hpbk1896` (`#2646`).

## Summary of Method, Provenance Breakdown & Key Discovery

1. **`HPBK 772` (`18 Dec 1898` / `6 Kanun-i evvel 1314`, System A Ed.1 `Sems-i sabah`, `Delta_p2 = 0`, 26 raw groups):**
   - `transcription_v1.txt` records raw diplomatic manuscript digits (0 `E1_`/`E2_` prefixes, 0 zeros); `replay.py` maps them against `key.tsv` (`302` anchored: `108` Ed.1 + `194` Ed.2; `7` open; byte-for-byte identical to `mabeyn1902/key.tsv`).
   - **Pre-existing vs. fitted breakdown (`26` groups):** `7` pre-existing/refined in `mabeyn1901` (`E1_15117`, `E1_15119`, `E1_79472`, 3x `E1_14722`, plus Stage-08 `E1_14788 = ي` confirmed at 15x zoom on `HPBK 600 L04-L05`), `8` recovered from `HPBK 727` and cross-confirmed on bare `HPBK 563/569` (2x `E1_15118`, `E1_85323`, `E1_37385`, `E1_84534`, `E1_15135`, `E1_38654`, `E1_45664`), `8` fitted solely from `HPBK 727` (`E1_63336`, `E1_55394`, `E1_38612`, `E1_55469`, `E1_72762`, `E1_49384`, `E1_35531`, `E1_47681`), and `3` open (`2639`, `E1_77629`, `E1_44229`).
   - **Alphabetical notes:** `E1_38612 = امتناع` fits `38586 اماله < 38612 امتناع < 38654 امنيت`; `E1_85323 = لازمه` sits in the traditional Ottoman *elifba* `لا` (*lam-elif*) section on Page `85` after `84534 ولايت`; `E1_14788 = ي` fits strict Page 14 order `14779 لا < 14788 ي < 14791 ء`; `E1_37385 = ال` sits non-monotonically on Page `37` ahead of confirmed `E1_38195 = اغفال` (`HPBK 656 L07`, disclosed transparently).
   - **20x paleographic check on `HPBK 727 L02`:** High-contrast 20x crops confirm that the cursive phrase between `استعماليله` and `الده` reads `و قوت [...]` rather than `مرقومك بـ...`, so `E1_77629` and `E1_44229` stay transparently open.

2. **`HPBK 688` (`18 Dec 1898`, 7th Army Marshal Abdullah Pasa from Zebid -> Sanaa, `360` tokens, `40` distinct):**
   - Archival negative control (`decode_688_sysb_test.txt`): probing against standard `hpbk1896/key.tsv` produced `267/360` coincidental lookups and **`0` coherent Ottoman words**, proving `HPBK 688` does not use standard `hpbk1896` System B.
   - **Archival breakthrough (`HPBK 687`):** Searching Koc University ContentDM for `Aralik 1898` located `HPBK 687` (`adjacent_key_687.md`), the **contemporary interlinearly glossed Page 2 continuation** of `HPBK 688` signed by Musir Abdullah Pasa (`6 Kanun-i evvel 314`).
   - `HPBK 687` directly reveals the **1898 reversible-pair homophonic 2-digit cipher** (`key_688.tsv`, `40` anchored + `2` open `51`, `15`): digits come strictly from `(1, 2, 4, 5, 6, 7, 8, 9)` (0 `0`s, 0 `3`s) with `ab <-> ba` digit-reversal homophony (`45/54=م`, `49/94=ل`, `59/95=ي`, `47/74=ت`, `16/61=د/ك`, `27/72=و`, `98/89=ق`, `91/19=ف`, `84/48=ع/غ`, `81/18=ط`, `71/17=ش`, `24/42=س`, `26/62=ب`) and attested polyphony (`16/61 = د/ك`, `84 = ع/غ`, `21 = ح/ج`, `25 = خ/چ`, `99 = ء/ئ`). Applying `key_688.tsv` decodes **`357/360` (`99.17%`)** tokens and **`89/92` (`96.74%`)** cipher words into continuous grammatical Ottoman Turkish prose (`reading.md`, `translation.md`).

## Verification

- **Whole-target word-level coverage (`profile.json`):** `103/109` cipher words (`0.9450`, `fraction_read_unit = "words"`): `HPBK 772` `14/17` (`0.8235`, `3` holes) + `HPBK 688` `89/92` (`0.9674`, `3` holes). Raw token coverage: `380/386` (`98.45%`).
- **Mechanical replay (`docs/_replay.py --check`):** **`0` unmarked (`silent`) differences, `0` dropped words** across BOTH `HPBK 772` and `HPBK 688` (`replay.tsv`, `replay.json`; polyphonous pairs attested in `HPBK 687` declared in `POLYPHONY`).

## Remaining gaps

- 51 (688 L06, L11) and 15 (688 L13) - blocker: open-codes; the context asks for ف at L06 and the ab = ba pairing makes 15 and 51 one letter, which L13 does not fit; not exhausted (round-28 review)
- `خونسج` (688 L02), `موكتد` (L16), `تداير` (L14) - blocker: not-attempted; counted as holes, slip analysis not done
- a person's check of the digits and of the 687 glosses against the Koç scans - blocker: not-attempted; not done (the review session could not reach the image server)


- `HPBK 772 L02 g1 (2639)` - blocker: open-codes; genuine 4-digit group in the telegraph ink (1-digit drop corresponding to `اطاعت` in `HPBK 727`), kept unread `[?2639]`.
- `HPBK 772 L04 g3 & g5 (77629 -> E1_77629, 44229 -> E1_44229)` - blocker: open-codes; 20x high-contrast check on `HPBK 727 L02` confirms the two cursive words between `استعماليله` and `الده` remain illegible (`و قوت [...]`), so both codes stay open.
- `HPBK 688 L06/L11 (51) & L13 (15)` - blocker: open-codes; 2 unglossed reversible-pair symbols (`51` occurs 2x in `كتشا[?51:ف]اتده` and `د[?51]رتن`; `15` occurs 1x in `كچه[?15:م]ا`) absent from continuation `HPBK 687`; kept transparently open `[?51]` and `[?15]`.

## Escalation

- [x] siblings — Checked all sibling Koc University HPBK System A sheets (`mabeyn1901`, `mabeyn1902`, `HPBK 663`), tested `HPBK 688` against `hpbk1896/key.tsv`, and located `HPBK 686` (duplicate) and `HPBK 687` (glossed Page 2 continuation of `HPBK 688`).
- [x] clear-pages — Transcribed contemporary fair copy `HPBK 727` (`adjacent_plaintext_727.md`) and contemporary glossed continuation `HPBK 687` (`adjacent_key_687.md`).
- [x] known-keys — Synchronized the full Base-9 Edition 1/2 codebook (`key.tsv`, `302` anchored entries, anchoring `E1_14788 = ي` and fixing `E1_14447 = د`) and built `key_688.tsv` (40 anchored / 2 open) from `HPBK 687`.
- [x] print — Checked Bingol (2022) Ottoman cipher studies, DECODE, Tomokiyo, Lasry, and GitHub issues/PRs; no printed edition or prior modern decipherment found.
- [x] key-rebuild — Extended Edition 1 alphabetical bracketing across `14447`–`85323` and reconstructed the complete 1898 reversible-pair homophonic table `key_688.tsv`.
- [x] retry — Audited all 26 groups of `HPBK 772` and all `360` tokens of `HPBK 688` at 15x/20x zoom and verified `0` silent and `0` dropped words across both sheets via `docs/_replay.py --check`.

## Transcription doubts

- `38612` (`HPBK 772 L02 g3`) - read: `38612` (`E1_38612 = امتناع`, corrected from `28612`); checked: image, decode, transcription; 15x zoom shows the tall-hooked vertical stem of rik'a `٣` matching `37385`/`35531` and fitting `38586 اماله < 38612 امتناع < 38654 امنيت`.
- `2639` (`HPBK 772 L02 g1`) - read: `2639` (kept open `[?2639]`); checked: image, decode, transcription; 15x zoom confirms clean empty paper before the 4-digit group (`corrections: 0`, matching `siblings_human_blind_v2.txt`); kept open.
- `14788` (`HPBK 772 L03 g2`) - read: `14788` (`E1_14788 = ي`); checked: image, decode, transcription; Stage-08 15x zoom on `HPBK 600 L04-L05` confirms `14447=د` and `14788=ي` (`فردينك`, `فراري`), matching `HPBK 772 L03` `دردستي` and strict Page 14 order `14779 لا < 14788 ي < 14791 ء`.
- `77629` & `44229` (`HPBK 772 L04 g3 & g5`) - read: `77629` and `44229` (kept open `[?E1_77629]`, `[?E1_44229]`); checked: image, decode, transcription; 20x high-contrast check on `HPBK 727 L02` shows `و قوت [...]`, not `مرقومك`, so both stay open.
- `25 27 64 24 12` (`HPBK 688 L02` left) & `45 27 16 74 61` (`HPBK 688 L16`) - read: `خونسج` and `موكتد` (mechanically decoded without silent emendation); checked: image, decode; 15x zoom confirms exact manuscript digits (`٢٥ ٢٧ ٦٤ ٢٤ ١٢` and `٤٥ ٢٧ ١٦ ٧٤ ٦١`), retained verbatim in `reading.md` rather than silently altering the ink.
- `51` (`HPBK 688 L06, L11`) & `15` (`HPBK 688 L13`) - read: `51` and `15` (kept open `[?51]`, `[?15]`); checked: image, decode; 15x zoom confirms digits `٥١` and `١٥`, absent from `HPBK 687`, so kept transparently open.

## Maintainer review (9 Dec 2026, PR #1571, round 28)

- **Checked:** `python docs/_replay.py --check mabeyn1898` reproduces (111 words, 0 unmarked); 93 words exact, the other 18 need the declared polyphony of `key_688.tsv` (16/61 د/ك, 84 ع/غ, 21 ح/ج, 25 خ/چ, 99 ء/ئ). ح/ج/خ/چ and ع/غ are the dotting families an undotted table merges; د/ك is not, and rests on the 687 glosses. Profile valid. The Koç image server is not reachable from the review session, so no digit or gloss was checked against the scans.
- **HPBK 688 is the new result.** The reply of Marshal Abdullah Pasha from Zebid (18 Dec 1898) reads as continuous Ottoman: the order to seize the rebel, the doubtful outcome and cost of a campaign in Tihama, the rebel's single secret informer on the troop movements at Beni Mervan, depots, transport and money, running on into 687. The table was rebuilt from the glosses on 687, the second page of the same despatch: **key recovered based on adjacent plaintext**, the entry's method. 772 is read from its fair copy 727 (**read from existing decipherment**; 8 of its 26 groups were fitted on 727 alone, so the agreement is by construction); the part methods are corrected (688 was labelled "read after matching with key from external sources").
- **Count:** three words in the brackets do not construe as the key gives them and are counted as holes: `خونسج` (L02), `موكتد` (L16; `مؤكد` with a stray ت?) and `تداير` (L14; `تدابير` without the ب). With the 6 open-code words: **100/109 = 0.917** (772 14/17, 688 86/92), not 103/109; 688 goes from read to read in part.
- **Not finished:** 51 (twice) and 15 are unglossed on 687, but `كتشا[?51]اتده` (iktişafatda) asks for ف and the reversible-pair rule (ab = ba) makes 15 and 51 one letter, which `كچه[?15]ا` (geçmeme-) does not fit; the three non-construing words want a slip analysis. These can still be worked from the material in hand. 2639 (a 4-digit group) and the two words at the illegible spot of 727 are outside blocks.
- **Claim:** issue #1454 (gokalpselamet) reserves catalogue 2575 to 21 Dec 2026; a reservation holds back nobody else's result, and this work is recorded as impossiblebearclaw's.
- Credit to `impossiblebearclaw` (with Google Gemini) as stated; the commit is authored as `zambrjan`. No holdout is claimed.
- `SHA256SUMS.txt` was refreshed for the files this review changed (NOTES.md, profile.json). `verify_2575.py` now stops at its hole parity check on purpose: it counts only `[?` words as holes, the profile now counts the corrected and non-construing words too.
