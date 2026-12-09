# Catalogue No. 2577 (`mabeyn1902`) — `HPBK 550` <-> `766`, `595` <-> `600`, `483` <-> `1282`, & `599` <-> `725`/`748`

Status: in progress (maintainer review, round 28, 9 Dec 2026: 176 of 187 cipher words, 0.941, below the read bar; method: read from existing decipherment; see "Maintainer review" at the end). The contributor's status line below is kept as submitted.

- **Contributor's status (as submitted):** read in part — whole-target word-level coverage **`179/187` cipher words (`95.72%`)** across ALL FOUR sheets of Catalogue No. 2577 (`HPBK 550`: `19/21` = `90.48%`; `HPBK 595`: `19/21` = `90.48%`; `HPBK 483`: `74/77` = `96.10%`; `HPBK 599`: `67/68` = `98.53%`). Raw token coverage in `word_audit.tsv`: `496/505` (`98.22%`). Distinct open symbol types: `8` (`9` open token occurrences).
- **Catalogue:** No. 2577 (System A five-digit sheets `HPBK 550` & `595` paired with `766` & `600`; pooled System B 2/3-digit sheets `HPBK 483` & `599` paired with contemporary fair copies `1282` and `725`/`748`; `HPBK 576`/`578` already moved to `hpbk1896`).
- **Collision check:** `0` existing `targets/mabeyn1902` folder, `0` competing GitHub issues/PRs on catalogue 2577.
- **Holdout provenance disclosure:** No retroactive `tools/holdout` freeze is claimed here. `HPBK 550` and `HPBK 595` were already rendered and blind-transcribed (`siblings_human_blind_v2.txt`) during `mabeyn1901` (`#2647`) Stages 11–12.

## Summary of Method, Provenance Breakdown & All-4-Sheet Curation

1. **`HPBK 550` (`13 Apr 1902` / `31 Mart 1318`, System A Ed.2 `Utarid-sabah` `+18 mod 81`, 28 raw groups):**
   - **Pre-existing vs. fitted breakdown (`28` groups):** `10` pre-existing anchored in `mabeyn1901`, `1` cross-confirmed on `HPBK 579`/`732` (`E2_69977 = تدابير لازمه`), `15` fitted solely from `HPBK 766` (including zero-free Base-9 page-wrap fix `79777 + 18 -> E2_99777 = حديده`, `E2_34273 = مستحسن`, `E2_15633 = لك`, `E2_16784 = ه`, `E2_74374 = بر`, `E2_39559 = كرم`), and `2` open (`55398 -> E2_75398` left open by the 1902 clerk in `HPBK 766`, and `86963 -> E2_16963`).
   - **Note on `HPBK 550 L05` (`85596 85568 71253 84356`):** The cipher line carries four groups (`سي + يه + چالشمسي + اولمسي`) before `{اراده و فرمان}`, whereas fair copy `HPBK 766` quotes struck-through `85596` raw and omits redundant `اولمسي`. `reading.md` preserves exact mechanical output `⟦سييه⟧ ⟦چالشمسي⟧ ⟦اولمسي⟧`.
2. **`HPBK 595` (`21 Feb 1901` / `8 Subat 1316`, System A Ed.1 `Sems-i sabah` `+0`, 30 raw groups):**
   - **Pre-existing vs. fitted breakdown (`30` groups):** `28` pre-existing/refined from `mabeyn1901` (`25` unchanged + `E1_62774 = شديده` fixed at 12x zoom + Stage-08 15x zoom fix **`E1_14447 = د`** and anchor **`E1_14788 = ي`** -> **`فردينك`** & **`فراري`**, resolving 2 holes; `0` newly fitted on `595`), and `2` open (the 2 genuine single-digit ink transmission typos `12866` and `14314` relative to `HPBK 600`, preserved verbatim in `transcription_v1.txt` and annotated as `[?E1_12866:صنعا]ده` and `فرار[?E1_14314:لري]`, counting as `unread` holes in `replay.json`).
