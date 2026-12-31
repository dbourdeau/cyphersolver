# ogrodzki1774: Ogrodzki's cipher letters to Psarski at Spa, 1774 (AGAD Zbiór Popielów 84), with the Spa key of 12 Aug 1774

Status: in progress

Catalogue 434 ("St Petersburg to Ogrodzki, ciphered leaves of 1769-70") needs a correction. ZbPop 84 holds the 1765-72
Petersburg letters to Ogrodzki only as French clear copies (scans 2-581). The cipher in the unit is a run of letters from
Jacek Ogrodzki in Warsaw to Psarski at Spa in 1774 (scans 582 = 585, 584 + 590, 586, 587, 589), in Polish with French
passages. Their key is the cabinet key "Cyfra dana JWPanu Psarskiemu odjeżdżającemu do Spa dnia 12 Aug. 1774", AGAD
Zbiór Popielów 454, scans 22 (cover and rules), 23 (table), 24-26 (copy). The key on ZbPop 84 scans 591-593 is the 1765
Petersburg nomenclator; it does not fit these letters.

Result plainly: two of the four pre-registered pages miss the 65 % line (s584, s582L) and two pass; no page is read to the project's read bar.
Update of 6 Dec 2026: page B (s584 L02-L17) is recorded as read at the blind judge's **group share** 337/352 = 95.74 % (owner's ruling that a result above 95 % is read; section "Page B recorded as read" at the end). It is a share of groups, not of words.
Outcome method: read after matching with key from external sources (the method of the key). Class: "read in part", as
ruled in #1239 (review round 6: partial, two of four pre-registered pages miss). The independent audit of PR #1227
(4 Dec 2026, after that snapshot) proposes "not read": no reading builds sentences and no read share has been measured
(fraction_read "unknown"; the 1.0 filed before was key coverage, not a read share). The class is left as ruled for the
maintainers to decide. Blind strict judges found groups in sense
on six judged pages. **Three of the six are under the 65 % line: s587L 90/141 = 63.8 %, s584 218/352 = 61.9 %, s582L
389/605 = 64.3 %.** Three are at or above it: s589L 367/495 = 74.1 %, s587R 240/349 = 68.8 %, s582R 195/289 = 67.5 %.
Of the four pre-registered R4 pages two pass and two fail. Pooled figures (R4 1042/1595 = 65.3 %, held-out 457/636 = 71.9 %)
are given below for disclosure only; they are group shares, not word shares.

AI work, not checked by a person.

