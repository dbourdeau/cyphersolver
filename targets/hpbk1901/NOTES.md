# hpbk1901: Mabeyn to the Yemen vilayet, System B, April 1901: HPBK 483 and 599 (catalogue 2577)

Status: in progress (no page yet). Both sheets are read since 30 December 2026: 141 of 143 cipher words (0.986) with the glosses and fair copies of the time. By the key alone (round-31 review, 9 Dec 2026) 135 of 143 (0.944); 483 is 73/77 (0.948) and 599 is 62/66 (0.939). Read from existing decipherment: the fair copies HPBK 1282 (483) and 725/748 (599) and the clerk's glosses on both sheets.

30 December 2026: 483 (76 of 77) and 599 (65 of 66) set to read by the rule of issue #4889 (words written over the cipher at the time, or given by a clear copy of the same message, count).

- **Credit:** `impossiblebearclaw`, working with Google Gemini (PRs #1570 and #1613; the commits are authored as `zambrjan`). Brice Dudout's independent blind reading of 599 (frozen with FreeTSA on 3 Dec 2026; his comment on PR #1570) was reconciled in PR #1613.
- **Why a separate folder:** these two sheets use the System B table of `hpbk1896` (catalogue 2646), and hpbk1896's NOTES list them as untranscribed. That target is written up, so in the round-31 split (one key, one folder) they were moved out of `mabeyn1902` into this sibling rather than into its page. `hpbk1896/NOTES.md` links here. The System A sheets of `mabeyn1902` (550, 595) are now in `mabeyn1901/sheets_550_595_772/`. The contributor's full notes stay in `mabeyn1902/NOTES.md`, and the earlier profile is in `mabeyn1902/profile.pre-split.json`.
- **Source:** Koç University, HPBK (CC BY-NC-ND 3.0), items 483 and 599 (cipher), 1282, 725 and 748 (fair copies); IIIF links in `frames.tsv`.

## The sheets (contributor's summary, as submitted in PR #1613)

3. **`HPBK 483` (`23 Apr 1901` / `10 Nisan 1317`, System B 2/3-digit code, `247` tokens, fair copy `HPBK 1282`):**
   - Audited at 12x/20x zoom against dark-ink clerk glosses and contemporary fair copy `HPBK 1282` (`adjacent_plaintext_1282_725_748.md`, `key_sysb.tsv`): **`243/247` (`98.38%`)** tokens and **`73/77` (`94.81%`)** cipher words read (counting both open codes and corrected words as holes). Stage-09 20x audit proved `L16` token 2 is pencil `641` (clerk struck through `محل` and wrote `اولنه`), marked `[محل>اولنه][?711:جق]`, alongside `تن[ق>ك]ه` (`L13`) and open `69`, `711`, `765`.
4. **`HPBK 599` (`28 Apr 1901` / `15 Nisan 1317`, System B 2/3-digit code, `196` tokens, fair copies `HPBK 725` & `748`):**
   - Audited at 20x zoom against dark-ink clerk glosses, fair copies `HPBK 725` & `748`, and `bdudout`'s FreeTSA-frozen 3 Dec 2026 blind reading (reconciling all 7 diffs, applying 8 ink corrections): **`195/196` (`99.49%`)** tokens and **`62/66` (`93.94%`)** cipher words read (counting `[?778]`, 2x supplied `[ن]`, and `ك[و>ن]د` as holes).

## Key and checks

- `key_sysb.tsv`: the hpbk1896 System B values with the three-digit codes glossed on 483 and 599 (59 anchored, 4 open: 69, 711, 765, 778). Brice Dudout's blind test of the same table on HPBK 477 and 486 gave 0.890 on 291 glossed tokens, against 0.254 for the best shuffled control (his comment on PR #1570; the protocol files are not in the repository).
- `docs/_replay.py --check hpbk1901` reproduces (438 units, 0 unmarked). `verify_483_599.py` passes; it is the contributor's `verify_2577.py`, cut to these two sheets.

## Count (19 Nov rule)

The count is 143 cipher words inside the brackets with 8 holes, 135 of 143 (0.944):

- 483 is 73/77: 711 twice, 765 and 69 are open codes, and `تن[ق>ك]ه` is a corrected word.
- 599 is 62/66: `[?778]` is an open code, two words have a supplied ن, and `ك[و>ن]د` is pencil 36 glossed ن.

A word broken at a line end counts as two words. Joined up, the shares fall slightly (483 about 67/71). By this count both sheets are read in part; with the words of the time they are read (30 December 2026).

## HPBK 483 page 2 (gokalpselamet, 10 Dec 2026)

Koç page 482, the second page of 483, carries 3 lines of numerals with the clerk's letters before the signature. The
codes 568 and 674 on its last line occur nowhere in `transcription_483.txt`, so the page looks untranscribed. See
`../hpbk1896/gokalpselamet/NOTES.md` section 1. Nothing here is changed.

## Remaining gaps

- `HPBK 483 L08/L16/L18 (765, 711, 69) & L13/L16 telegraph slips (42, 641)` - blocker: open-codes; 20x zoom confirms `711` carries conflicting clerk glosses (`L08 قونيلـ` vs `L16 جق` vs `hpbk1896 مرسول عرضي`), `765` has struck-through `قونوب`, `69` is unanchored, and telegraph slips `42 -> ك` (`تن[ق>ك]ه`) and `641 -> اولنه` (`[محل>اولنه][?711:جق]`) count as holes under `#1592`.
- `HPBK 599 L12 (778) & L01/L02/L13 editorial/slip words` - blocker: open-codes; 20x zoom confirms unglossed `778` (no corresponding word in `HPBK 725`, confirmed by `bdudout`), plus 2x supplied `[ن]` on `668` and pencil slip `36 -> ن` (`ك[و>ن]د`) counted as holes under `#1592`.
- why not finished - blocker: open-codes; 711 and 765 sit where 1282 has `قونيلوب` / `اولنه جق`, and their glosses conflict. That has been tried, but not against the other System B sheets of hpbk1896, where 711 is glossed `مرسول عرضي`. Until that comparison is made, the gap is not shown to be blocked from outside.
- HPBK 483 page 2 (Koç image 482): three lines of numerals with the clerk's letters before the signature, not in `frames.tsv`, `transcription_483.txt` or the 73/77 count (gokalpselamet, PR #1776; codes 568 and 674 on it occur nowhere in the transcription) - blocker: workable; the image is public on the Koç IIIF server, refused only to the review session; transcribe, decode with `key_sysb.tsv` and count
- a person's check of the digits against the Koç scans - blocker: not-attempted; the 20x readings are the contributor's own, and the image server is refused from the review session.

## Escalation

- [x] siblings - the hpbk1896 System B sheets and Dudout's blind reading of 599 were compared.
- [x] clear-pages - the fair copies 1282, 725 and 748 are transcribed (`adjacent_plaintext_1282_725_748.md`).
- [x] known-keys - the hpbk1896 table was extended into `key_sysb.tsv`.
- [x] print - Bingöl (2022), DECODE, Tomokiyo, Lasry and the GitHub issues and PRs checked: none.
- [x] key-rebuild - the glossed three-digit codes were anchored (245 = يمن, 82 = اجرا ...).
- [ ] retry - 711 against all hpbk1896 occurrences.

## Transcription doubts

- `641` (`HPBK 483 L16`), `42` (`HPBK 483 L13`), `765`, `711`, `69` (`HPBK 483`) - read: `641` (`[محل>اولنه]`, corrected from `741`), `42` (`تن[ق>ك]ه`), and open `765`, `711`, `69`; checked: image, decode, transcription; Stage-09 20x zoom confirms `L16` token 2 is identical `٦٤١` (`641`) to `L17` (`محل`), with `محل` crossed out by the clerk and replaced by `اولنه`; `711` carries conflicting glosses (`L08 قونيلـ` vs `L16 جق` vs `hpbk1896 مرسول عرضي`) and `765` has struck-through `قونوب`, so `69`, `711`, `765` stay open.
- `778` (`HPBK 599 L12`) - read: `778` (kept open `[?778]`); checked: image, decode, transcription; 20x zoom confirms sharp `٧٧٨` (distinct from curved `٦` in `669` directly below), unglossed (independently confirmed by `bdudout`), with nothing between `درسعادت` and `و ياخود` in `HPBK 725`.
- `245` (`HPBK 599 L01 & L07`, `bdudout` diff #1) - read: `245` (`يمن`, corrected from `395`, +2 corrections); checked: image, decode, transcription; 20x zoom confirms `٢٤٥` (`245`) matching `bdudout`'s FreeTSA-frozen 3 Dec 2026 blind reading (`165/180 = 91.67%` agreement after `٢->٣`); anchored `245 = يمن` in `key_sysb.tsv`.
- `154` (`HPBK 599 L03`, `bdudout` diff #2) - read: `154` (`شقي معهود`, vs `bdudout` `152`); checked: image, decode, transcription; 20x zoom confirms fold-crossed curved `٤` (`154`), matching `hpbk1896/key.tsv` `154 = شقي معهود`.
- `L05` `مركب هيئت` (`HPBK 599 L05`, `bdudout` diff #3) - read: `38 55 41 66 35 33 33` (removed phantom `66 55`, +2 corrections); checked: image, decode, transcription; 20x zoom confirms `bdudout` was right — the pencil goes straight from `66(ب)` to `35(ه) 33(ي) 33(ئ)` without `66 55` (clerk inserted a small dark-ink `ب` interlinearly; fair copy `725` writes `مركب بر هيئت`).
- `82` (`HPBK 599 L07`, `bdudout` diff #4) - read: `82` (`اجرا`, corrected from `84`, +1 correction); checked: image, decode, transcription; 20x zoom confirms crisp `٨٢` (`82`) matching `bdudout`, glossed `اجرا` by the clerk (synonym slip vs `hpbk1896` `82 = ايفا`, `84 = اجرا`).
- `51` (`HPBK 599 L11`, `bdudout` diff #5) - read: `51` (`ش` in `معاش`, vs `bdudout` omitted); checked: image, decode, transcription; 20x zoom confirms both `51`s (`غروش` and `معاش`) are crisp `٥١` with dark-ink `ش` directly above them.
- `36` (`HPBK 599 L13`, `bdudout` diff #6) & `{و ياخود}` (`L12`) - read: `L12` ends `{و ياخود}` (removed phantom `36 57`, +2 corrections) and `L13` reads `41 36 57` (`ك[و>ن]د`, corrected `37 -> 36`, +1 correction); checked: image, decode, transcription; 20x zoom confirms `bdudout`'s `26` (`36` after `٢->٣`) in the pencil ink of `L13` with dark-ink gloss `ن` (matching `HPBK 725`'s `كندوسنك`), counted as a hole under `#1592`.
- `L15–L16` cell counts (`HPBK 599 L15–L16`, `bdudout` diff #7) - read: 12 tokens on `L15` (`يرده معززا و مر`) and 12 tokens on `L16` (`فها اقعادي تعل`); checked: image, decode, transcription; 20x zoom confirms all 24 pencil cells and dark-ink glosses (`L14` ends `{ايده جكي ديكر} 66 55` = `بر`).

## Maintainer reviews

- **Round 28 (PR #1570):** the method was set to read from existing decipherment. Corrected and supplied words were counted as holes.
- **Round 31 (PR #1613):** the four differences adopted from Dudout's reading were checked against his comment. The target was split by key: the System A sheets went to `mabeyn1901`, and the System B sheets came to this folder. 135/143 (0.944), in progress. Reading reviews are by an AI agent for the maintainers, not a person.