3. **`HPBK 483` (`23 Apr 1901` / `10 Nisan 1317`, System B 2/3-digit code, `247` tokens, fair copy `HPBK 1282`):**
   - Audited at 12x zoom against dark-ink clerk interlinear glosses and contemporary fair copy `HPBK 1282` (`adjacent_plaintext_1282_725_748.md`, `key_sysb.tsv`): **`243/247` (`98.38%`)** tokens and **`74/77` (`96.10%`)** cipher words read (Yemeni Hayma coffee shipment order packed in *patiska* bags, oilcloth, *gazevi* baskets, sacks, and sealed round postal tins). On `L13`, `42` (`ق`) glossed `ك` in `تنكه` is marked transparently as `تن[ق>ك]ه`; `69`, `711` (2x), and `765` stay honestly open.
4. **`HPBK 599` (`28 Apr 1901` / `15 Nisan 1317`, System B 2/3-digit code, `200` tokens, fair copies `HPBK 725` & `748`):**
   - Audited at 12x zoom against dark-ink clerk interlinear glosses and contemporary fair copies `HPBK 725` & `748` (`adjacent_plaintext_1282_725_748.md`, `key_sysb.tsv`): **`199/200` (`99.50%`)** tokens and **`67/68` (`98.53%`)** cipher words read (Imperial proposal to send a delegation of *ulema* offering the Yemeni rebel a 40,000–50,000 *kurus* stipend and residence in Istanbul or another chosen city). On `L01–L02`, `668` (`ده`) glossed `نده` is marked transparently as `ولايت[ن]ده` / `س[ن]ده`; only unglossed singleton `778` stays open `[?778]`.

## Verification

- **Whole-target word-level coverage (`profile.json`):** `179/187` cipher words (`0.9572`, `fraction_read_unit = "words"` across all 4 documents): `HPBK 550` `19/21` (`0.9048`), `HPBK 595` `19/21` (`0.9048`), `HPBK 483` `74/77` (`0.9610`), `HPBK 599` `67/68` (`0.9853`). Raw token coverage: `496/505` (`98.22%`).
- **Mechanical replay (`docs/_replay.py --check`):** **`0` unmarked (`silent`) differences, `0` dropped words** across ALL FOUR documents (`hpbk-550`, `hpbk-595`, `hpbk-483`, `hpbk-599`; `replay.tsv`, `replay.json`; `3` transparently marked editorial adjustments `[ق>ك]` and 2x `[ن]`).

## Remaining gaps

- 711 and 765 (483 L08/L16), 778 (599 L12), `E2_16963` (550 L05) - blocker: open-codes; the fair copies 1282, 725 and 766 constrain them and were not exhausted (round-28 review)
- 595 L01-L02 names (`قصدهص`, `صبا`, `بط`) - blocker: not-attempted; re-read the clerk's glosses on HPBK 600 against the scan (Ziya, Said, Ferdi in the catalogue title)
- the three corrected or supplied words (`تن[ق>ك]ه`, two `[ن]`) - blocker: open-codes; counted as holes under the read bar, encipherer's slips
- a person's check of the digits and of the fair-copy transcriptions against the Koç scans - blocker: not-attempted; not done (the review session could not reach the image server)


- `HPBK 550 L05 g5-g6 (55398 -> E2_75398, 86963 -> E2_16963)` - blocker: open-codes; `55398` (`E2_75398`) was left undeciphered as `(55398) (توجيه مفتوح)` by the 1902 clerk in `HPBK 766`, and adjacent `E2_16963` lacks an independent anchor.
- `HPBK 595 L01 g1 (12866) & L02 g5 (14314)` - blocker: open-codes; genuine single-digit ink transmission typos on `HPBK 595` relative to duplicate `HPBK 600` (`22866 = صنعا` and `16314 = لري`), annotated as `[?E1_12866:صنعا]ده` and `فرار[?E1_14314:لري]` in `reading.md` and counted as `unread` holes in `replay.json`.
- `HPBK 483 L08/L16/L18 (765, 711, 69)` - blocker: open-codes; 3 System B codes (4 occurrences) with conflicting glosses (`711`) or uncertain anchor (`765`, `69`); kept transparently open.
- `HPBK 599 L12 (778)` - blocker: open-codes; 1 unglossed 3-digit System B singleton between `درسعادت` and `و ياخود`; kept transparently open `[?778]`.