Credits
- Andrew Aymeloglu (issue #1098, 30 Nov 2026): found ZbPop 84 online and the 1765 key on scan 591.
- Malcolm McBratney (Brisbane), working with Claude (Anthropic): Spa key match in ZbPop 454, transcription, decode,
  controls, blind judging.
- The key: contemporary (King's cabinet, 12 Aug 1774), AGAD.
- Brice Dudout: independent identification of the Spa key for these letters on 1 Dec 2026 (not posted; he stopped his
  parallel reading when PR #1227 appeared), and a cross-check of our key and transcription on 4 Dec 2026 (PR #1227 comment).

Addressee: Psarski at Spa. Clear opening of s586R: "Odebrałem drugi List WMPana pod datą w Spa 12 Octobr."; the key's title.
Letters: No 1 Warsaw 8 Oct 1774 (s584), No 2 Warsaw 5 Nov 1774 (s586-587), No 3 23 Nov 1774 (s588, clear), s589, s582 (date
not settled: its clear text cites the Austro-Turkish convention of 6 Jul 1771; the content fits 1773-74).

## Figures of record (blind strict judges)
| page | role | groups judged | sense | share | pre-registered line |
|---|---|---|---|---|---|
| s589L | held-out (R2) | 495 | 367 | 74.1 % | - |
| s587L | held-out (R2) | 141 | 90 | 63.8 % | - |
| R2 total | | 495 + 141 = 636 | 367 + 90 = 457 | 71.9 % | - |
| s587R | R4 page A | 349 | 240 | 68.8 % | pass (>= 65 %) |
| s584 L2-17 | R4 page B | 352 | 218 | 61.9 % | FAIL |
| s582L | R4 page C | 605 | 389 | 64.3 % | FAIL |
| s582R | R4 page D | 289 | 195 | 67.5 % | pass |
| R4 pooled | | 349 + 352 + 605 + 289 = 1595 | 240 + 218 + 389 + 195 = 1042 | 65.3 % | - |
With the R4 judge's flagged lenient calls removed: s587R (240 - 8)/349 = 232/349 = 66.5 %, s582R (195 - 6)/289 = 189/289 = 65.4 %
(both still >= 65 %); all 42 lenient groups removed, pooled (1042 - 42)/1595 = 1000/1595 = 62.7 %.
R2 judge counted 495 groups on s589L where the decoder has 502 non-null groups; 12 of the 502 are cut to an empty value; the
7-group difference is explained in decode/post_judge/POST_JUDGE_SECONDARY.md.
Page map of the R4 packet: page_A s587R, page_B s584, page_C s582L, page_D s582R (decode/r4/PACKET_MAP_PRIVATE.tsv).

## Controls
5,000 shuffles per null at seeds 20261112 and 7, unless stated.
| round | scorer | key-shuffle rank | ciphertext-shuffle rank | when fixed |
|---|---|---|---|---|
| R1 | v1 letter trigrams (lexicons) | 4,151 / 4,098 FAIL | 1 / 1 | before run, not pre-registered |
| R1 | v2 letter trigrams (Deboli text) | 1,054 / 1,049 FAIL | 1 / 1 | after v1 |
| R1 | v3 junction trigrams | 1 / 1 | 1 / 1 | after v1 and v2 failed |
| R1 | pre-registered word coverage, unstratified key shuffles | 415 / 389 FAIL | 1 / 1 | frozen before run |
| R4 | pre-registered word coverage, key shuffles stratified by band | 1 / 1 pooled and on each page | 1 / 1 | frozen before run; tested on working pages only |
R4 per page, real coverage and stratified-shuffle maximum (seed 20261112 / 7): s587R 0.7778 (0.7050 / 0.6753); s584 0.7734
(0.6993 / 0.6973); s582L 0.8088 (0.6932 / 0.6744); s582R 0.8066 (0.7143 / 0.6971). Pooled 0.7931 (0.6697 / 0.6628).
Unstratified (secondary): pooled rank 12 / 8; per page 65/47, 85/70, 11/8, 22/14.
Corpus for all word scorers: 12 Deboli 1789 Polish despatches, md5-of-md5s 9c41576acdf36f4ca8267b6222b4f8c2 (asserted).

## Forking paths (full disclosure, in order)
1. R1: the held-out pages s587L and s589L were drawn by seed 20261204 before transcription. The key (v2) and the
   transcriptions were frozen before decoding. Scorers v1 and v2 failed on key shuffles; v3 was chosen after seeing that.
   A pre-registered word-coverage control then also failed on key shuffles (rank 415 / 389).
2. R2: a blind strict judge scored the held-out decode at 457/636 = 71.9 %. That is the figure of record for those pages.
3. R3, after the judge: the looped-σ groups were re-transcribed (19 groups changed, tx v2) and key v4 was made (688 -> 687
   swoy; 646 ości). Both changes were made after reading the judge's error notes. The re-decode of the held-out pages
   with v4 is a secondary figure only and was not re-judged.
4. R4: a new control (key shuffles stratified by band) was pre-registered with page order, σ rule, scoring rule and pass line,
   and was tested beforehand on the working pages s586R and s589R only, not on the held-out or R4 pages. The R4 pages were then
   transcribed, frozen, decoded once with v4 and judged by a fresh blind judge.
5. The transcriber knew the key throughout, so no transcription is blind. Before R4, a few doubtful glyphs on held-out lines
   1-6 were settled with the meaning in view.
6. Under the R4 rule two pages pass (s587R, s582R) and two fail (s584, s582L).
7. An early statistical argument against the 1765 key (no 8s, P = 2.9e-10) was wrong (σ read as 0) and was withdrawn.
8. Protocol (added 4 Dec 2026, audit of PR #1227, S6). The R2 draw (`HELDOUT_DRAW.txt`, seed 20261204) and the R4
   pre-registration (`prereg/FREEZE_PREREG_R4.txt`) are frozen and stamped (`timestamps/`), but they are not in the
   `tools/holdout` format of README Conventions "Held-out tests are frozen and published before they are measured
   (27 Nov 2026)": no `verification/MANIFEST_vN.sha256`, no `tools/holdout` run, no `RESULT_vN.json`. The order rests on
   the RFC 3161 and OpenTimestamps stamps and the contributor's record, not on that protocol. A next test (key v5 on
   pages not yet judged, e.g. ZbPop 1) is to be run in that format.
9. The control that passes was chosen after three that failed (added 4 Dec 2026, audit S2). On key shuffles, scorer v1
   (rank 4,151 / 4,098), scorer v2 (1,054 / 1,049) and the pre-registered R1 word-coverage control (415 / 389) failed;
   the R4 control (key shuffles stratified by band) was then designed, pre-registered and passed (rank 1). It shows the key
   beats shuffles that keep each band's values; it does not show the key beats any shuffle of its values: under
   unstratified key shuffles the pooled R4 rank is 12 / 8, per page 65/47, 85/70, 11/8, 22/14. The profile's
   `verification` entry "matched control" means this stratified control, and its notes now say so.

## Caveats
- σ: in the hand of the key and of most letters, 8 is a looped σ, easily read as 0; s589 has a plain 8.
- Dash rule: as frozen, a dash under a group cuts its first letter; many line-initial dashes may be line marks. Kept as frozen.
- 688: has no value in v4 (the table's 687 was misread as 688 in v1-v3); s589 uses 688.
- 314 decodes "py" where "ra" or "po" fit (s589L L04, L15, L18); the original and the copy agree on 314 py.
- Sense was judged by model agents. No person has checked a passage against the images.

## Transcription doubts

Added 4 Dec 2026 (audit of PR #1227, S5). README Conventions, "Doubtful signs are checked, not carried (20 Nov 2026)".
Counts are of groups carrying a `?` mark, by script over each file (not by eye); `[?]` is not used.

| file | role | `?` groups | listed (line:group) |
|---|---|---|---|
| `transcription/r4/tx_s587R.txt` | R4 page A | 4 | 08:388? 12:1082?^ 17:388? 17:387? |
| `transcription/r4/tx_s584.txt` | R4 page B | 8 | L02:88? L05:88? L06:580?_b L06:188? L09:358? L10:580?_c L14:189? L15:184? |
| `transcription/r4/tx_s582L.txt` | R4 page C | 17 | 02:187? 03:189? 07:189? 07:3782? 08:686? 08:188? 09:38? 09:188? 11:983? 11:319? 12:387? 12:811? 14:687? 17:1003? 17:189? 17:983? 27:385? |
| `transcription/r4/tx_s582R.txt` | R4 page D | 5 | 03:489? 08:369? 09:498? 10:148? 11:188? |
| `transcription/heldout/s589L.txt` | held-out (R2) | 18 | 01:29? 04:083? 04:355? 05:123? 06:166? 07:683_f? 08:311? 10:106? 11:1049_b? 12:123? 13:683_f? 16:69? 17:598_c? 18:1079_b? 20:50? 24:345? 24:377? 25:45? |
| `transcription/heldout/s587L.txt` | held-out (R2) | 9 | 01:388? 01:8162? 01:573_d? 02:608_e? 02:810? 02:687? 03:688? 03:818? 04:188? |
| `transcription/working/s586R.txt`, `s589R_WORKING.txt` | working pages | 19 and 3 | not listed (not test pages) |

R4 pages 4 + 8 + 17 + 5 = 34; held-out 18 + 9 = 27.

- State: none of these is settled on the image by a second reader. All were frozen as marked and decoded as read: the
  decoder (`scripts/decode.py`, `decode_line`) gives a `?` group its key value and carries a doubt flag, so a doubt can
  raise or lower a judged figure.
- Settled with the meaning in view: while transcribing the held-out pages, the transcriber looked at the meaning of a
  few groups on s587L lines 1-6 and s589L lines 1-6 to settle σ against 0 and 79 against 29
  (`decode/heldout/SENSE_LEDGER.md`, caveat). Which groups were settled that way is not recorded group by group; those
  lines are not blind. The transcriber knew the key on every page (Forking paths 5), so no transcription here is blind.
- After the judge: `transcription/heldout/TX_V2_CHANGES.tsv` lists 23 changes (s586R 19, s587L 2, s589L 2), 7 of them to
  groups marked `?`, made after reading the judge's notes; the v2 decodes are secondary only. `transcription/r5/tx_s584_v2.txt`
  settles s584 L06 and L10 `580?` as 500 (Brice Dudout's reading, checked on the image after the PR; secondary only).
- Not done: a key-naive second transcription of the R4 and held-out pages, and an image check of each `?` group.

## Remaining gaps
- No person has checked a passage against the images. Blocker: needs a person.
- s584 (R4 61.9 %, later passes 94.89 % and 95.74 %; see the two sections at the end), s582L and the held-out s587L below the 65 % line in the R4 and R2 judging; the judge's NOT lists point to transcription and dash-rule
  questions. Blocker: none (re-look the images; any change is post-judge and must be labelled so).
- The three letters are read in sentences (`lot1/`, 31 Dec 2026): 1,022 of 1,139 cipher words. The other 117 words have a corrected, supplied or
  dropped letter, or a doubtful group; the corrected groups and doubtful places are listed in `lot1/NOTES.md` and `lot1/texts-polish.md`. Blocker: workable
  (mark them in the running text and look at them on the image).
- 688 and the 18 key rows still doubtful after comparison with the copy. Blocker: image quality; no second copy found.
- No contemporary decipherment or clear copy found (ADJACENT_SEARCH.md). Blocker: none in AGAD inventory; Psarski family
  papers outside AGAD not searched.
- Transcription doubts: 34 `?` groups on the R4 pages and 27 on the held-out pages are not settled on the image, and every
  transcription was made with the key known (see Transcription doubts). Blocker: none (a key-naive second transcriber).
- Not in the 27 Nov 2026 `tools/holdout` format (Forking paths 8). Blocker: none (next test).

## Escalation
Siblings: all six cipher page-sides in ZbPop 84 have been transcribed and decoded (two held-out, four pre-registered, two working).
Clear pages: the clear Polish openings give addressee and dates. Known keys: the 1765 key, Branicki and the 1773 Psarski keys were
ruled out; the Spa key was found. Key rebuild: not needed. Next: ZbPop 1 (23 letters of Ogrodzki, 1775: probably later letters
in the same series) and ZbPop 320 (deciphered Petersburg letters from 13 Jun 1774).

## Files
key/ (v1-v4 TSV with evidence, rules, freezes, P-row comparison, v4 changes, the 1765 key); transcription/ (heldout, working,
r4, fit; crops_v2/ holds only the list of removed AGAD crops by SHA-256); scripts/; decode/ (heldout, post_judge, working, r4); prereg/ (R1 and R4); judge/ (r2_heldout, r4 in/out/scripts);
READING (decode/heldout/READING_heldout.md, decode/working/READING_*.md, READING_R4_PL.md, READING_R4_EN.md); PRIOR_ART.md;
ADJACENT_SEARCH.md; SURVEY.md; HELDOUT_DRAW.txt; timestamps/ (RFC 3161 and OpenTimestamps for every freeze and result).

### Machine paths

Added 4 Dec 2026 (audit of PR #1227, S3). A grep of the folder for `/home/`, `/tmp/`, `/Users/` and drive letters found
the working paths on 17 lines in 10 files. Three files are not frozen and were fixed on 4 Dec 2026:
`judge/r4/scripts/score.py` and `notlist.py` (line 4) now find `judge/r4/` from their own location, so they run from the
folder as filed (rerun from another directory: the four ledgers `JUDGE_page_A-D.tsv` came out identical to the filed ones,
A 240/349, B 218/352, C 389/605, D 195/289; note that `score.py` rewrites `judge/r4/out/`); `PRIOR_ART.md` line 4 no
longer names the local path of the catalogue copy. The other seven are frozen (their md5 or SHA-256 is in the freeze or
stamp named) and keep the working path, because an edit would break that hash:

| file | lines | frozen in | the path means |
|---|---|---|---|
| `prereg/CONTROL_PREREG.md` | 8 | `prereg/FREEZE_PREREG.txt`, `timestamps/prereg` | the corpus: `targets/deboli1789/clear/*.txt` of the repository |
| `scripts/control_prereg.py` | 7 | `prereg/FREEZE_PREREG.txt`, `timestamps/prereg` | the same corpus |
| `scripts/control_r4.py` | 8 | `prereg/FREEZE_PREREG_R4.txt`, `timestamps/stamp_prereg_r4` | the same corpus |
| `scripts/controls.py` | 18, 29 | `timestamps/stamp_result_heldout` | `lang/lexicons/pl.json.gz` and `fr.json.gz` of the repository; this folder's `scripts/decode.py` |
| `scripts/controls_v2.py`, `controls_v3.py` | 26, 37 | `timestamps/stamp_result_heldout` | the corpus; this folder's `scripts/decode.py` |
| `scripts/make_packet.py` | 2, 3, 10, 24, 26 | `timestamps/stamp_result_r4` | `key/key_spa_v4.tsv`; `scripts/decode.py`; `transcription/r4/tx_*.txt`; `judge/r4/in/page_*.txt`; `decode/r4/PACKET_MAP_PRIVATE.tsv` |

Checked on 4 Dec 2026 by md5 against the working folder: `key/key_spa_v4.tsv` (bb259bf96f98c1f46e87e61c04550999),
`scripts/decode.py` (300f519e9107d6e007aa0b746b58023b), `decode/r4/PACKET_MAP_PRIVATE.tsv` and the four
`judge/r4/in/page_*.txt` are the files those paths name. The corpus: the 12 files of `targets/deboli1789/clear/` on
upstream main of 3 Dec 2026 give the asserted md5-of-md5s 9c41576acdf36f4ca8267b6222b4f8c2; the two lexicons match
`lang/lexicons/` there by md5 (pl f74910e1a7b57a3278cbcf141270d8a4, fr f1e90185a34e44b7a507f748720fbbfb). To rerun a
frozen script, copy it and change the path at the line named.

## Follow-up after PR #1227: Brice Dudout's cross-check (4 Dec 2026 Brisbane, 3 Dec UTC; after the judge and the PR)
Checked each of his 14 differing key readings on the original (454:23) and the copy (454:24-26): key/KEY_V5_DUDOUT_CHECK.md, crops listed
by SHA-256 in transcription/r5/crops.sha256 (the files were removed from the repository, see transcription/crops_v2/CROPS_REFERENCES.md). Changed 3 (436 bezpieczno, 455 chęć, 660 posłać); kept ours on the evidence 10 (16, 193, 418, 440, 457, 469,
498, 504, 581, 646); not settled 1 (190: original og/oz, copy oi). 3 + 10 + 1 = 14. Found during the check: 17 al -> ał, 474 czynem ->
czytam, 475 dać -> daie. Key v5 (md5 2d3489944916dc5884c7e0ac094338ca) and s584 transcription v2 (L06, L10: 580? -> 500, as he read)
frozen 22:32:27Z (3 Dec UTC clock), stamped before decoding.
s584 L13: 1019 is clearly written 1019 (Moskwa as written); his "francuskiego" would need 1009. Not changed.
SECONDARY decode only (post-judge, post-PR, exposed to his reading; not re-judged): decode/r5/. Of the v5 changes only 660 occurs on the
R4 pages; with tx v2 three s584 lines change: L06 "wie dzie c" (wiedzieć), L10 "Praw dzi wy m" (prawdziwym), L13 "do posła". s587R,
s582L and s582R decode identically. The R4 figures of record above are unchanged.
Date: this follow-up was first dated 5 Dec 2026 here and in the profile. Its freeze (key/FREEZE_R5.txt) reads Thu Dec 3 22:32:27
UTC 2026 = 4 Dec 2026 08:32 Brisbane, so the dates are corrected to 4 Dec 2026. key/KEY_V5_DUDOUT_CHECK.md still says "5 Dec
2026" in its first line: it is under the R5 freeze (md5 850f6e91071a6d760a562f2a60ec46c9) and is left as frozen. So does
`transcription/r5/tx_s584_v2.txt` line 1 ("v2 (5 Dec 2026, ..."), also under the R5 freeze and left as frozen (added
4 Dec 2026, second audit of PR #1227, M1).

## Independent audit of PR #1227 (4 Dec 2026): read share and class

A separate, read-only audit session (Claude Opus 5.5, for Malcolm McBratney; AI work, not checked by a person) reran the
four R4 decodes, the blind judge's counts and the pooled R4 control from the branch at daa17d3d: all identical to the files
here. Its blocking finding, accepted for fraction_read; the class change it asks for is put to the maintainers:

- `fraction_read` 1.0 was key coverage: 1,595 of 1,595 non-null groups of `decode/r4/dec_*.txt` carry a key value. It is
  not a read share. The README read bar counts words read as sense in a reading file, and there is no reading here that
  builds sentences: `READING_R4_PL.md` is the decode with each run of the judge's NOT groups as one hole and no word
  division restored. So `fraction_read` is now "unknown" (no read share measured), `fraction_read_unit` "words", and the
  audit proposes that the class and every document go from "read in part" to "not read" (key: partial; method unchanged,
  as profile.schema.json asks for a key obtained over a text that does not read). Not applied: the round-6 ruling in
  #1239 keeps "read in part" until the maintainers rule on the proposal. The judge's pooled R4 share stays as `fraction_coherent`
  0.6533 = 1042/1595, a share of groups.
- Per page (blind strict judges; a group counts when marked SENSE):

| page | role | sense / judged | share | 65 % line |
|---|---|---|---|---|
| s589L | held-out (R2) | 367/495 | 74.1 % | at or above |
| s587L | held-out (R2) | 90/141 | 63.8 % | **under** |
| s587R | R4 page A | 240/349 | 68.8 % | at or above |
| s584 L2-17 | R4 page B | 218/352 | 61.9 % | **under** |
| s582L | R4 page C | 389/605 | 64.3 % | **under** |
| s582R | R4 page D | 195/289 | 67.5 % | at or above |

  Arithmetic: 367/495 = 0.7414; 90/141 = 0.6383; 240/349 = 0.6877; 218/352 = 0.6193; 389/605 = 0.6430; 195/289 = 0.6747.
  Three of six under 65 %. s587L had no pre-set line in R2, but it is under the same 65 % line as the R4 pages. With the
  judge's 42 flagged lenient groups marked NOT, s587R (240 - 8)/349 = 66.5 % and s582R (195 - 6)/289 = 65.4 % still pass;
  pooled R4 (1042 - 42)/1595 = 1000/1595 = 62.7 %.
- The audit's other points were answered on 4 Dec 2026 in a second commit: the control chosen after three failed
  (Forking paths 9 and the profile notes), the `tools/holdout` format (Forking paths 8), the Transcription doubts section,
  and the machine paths (Files, "Machine paths").

## Maintainer review (round 7, 4 Dec 2026)
Claude (AI agent) for Daniel Bourdeau, maintainer review (round 7), PR #1244. Checked: the round-6 ruling (class and documents
"read in part", two of four pre-registered pages miss) is kept; `fraction_read` is "unknown" and is not key coverage;
the per-page shares above recompute (367/495, 90/141, 240/349, 218/352, 389/605, 195/289). Open for the maintainers: whether
"read in part" should stand while no reading builds sentences (the audit proposes "not read"). Not applied here.

## Near-miss pass (5 Dec 2026)
A further pass after R4 with only the transcription step changed: three blind readers (Fable; Gemini and GPT-6 Astra via
Perplexity, web search off), combined 2-of-3 on group and mark, then the frozen R4 key v4, decode.py, judge brief and
score.py (base path only changed), with a fresh blind strict judge and every ∅ judged NOT (#1023 ruling 1). Group shares:
s587R 308/355 = 86.76 %, s584 L02-17 334/352 = 94.89 %, s582L 556/607 = 91.60 %, s582R 256/289 = 88.58 %. All four clear
the 65 % line. None reaches 95 % (s584 is 0.11 points short). These are group shares, not a word read share:
`fraction_read` stays "unknown", `profile.json` is unchanged, and the R4 figures above stay on record. Full record,
freezes and stamps: `nearmiss_5Dec2026/` (start at `RESULT_NEARMISS.md`). #1023 plan issuecomment-7438554683,
declaration 7439124562, result 7439258854. AI work, not checked by a person.

## Fresh full pass of page B (6 Dec 2026)
PR #1325, `freshB_6Dec2026/` (start at its `NOTES.md`). A declared fresh pass of page B alone (s584 L02-L17), the page that missed the
95 % figure by 0.11 points in the near-miss pass: four label-blind readers, 2-of-4 combination, the frozen key v4 and decode.py, one fresh
blind strict judge, one score. Judge verdicts: 337 SENSE, 15 NOT of 352 groups (5 of the 15 are the ∅ groups, judged NOT); 337/352 = 95.74 %
against ceil(0.95 x 352) = 335. #1023 declaration 7446928553, result 7449185978. Both stamp manifests (freeze and result) and the 65 manifest
entries under `stamps/` were re-hashed on 6 Dec 2026 against the committed files: 0 mismatches. The count was re-added from
`score/s4_score/out/JUDGE_page_B.tsv` (337 SENSE, 15 NOT) and agrees.

What this is and is not (maintainer review, round 17):
- It is a **group share of the blind judge**, as for every figure above. No reading builds sentences and no word count was made, so
  `fraction_read` stays "unknown" and the class of the target stays "read in part" (as ruled in #1239). The contributor's label "READ" for
  page B is the group-share figure meeting the numeric bar; it is not the README read bar (sense in words, every letter read, translation),
  and the reading-check does not apply because no document is newly counted as read.
- The judge flagged 11 of its own SENSE groups as borderline (letters that no shown group supplies); without them the page is 326/352 = 92.6 %,
  below the bar. The contributor reports both figures; so does this note.
- It is the third measurement of the same page after R4 (61.9 %) and the near-miss pass (94.89 %), each with a changed transcription step and
  all with the transcriber's key known; the contributor declared this pass in advance as the figure of record. The reader packs and
  readers did not see the earlier judgments, but the page and its decode are not new to the project.
- The transcription is still not settled on the image by a person (Remaining gaps above).

## Page B recorded as read (6 Dec 2026, owner's ruling; round 17, Claude (AI agent) for Daniel Bourdeau, maintainer review)
The owner ruled on 6 Dec 2026 that a result above 95 % is read. Page B (s584 L02-L17) reached **337/352 = 95.74 % in the fresh full pass of PR #1325**
(blind strict judge, every no-value group judged NOT; need ceil(0.95 x 352) = 335), so the document `s584` is recorded **read** in `profile.json`.
- **This is a group share, not a word share.** It counts the groups the blind judge marked SENSE. No reading with word division and no translation
  of page B exists, so no word count was made; `fraction_read` stays "unknown" and no figure for page B may be quoted as "x % of the words".
  Wherever the 95.74 % appears it is the judge's group share.
- **Doubts that stay on the record**: the judge flagged 11 of its own SENSE groups as borderline, and without them the page is 326/352 = 92.6 %;
  this is the third measurement of the same page after R4 (61.9 %) and the near-miss pass (94.89 %), each with a changed transcription step and all
  with the key known; the transcription has not been checked on the image by a person (Remaining gaps).
- **Not moved**: the other seven documents (s587L, s587R, s589L, s589R, s582L, s582R, s586R) stay read in part, and the target stays read in part;
  the near-miss figures for s587R (86.76 %), s582L (91.60 %) and s582R (88.58 %) are group shares under 95 %. Status stays in progress, so no page
  or ledger record is owed; when the target is written up, page B's status is to be stated as a group share, with a reading file and translation
  made for it first (the writeup skill refuses a read document without them).

## Page B read as sentences, with a word count (Brice Dudout, 7 Dec 2026)
`dudout/READING_s584_dudout.md` gives what the section above says is owed for page B: a reading of s584 with word division
and an English translation, and a count by words. Built on Malcolm McBratney's key v5, decoder and transcription (tx_s584_v2),
with 11 groups re-checked on the image and listed in `dudout/tx_s584_dudout.txt` (10 of them agree with his freshB 2-of-4
consensus); line 1 added because the sentence starts there; no key value added. By words, page B (lines 2-17) has **131 of 143
sure (0.916)**, 137 with six probable words (each a likely one-group clerk slip, listed with its reason), and four holes
(1035; 620c 388; 684 1010; 1019 79 109). So by the README read bar page B is read in part; the judge's group share 337/352 is
a different measure and is left as recorded. Main new readings: "nie może" (80 e, not 88), "personne" (308), "jakiego" (108),
"szczere" (338), "Woiewody" (78), "przysłany" (184), "aby mu poka-" (401, 143), "kontynuuie" (543c for 583c koniec, a clerk
slip), "d'Aiguillon" (109 for 119), and "możesz nay lepiey" for the run 613 339 379 175 377. `docs/_check_reading.py` scores the
file 0.377: its Polish word list covers only 0.565 of the clean reading text (18th-century spellings such as iey, swoiey,
mięszkanie), so the check says little here. AI work; no person has checked the reading against the image.

Issue #2635 (Vincent Johansson, GitHub OrjanLax345, AI-assisted, 17 Dec 2026), checked at the round-14 review on the _max image of
scan 584: L04 group 8 is 1055 (Hrabia de Vergennes, a homophone of 1056 already in key v5), not 1035, so that hole closes as a sure word;
L10 last group is 180 nie (one two-humped 8, as in 684 just before), giving {stanie} with the cut of 684 left out; L09 620c is a
one-figure slip for 630c, {należy}. Page B now has **132 of 143 sure (0.923)**, 140 with eight probable words, and one hole
(1019 79 109). Still under 95 % sure, so read in part. The contributor counts 145 words by adding "Hrabia de Vergennes" after the
clear-coded "Hrabi de"; here the name is counted once. Key v5 unchanged.
Brice Dudout's READING_s584_dudout.md and his transcription tx_s584_dudout.txt (dudout/) were left for him to update with these three groups. Nothing in his dudout/ folder was changed; the 132 of 143 count above is the 18 Dec review's recount of his count text with the three groups applied (Hrabi de counted once), and his count files will match it once he updates them.

## The three letters read in sentences (31 Dec 2026, PR #5568, Krzysztof Atlasiewicz)
`lot1/` has new transcriptions of all cipher pages (3,050 groups), the unedited decryptions with key v5, a continuous Polish reading with the
clear text and an English translation. The undated page 585 (= 582) continues scan 584: the last cipher line of 584 ends "aby mu pokazał" and 585 begins
"drogę". So it belongs to letter No 1 of 8 October 1774.

| Letter | Cipher words | By the key alone | Holes | Share | State |
|---|---:|---:|---:|---:|---|
| No 1, 8 October 1774 | 457 | 416 | 41 | 91.0 % | read in part |
| No 2, 5 November 1774 | 414 | 377 | 37 | 91.1 % | read in part |
| No 3, 23 November 1774 | 268 | 229 | 39 | 85.4 % | read in part |
| **All** | **1,139** | **1,022** | **117** | **89.7 %** | |

Counted in the review: each cipher word of the reading against the unedited decryption, letter by letter; accents, y/i/j and u/v/w are not counted as
differences. The 28 groups read otherwise than written are holes. The review looked at 586R lines 8-9 and 585R lines 11-13 on the scan: all 106 groups
agree with the transcription, and 183 (for 153), 345 (for 341) and 451 (for 401) are written so. The other corrected groups were not looked at. The
letter of the King to Monet (Mottaz 1897) and the treaty texts were not checked in the review.
