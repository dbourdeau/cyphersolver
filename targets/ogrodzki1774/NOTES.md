# ogrodzki1774: Ogrodzki's cipher letters to Psarski at Spa, 1774 (AGAD Zbiór Popielów 84), with the Spa key of 12 Aug 1774

Status: in progress

Catalogue 434 ("St Petersburg to Ogrodzki, ciphered leaves of 1769-70") needs a correction. ZbPop 84 holds the 1765-72
Petersburg letters to Ogrodzki only as French clear copies (scans 2-581). The cipher in the unit is a run of letters from
Jacek Ogrodzki in Warsaw to Psarski at Spa in 1774 (scans 582 = 585, 584 + 590, 586, 587, 589), in Polish with French
passages. Their key is the cabinet key "Cyfra dana JWPanu Psarskiemu odjeżdżającemu do Spa dnia 12 Aug. 1774", AGAD
Zbiór Popielów 454, scans 22 (cover and rules), 23 (table), 24-26 (copy). The key on ZbPop 84 scans 591-593 is the 1765
Petersburg nomenclator; it does not fit these letters.

Result plainly: two of the four pre-registered pages miss the 65 % line (s584, s582L) and two pass; no page is read to the project's read bar.
Outcome method: read after matching with key from external sources. Extent: partial. Blind strict judges found
1042/1595 = 65.3 % of groups in sense on four pre-registered pages and 457/636 = 71.9 % on two held-out pages.
Two of the four pre-registered pages are below the pre-registered 65 % line.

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

## Caveats
- σ: in the hand of the key and of most letters, 8 is a looped σ, easily read as 0; s589 has a plain 8.
- Dash rule: as frozen, a dash under a group cuts its first letter; many line-initial dashes may be line marks. Kept as frozen.
- 688: has no value in v4 (the table's 687 was misread as 688 in v1-v3); s589 uses 688.
- 314 decodes "py" where "ra" or "po" fit (s589L L04, L15, L18); the original and the copy agree on 314 py.
- Sense was judged by model agents. No person has checked a passage against the images.

## Remaining gaps
- No person has checked a passage against the images. Blocker: needs a person.
- s584 and s582L below the 65 % line; the judge's NOT lists point to transcription and dash-rule questions. Blocker: none
  (re-look the images; any change is post-judge and must be labelled so).
- 688 and the 18 key rows still doubtful after comparison with the copy. Blocker: image quality; no second copy found.
- No contemporary decipherment or clear copy found (ADJACENT_SEARCH.md). Blocker: none in AGAD inventory; Psarski family
  papers outside AGAD not searched.
- s582 date. Blocker: none (clear passages).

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

## Follow-up after PR #1227: Brice Dudout's cross-check (4 Dec 2026; after the judge and the PR)
Checked each of his 14 differing key readings on the original (454:23) and the copy (454:24-26): key/KEY_V5_DUDOUT_CHECK.md, crop hashes in
transcription/r5/crops.sha256 (the crop images are not committed: AGAD reuse terms are not stated). Changed 3 (436 bezpieczno, 455 chęć, 660 posłać); kept ours on the evidence 10 (16, 193, 418, 440, 457, 469,
498, 504, 581, 646); not settled 1 (190: original og/oz, copy oi). 3 + 10 + 1 = 14. Found during the check: 17 al -> ał, 474 czynem ->
czytam, 475 dać -> daie. Key v5 (md5 2d3489944916dc5884c7e0ac094338ca) and s584 transcription v2 (L06, L10: 580? -> 500, as he read)
frozen 22:32:27Z (3 Dec UTC clock), stamped before decoding.
s584 L13: 1019 is clearly written 1019 (Moskwa as written); his "francuskiego" would need 1009. Not changed.
SECONDARY decode only (post-judge, post-PR, exposed to his reading; not re-judged): decode/r5/. Of the v5 changes only 660 occurs on the
R4 pages; with tx v2 three s584 lines change: L06 "wie dzie c" (wiedzieć), L10 "Praw dzi wy m" (prawdziwym), L13 "do posła". s587R,
s582L and s582R decode identically. The R4 figures of record above are unchanged.