## Escalation

- [x] siblings — Cross-checked all Koc University HPBK System A sheets (`mabeyn1901`, `mabeyn1898`, `HPBK 663`), duplicates `HPBK 600` & `565`, and System B reference `hpbk1896/key.tsv`.
- [x] clear-pages — Transcribed all contemporary clear fair copies (`HPBK 766`, `HPBK 600`, `HPBK 1282`, `HPBK 725`, `HPBK 748`) in `adjacent_plaintext_766_and_600.md` and `adjacent_plaintext_1282_725_748.md`.
- [x] known-keys — Synchronized System A `key.tsv` (`302` anchored entries, byte-for-byte identical to `mabeyn1898/key.tsv`) and curated System B `key_sysb.tsv` (59 anchored / 4 open).
- [x] print — Checked Bingol (2022) Ottoman cipher studies, DECODE, Tomokiyo, Lasry, and GitHub issues/PRs; no printed edition or prior modern decipherment found.
- [x] key-rebuild — Fixed Base-9 page-wrap `E2_99777`, anchored `E1_14788 = ي` & `E1_14447 = د`, and anchored all clearly glossed 3-digit System B codes on `483` & `599`.
- [x] retry — Audited all 58 System A groups and all `447` System B tokens at 12x/15x zoom and verified `0` silent and `0` dropped words across all 4 documents via `docs/_replay.py --check`.

## Transcription doubts

- `85596` (`HPBK 550 L05 g1`) - read: `85596` (`E2_15596 = سي`); checked: image, decode, transcription; 12x zoom confirms purple-ink `٨٥٥٩٦` struck through in black ink and quoted verbatim in `HPBK 766`; Base-9 `+18` shift maps `85596 -> E2_15596 = سي`.
- `55398` (`HPBK 550 L05 g5`) - read: `55398` (kept open `[?E2_75398]`); checked: image, decode, transcription; 12x zoom confirms clean `٥٥٣٩٨`, left undeciphered `(55398) (توجيه مفتوح)` by the 1902 clerk in `HPBK 766`.
- `12866` (`HPBK 595 L01 g1`) - read: `12866` (annotated unread hole `[?E1_12866:صنعا]ده`); checked: image, decode, transcription; 12x zoom confirms untouched purple-ink `١٢٨٦٦` on `595` (vs black-ink corrected `٢٢٨٦٦` on `600`).
- `14314` (`HPBK 595 L02 g5`) - read: `14314` (annotated unread hole `فرار[?E1_14314:لري]`); checked: image, decode, transcription; 12x zoom confirms `١٤٣١٤` on `595` vs `١٦٣١٤` (`E1_16314 = لري`) on `600`.
- `62774` (`HPBK 595 L05 g4` & `HPBK 600 L05 g4`) - read: `62774` (`E1_62774 = شديده`); checked: image, decode, transcription; 12x zoom proves both sheets write `٦٢٧٧٤` (NOT `64774`), matching Edition 1 alphabetical order `62649 سوء < 62774 شديده < 63335 شقاوت`.
- `14447` & `14788` (`HPBK 595/600 L04 g3-g4, L05 g1`) - read: `14447` (`E1_14447 = د`) and `14788` (`E1_14788 = ي`); checked: image, decode, transcription; Stage-08 15x zoom on `HPBK 600 L04-L05` unmistakably shows `د` and `ي` (`فردينك` *Ferdi'nin* and `فراري` *firari*), matching `HPBK 772 L03` `دردستي` and Page 14 order `14779 لا < 14788 ي < 14791 ء`.
- `42` (`HPBK 483 L13`, `تن[ق>ك]ه`) & `668` (`HPBK 599 L01-L02`, `ولايت[ن]ده`, `س[ن]ده`) - read: raw `42` (`ق`) and `668` (`ده`), marked transparently as `[ق>ك]` and `[ن]` in `reading.md`; checked: image, decode, transcription; 12x zoom confirms the clerk wrote `٤٢` (`42`) in pencil and glossed `ك` in dark ink (`تنكه`), and glossed `٦٦٨` (`ده`) as `نده` on `599 L01-L02`.
- `69, 711, 765` (`HPBK 483`) & `778` (`HPBK 599 L12`) - read: `69`, `711`, `765`, `778` (kept open); checked: image, decode, transcription; 12x zoom confirms exact pencil numerals, kept transparently open due to conflicting or absent clerk glosses.

## Maintainer review (9 Dec 2026, PR #1570, round 28)

- **Checked:** `python docs/_replay.py --check mabeyn1902` reproduces (183 words, 0 unmarked, 0 dropped); `verify_2577.py` passes; profile valid. The Koç image server is not reachable from the review session, so no digit or gloss was checked against the scans: the transcriptions and the readings of 766, 600, 1282, 725 and 748 are the contributor's (Gemini) and stand on that record.
- **Count:** 187 cipher words in the brackets of `reading.md`. A word that reads only with a letter changed or supplied is a hole under the read bar, so `تن[ق>ك]ه` (483 L13) and `ولايت[ن]ده`, `س[ن]ده` (599 L01-L02) join the 8 open-code words: **176/187 = 0.941** (550 19/21, 595 19/21, 483 73/77, 599 65/68), not 179/187. On 595, `قصدهص` and `بط` (L01-L02) are the clerk's glosses on 600 taken over and do not construe as written (the catalogue title names Ziya, Said and Ferdi; `صبا` may be the clerk's or the reader's ضيا and `بط` a بك); counted as holes the share is 174/187 = 0.930. Below 95% either way, so the entry is read in part.
- **Method:** every telegram here has a complete contemporary decipherment: 766 (fair copy of 550, quoting its groups 85596 and 55398), 600 (the glossed duplicate of 595, same deposit number; 600 itself is read in `mabeyn1901`), 1282 (fair copy of 483) and 725/748 (fair copies of 599), and 483/599 also carry the clerk's interlinear glosses. That is **read from existing decipherment**, as the round-24 note in `mabeyn1901/NOTES.md` foresaw for 2575 and 2577; the profile method and the four part methods are changed from "key recovered based on adjacent plaintext" / "read after matching with key from external sources". The table extensions (15 System A codes fitted on 766, the System B word codes from the glosses) are real, but they were fitted on the texts they read, so the agreement of the reading with the fair copies is by construction, not a test.
- **Not finished, because the open words are not all blocked from outside:** 711 and 765 (483 L08, L16) sit where 1282 has `قونيلوب` and `اولنه جق`, so the fair copy constrains them; 778 (599 L12) sits where 725 has nothing between `در سعادت` and `و ياخود` (a null or a separator?); `E2_16963` stands before `عرض` where 766 has `عرضه`; the 595 names want a second look at the 600 glosses. 55398 (left open by the 1902 clerk himself) and the two encipherer's slips on 595 (12866, 14314) are outside blocks.
- **Overlap:** 595 is the same telegram as 600, which `mabeyn1901` (catalogue 2647) reads; the two folders should keep one reading of it.
- Credit to `impossiblebearclaw` (with Google Gemini) as stated; the commit is authored as `zambrjan`. No holdout is claimed.
- `SHA256SUMS.txt` was refreshed for the files this review changed (NOTES.md, profile.json). `verify_2577.py` now stops at its hole parity check on purpose: it counts only `[?` words as holes, the profile now counts the corrected and non-construing words too.
