# Catalogue 1771: Höpken and Carlson, Constantinople, to the King of Sweden, 1739-41

Status: in progress. Not yet written up: no site page or README row. Read in part, with escalation steps still open (see Remaining gaps and Escalation). The status below is the contributor's.

Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/21 (R0003582, 568 images). Work of 3 Nov 2026, contributed by
WAINUT. Scope was deliberately narrow: four images with interlinear French (255, 256, 257, 260) and one bare cipher
postscript (263), out of a volume with well over a hundred pages of numbers.

Two later additions (Prabal Gupta, issue #924 and PR #1142; see the addenda at the end): the 11 unglossed Swedish pages
114R-120R (Relation No. 5) duplicate the glossed "Douppelt" Relation No. 6 on images 029R-035R of the same volume; and
six of the values below are corrected from the Swedish glosses, applied to the 255-260 reading as a dated addendum of
2 Dec 2026 (`addendum_2026-12-02/`), WAINUT's files unchanged.

## Outcome

| Document | Images | Cipher words | Status |
|---|---|---|---|
| Enclosure to the despatch of 2/13 Dec. 1739: a conversation, speakers A [1440] and B [1529] | 255-257 (left) | 234 | **Read in part**, through the contemporary gloss. Confirmed key values give 143 words (61%), single/mixed values 41 (18%); 50 (21%) rest on the gloss alone |
| Second enclosure, same date ("N 2") | 257 (right, top) | 14 | Read in part; 4 runs only. Confirmed 5 (36%), single/mixed 2 (14%), gloss alone 7 (50%) |
| Conversation report, 1740 (the **held-out** passage) | 260 (left) | 68 | Read in part. Held-out result (frozen key): 111 of 164 groups match the gloss; shuffled maximum 36. Word counts with the final key, which was trained on this page too (so NOT held-out): confirmed 38 (56%), single/mixed 6 (9%), gloss alone 24 (35%) |
| Cipher postscript "P.S. 4 Dec." to a Swedish despatch received 20 Feb. 1740 | 263 | 55 groups | **Decoded, not read** (15 groups not in the key). Not a postscript: see the addendum of 21 Dec 2026 at the end |

All glossed runs together: 316 words; 186 (58.9%) from confirmed key values, 49 (15.5%) on single or mixed values, 81
(25.6%) on the gloss alone (counts after the clean-up of 3 Nov, see the last section). Volume status: **read in part**. Nothing here is a break of a bare despatch: the readable text is what the chancery
decipherer wrote over the numbers. The value of this work is the rebuilt code list (184 groups), the held-out test that shows
it is real, and the transcriptions. The 95% bar is met for the glossed runs only because the gloss covers them; it is not met
from the key alone.

## The system

A two-part numerical code of four-digit groups, all seen between 1000 and 1749. It is mainly a syllabary (letters and
syllables: 1020 de, 1267 la, 1501 s, 1062 r, 1152 ne, 1232 tion, 1512 go, 1368 ti, 1673 et, 1652 en, 1712 re, ...) with code
words for names (1217 Russie, 1532 Suède, 1104 Grand Vizir, 1280 l'Empereur, 1584 traité, 1684 alliance). u and v are one
element (1618 = av / au). The code is written with commas between groups, and in the glossed copies the decipherer struck the
groups through and wrote the French above. The margin tags "A 1440" and "B 1529" mark the speakers of a written-out
dialogue; they are code groups that were never glossed. From what B says on 257 ("Vous avez tort d'appeller la paix avec la
Russie mon ouvrage ... La paix avec l'Empereur étoit déjà conclue sans qu'il fût stipulé de la Russie"), B is very probably
the French ambassador Villeneuve, mediator of the Belgrade peace of 1739; A is the Swedish side. That identification is ours,
from content only.

## Transcription

Sign first, two passes: pass 1 by the solver from crops of the full-size images (pairs_pass1.tsv); pass 2 by a second AI
language-model agent instructed to read only the digits and ignore the French (pass2_digits.txt, pass2_heldout.txt).
Honest caveat: in pass 1 the French was in view, because it is written directly over the numbers. That is why pass 2 was
kept blind. Disagreements were settled on full-size crops (scripts/montage.py): 9 in the key pages; on image 260, 4 digit disagreements
(pass 2 also left out 4 groups it judged unstruck; they are kept), none on 263. One pass-1 reading on 260 was wrong in the direction of a value seen earlier (1504 for 1604); pass 2 was right. In
260 h11 pass 1 had 1501 and pass 2 had 1601; the independent verifier could not settle it on 4x crops, and neither could
we (the second digit has a bowl and a rising stem; the 5s of the next group, 1551, look much the same). It is kept as
"1601?"; both values = s, so the decryption does not change. Seven groups stay doubtful and carry "?" in the
transcriptions (1416?, 1725?, 1624? on 256; 1223? on 257; 1000?, 1222? and 1601? on 260). No digit was changed toward the gloss.

## Key: how it was obtained, and the held-out test

1. Pairs: each maximal run of groups between clear words, paired with the French over it (pairs.tsv; use K = key
   building, X = left out because the gloss was corrected, blotted or incomplete).
2. scripts/build_key.py: hard-EM segmentation. Each group must account for a contiguous piece of the French (accents and
   apostrophes dropped). It alternates best segmentation and recounting. A flat start collapses, so it starts from 74 seed
   values read by eye (seeds.tsv; 4 more, 1199 1551 1177 1601, were added after the held-out test for the final key). Seeds count as one pseudo-count and the pairs can overrule them.
3. The key from images 255-257 was **frozen** (key_frozen_heldout_test.tsv; sha256 in FROZEN.sha256) before image 260
   was transcribed.
4. Held-out test (scripts/heldout_test.py on heldout.tsv, image 260, 14 runs, 164 groups): 138 groups (84%) were in the
   frozen key, and **111 (68% of all, 80% of those known) decoded to exactly the letters of the gloss at their place**.
   With the same key's values shuffled among its groups, the score was a mean of 25.5 and a maximum of 36 over 500
   shuffles. The code list is real.
5. Final key.tsv: the EM run on all pairs (key building + held-out), plus 9 code words set by hand (key_overrides.tsv).
   Ten EM values that cross a word or syllable boundary were demoted on 3 Nov (key_demoted.tsv: 1481 suedeest, 1573
   itombra, 1474 damit, 1507 xpu, 1097 ppor, 1621 iho, 1106 epe, 1240 ommo, 1467 tba, 1415 eu/xmemes/entame). They stay
   in key.tsv as "unresolved" with value [?], and decode.py treats them as not in the key.
   Status now: 85 confirmed (two or more places, at least 2/3 agreeing), 18 mixed, 62 single, 9 code words, 10 unresolved. Only the
   "confirmed" values are firm. Single values are fixed by one gloss; mixed ones show real conflicts (e.g. 1474 is "mi" in
   "amitié" twice but cannot be in "fait" or "ombrage"). Either the decipherer's glosses are loose there, or the code has
   homophones we cannot yet separate.
6. The word counts for 260 come from the final key, which was trained on 260 as well; they are not held-out figures. Run
   against the final key, the held-out script scores 140/164 on 260, which is circular. The only held-out figure is the
   frozen-key one in point 4. (The frozen key also had 1199 = "rain", an EM artefact; the seed 1199 = "in" was added
   only after the test.)

## Reading and the mark check

reading_<doc>.md gives, per run, the contemporary French with every place where the key does not give that text marked in
place: `[1234 ?text]` (the text rests on the gloss) or `[1234 -]` (a key value with no counterpart in the gloss). Each reading
opens with the passage in context (clear text plus cipher) in French and English. scripts/check_marks.py rebuilds the
decryption from transcription and key, walks every reading letter by letter against the key values, and fails on any
unmarked departure. It passes ("OK: no unmarked departure") and prints the word counts above. The marks are placed by make_reading.py, not
by hand. Limitation: the text inside a mark is never checked against anything; a mark only moves its words to the
"gloss" count. Rebuild, from this folder:

    python scripts/make_key.py
    python scripts/decode.py
    python scripts/make_reading.py
    python scripts/check_marks.py
    python scripts/heldout_test.py key_frozen_heldout_test.tsv heldout.tsv

(heldout_test.py needs both arguments; with them it prints 138/164 in the frozen key, 111 matching the gloss, shuffled
mean 25.5, maximum 36.)


## Merge with hopken1735 considered (10 Dec 2026)

The maintainer asked whether `hopken1739` (R0003582) and `hopken1735` (R0003581) should be one target, on the rule
one key, one folder: merge only if they share a key. They do not, on present evidence: of the 122 groups valued in
both key tables, 58 agree (hopken1735 1000 = k, here c; 1021 = f, here fensive; `targets/hopken1735/NOTES.md`). Same code family, different key state, so the
two folders stay separate. Revisit if a revised key shows the disagreements are fitting errors.

**24 Dec 2026 (Brice Dudout, with Claude agents):** revisited with the values of PR #3553. A table made only from glosses of R0003582 reads
358 of 505 glossed words (70.9%) of the 1736 and 1738 letters of R0003581 exactly (best of 1,000 permutations: 16), and 178 of 218 common
codes agree. The evidence is now for one code; the folders are left as they are for the maintainer. See `../hopken1735/one_code_test_dudout/`.

## Remaining gaps

- The French-glossed leaves 258, 259 and 261 are now transcribed (10 Nov 2026, see Escalation) but the key built from them
  is a draft, not adopted; 259 has had one pass only - blocker: not-attempted
- The bare cipher pages in this code (264-266, about 115-196, 389-470; not sorted from those in the hopken1740 code) are untouched apart from a trial on 264 - blocker: not-attempted. With 85 confirmed values and a syllabary of
  probably about 750 elements, expect partial readings at best until more glossed pages are added.
- "Postscript" 263 (the opening of Relation No. 30, Swedish, with a glossed twin on 248R: addendum of 21 Dec 2026): decoded with this folder's
  final key.tsv, not read. 15 of 55 groups are unknown there; the language was unsettled at the time
  (the clear Swedish word "angående" stands in the postscript). A small superscript "o" over the second digit of 1363
  (p02) is recorded in bare_263.tsv; its meaning is unknown.
- 255 r05: the gloss leaves a blank after "une" ("une [ ] à la fois"). 256 r13 and r16: the gloss has blots. 256 r22,
  257 r37, r39, r41, r47, r49: the gloss was corrected or the article is implicit. These runs were kept out of the key
  building (X).
- The 257 left-page dialogue breaks off ("Celle-ci fait ..."); its continuation was not located.
- The speaker tags 1440 and 1529 are not decoded; B = Villeneuve is a proposal from the content.

- Image 139 (I/9/24): the digit pairs `1098/1998` and `1606/1608` remain disputed. The Swedish
  gloss for *bref* supports the preferred 1098.
- Image 139: the preferred tape leaves `1188`, `1385`, `1606` and `1628` without direct values.
  The two mixed values and all expansions remain marked. Maintainer reading review is pending.


## Escalation

- 10 Nov 2026 (key-rebuild, next step): Riksarkivet IIIF was blocked from the default cloud environment; a personal
  environment "cyphersolver" allowing lbiiif.riksarkivet.se and sok.riksarkivet.se now reaches it. Images 258, 259 and
  261 fetched to scans/ (git-ignored). 258 and 261 are more glossed pages (French over the numbers, several hundred
  groups). Not yet transcribed: the owner is choosing the scope. Next: two-pass transcription of 258, 259, 261 and
  322-327, rebuild the key, then retry 263 and the bare pages 264-266.
- [ ] key-rebuild (10 Nov 2026, in progress): 258 and 261 transcribed, pass 1 only (pairs_258_261.tsv, 63 runs, 10 kept
  out as X). EM on all pairs gives key_v2_draft.tsv: 104 confirmed / 26 mixed / 68 single, against 85 / 18 / 62. 1097 = or
  (4 of 5) and 1106 = pe (2 of 2) now look like real values, not fillers. The draft is not adopted: a blind digit-only
  pass 2 of 258 and 261 comes first, then 259 and 322-327, then retry 263 and 264-266.
- [x] control: blind digit-only pass 2 of 258/261 (pass2_258_261.txt); 21 single-group disagreements taken from pass 2.
- [x] siblings: leaves 258-261 (French gloss) and 322-327 (Swedish gloss) opened; 264-266 bare. **322-327 are a different
  code**: groups run to about 1915 (1774, 1800, 1825, 1868, 1869 clear on 326) and the values clash with this key (1532 =
  Suède here but falls inside Swedish words there). By "one key, one entry" they belong to a separate target; their raw
  transcriptions moved to `targets/hopken1740/` (opened 10 Nov 2026), a different cipher with its own folder.
- [x] known-keys: the only other Swedish chancery key in the repository (stade1710, 1710) is a one-part list below ~1100; no fit.
- [x] print: web searches (Swedish and English) found only the Carleson-Höpken travel account (Stockholm 1768) and Görür 2021
  (citation only); no edition or decipherment of the despatches.
- [ ] key-rebuild: French pairs only (pairs.tsv + 258/261 + 259) give 91 confirmed / 29 mixed / 84 single. On bare 264
  (first 4 lines, 55 groups, French code) 46 groups are in the key but the decode is fragments; no sentence holds.
- [ ] retry: 263 and 264-266 not yet regraded with the new key; most bare text needs many more code values first.

## Catalogue 1772/1773 (Dorffler, Poland)

Not worked. Their catalogue descriptions give 2-3 digit numbers up to about 320, which is not this 4-digit code. They do not
share this key.

## Collision check and prior art (3 Nov 2026)

- Dan's repo (origin/main, head d803a1d8d) has no target or notes claiming Höpken, Carlson or R0003582 beyond the
  catalogue entry and the Riksarkivet volume-sweep README. Open PRs #201, #216 and #227 are unrelated. Issue #208 (Brice
  Dudout) concerns Celsing keys and the Turcica volumes I/11/43-45 of 1763-66, not this volume.
- One web search (Höpken, Carlson, Villeneuve, Constantinople 1739, cipher) found background only: Höpken was envoy in
  Constantinople from 1738, where the Swedish-Ottoman defensive alliance was concluded, and Villeneuve was the mediator at
  Belgrade in 1739. It found no edition or decipherment of these despatches. A 2021 paper by C. Görür on the
  Ottoman-Swedish alliance (1718-1740) was seen only as a citation. The scout round's search ("Höpken-Carlson 1739
  cipher") also found nothing.

## Image sources

IIIF manifest https://lbiiif.riksarkivet.se/arkis!R0003582/manifest ; images via
https://lbiiif.riksarkivet.se/v3/arkis!R0003582_00NNN/full/max/0/default.jpg (NNN = 255-261, 263; thumbnails 255-266 and
320-328). Viewer: https://sok.riksarkivet.se/bildvisning/R0003582_00255 (and _00256, _00257, _00260, _00263). Fetched one at a
time, 1.2 s apart, User-Agent "WAINUT-research" (scripts/fetch.py); no 429 and no bot check. Scans are kept in scans/, which is
not for git.

## Files

transcription_*.txt, decryption_*.txt, reading_*.md (four documents); key.tsv (final), key_frozen_heldout_test.tsv (the
frozen key used for the test), key_em.tsv, key_overrides.tsv, key_demoted.tsv (EM fillers taken out of the key), seeds.tsv; pairs.tsv, heldout.tsv, bare_263.tsv (settled
digits), pairs_pass1.tsv, pass2_*.txt (the two passes); translations.tsv; contexts/; scripts/ (fetch, crop, sheet, montage,
compare_passes, build_key, make_key, heldout_test, decode, make_reading, check_marks). The key, decode, reading,
check and held-out scripts use the Python standard library only; crop, sheet and montage need Pillow and local scans,
which are not part of the folder. VERIFY.md is the independent verification; profile.json the fixed-field record.

## Changes after the independent verification (3 Nov 2026)

The verifier (VERIFY.md; the report is unchanged except that one phrase in its section 6, listing internal search
terms, was shortened before submission) returned "fix". All seven points were applied; we disagree with none.

1. The ten word-crossing EM values were demoted (key_demoted.tsv, make_key.py, decode.py). The readings were regenerated.
2. 260 h04: 1532 = Suède now aligns as `[1532 ?la Suede]` (the gloss adds the article; the code word itself matches),
   not `[1532 -]`. To get this, make_reading.py now breaks ties between equal-cost alignments in favour of a mark whose
   span still contains the group's own value. 1481 is marked `[1481 ?st]`.
3. The 260 word counts are stated as non-held-out (Key, point 6); the held-out result is the frozen-key one only.
4. 260 h11 group 13 is "1601?" (checked on a 3x crop: the image does not decide; both values = s). The old line that
   called 1501 a pass-1 error was corrected.
5. reading_ps_img263.md now says "final key.tsv"; the superscript "o" over 1363 was confirmed on a crop and recorded.
6. The rebuild instructions now include make_key.py and the held-out command with its two arguments.
7. The PR text describes the readings as transcriptions of the contemporary decipherment.

Word counting. check_marks.py used to count a mark that spans several gloss words (e.g. `[1415 ?eux mêmes]` in 256 r21) as one
word. It now counts each gloss word in a mark. With the old key and the new counter the totals are 316 words: 185 confirmed,
56 single/mixed, 75 gloss. With the cleaned key: 186 confirmed (58.9%), 49 single/mixed (15.5%), 81 gloss (25.6%). The
verifier's 305 words / 61% / 19% / 20% were measured with the old counter and the old key; the share from confirmed values
moved from 61% to 59% only because the word total is now counted correctly.

Candidate for later: on the 260 right page (not transcribed as runs) "entamé nos" stands over 1652 1115 1415 1121 1089,
which suggests 1415 = me. Not used.

## Addendum: 11 unglossed pages and Swedish gloss key extension (24 Nov 2026, Prabal Gupta, Issue #924)

All new files live under `prabal_addendum/`; WAINUT's `key.tsv`, transcriptions, readings, scripts, and credits above are unchanged. Full verification details, conflict witnesses, and the archival comparison appear in `prabal_addendum/check.md`.

1. **11 unglossed pages as filed and supralinear diacritics:** `prabal_addendum/transcription.txt` holds the 11 unglossed Swedish pages (`R0003582` images `114R` to `118R` and `120L` to `120R`, **1,610 four-digit groups**, 241 distinct) as filed on Issue #924 (no archive image included). Inspection of all 11 scans shows that the marks written above cipher groups (ring, two strokes, and cursive single stroke) are Swedish vowel diacritics applied directly to `a`- and `o`-bearing groups: a ring (`°`) modifies `a` to `å` (`1740°` = `så`, `1267°` = `lå`, `1363°` = `frå`), and two strokes (`¨`) or a fast cursive single stroke (`´`/`ˇ`) mark umlaut `ä`/`ö` (`1511¨` = `fö`, `1305¨` = `wä`, `1601¨` = `strä`, `1608¨` = `är`). This explains the superscript `o` over `1363` noted by WAINUT in `bare_263.tsv` (`p02`: `1363°` = `frå` in `at förfråga sig`). Marks are stripped from the 4-digit keys in `transcription.txt` and catalogued group-by-group in `prabal_addendum/diacritics.tsv` (**110 marked groups**, verified against `transcription.txt`).
2. **Swedish gloss rows of images 18, 34, and 50:** `prabal_addendum/gloss_18_34_50.tsv` records all 36 interlinear Swedish gloss runs (725 four-digit groups, 188 distinct) across `R0003582` images `018L`/`018R`, `034L`/`034R`, and `050L` (`050R`, folio 24, is clear Swedish prose with zero cipher runs). All three images belong to one single general relation: **Relation No. 6** (`Douppelt`, received in Stockholm 25 June 1739, `p005R` to `p056R`, dated **Pera i Constantinopel, 1/12 April 1739**, signed C. F. v. Höpken and E. Carlson).
3. **Separate Swedish key extension and six conflicts with WAINUT:** `prabal_addendum/key_swedish.tsv` sits beside WAINUT's untouched `key.tsv` and holds Prabal's 207 entries (`157` `swedish_gloss` + `50` `bare_inferred`, with source and grade; 4 of the 157 `swedish_gloss` entries (`1530`, `1563`, `1575`, `1616`) have 0 occurrences in `gloss_18_34_50.tsv` and are graded `carried_from_wainut`).
   - **Corrected Tier-1 count:** strict Tier-1 = **243 groups** (`157` `swedish_gloss` + `86` non-overridden WAINUT groups, strictly excluding `bare_inferred` `1462` and `1601`), decoding **1,509 of 1,610 groups (93.7%)** across the 11 pages (**1,431** from `swedish_gloss` + **78** from WAINUT `key.tsv`; or 1,416 from images 18/34/50 + 93 from WAINUT if the 4 `carried_from_wainut` entries are counted under WAINUT). Tier 1+2 (293 groups) decodes **1,604 of 1,610 groups (99.6%)**, leaving 6 single-occurrence tokens unvalued (`1113`, `1475`, `1195`, `1492`, `1186`, `1726`).
   - **Six conflicts against WAINUT's `confirmed` values** (full witnesses on both sides in `prabal_addendum/check.md`): WAINUT's values hold on **`1220` (`e`, not `a`)**, **`1352` (`se`, not `s`; `p018R` reads *senare*, not *snara*)**, and **`1742` (`des`, not `de`; `p018R` reads *giordes*)**; the Swedish/re-segmented values hold on **`1624` (`ku` vs WAINUT `ble`, where `1524 = ble` and `5`/`6` confused)**, **`1462` (`nce` with `1143 = pri`, confirmed by `261 r09` *surprise*)**, and **`1601` (`stra` with umlaut `1601¨` in *strängel:* vs `1501 = s`)**. Additionally, `1021` (WAINUT hand-set `fensive`) is `f` (`1020 1021` = `def:`), `1675 1457 1615:` is `Am-ba-ss:` (`1675 = am`, `1457 = ba`), and speaker tag `1529` is `b` (`Am-b:`, `B: Sinclair`).
4. **Unedited mechanical decodes, full 11-page Swedish reading, and automated word counts:** `prabal_addendum/scripts/decode.py` reproduces both `prabal_addendum/decryption_frozen.txt` (Tier-1 243 groups, 93.7%) and `prabal_addendum/decryption_expanded.txt` (Tier 1+2 293 groups, 99.6%) byte-identically. `prabal_addendum/reading_sv.md` and `prabal_addendum/reading_en.md` give the full Swedish reading and English translation of all 11 pages with every inferred, unvalued, or Tier-1-departing piece marked in `[brackets]`. `prabal_addendum/scripts/verify_reading.py` checks `decode.py --check`, `diacritics.tsv`, and walks all 1,610 groups in `prabal_addendum/reading_aligned.md` letter-by-letter against the strict 243-group Tier-1 key with zero unmarked departures: **478 of 643 cipher words (74.3%)** are sure from Tier-1 glossed groups alone (plus 84 Tier-2 words, 76 Tier-1 departure/normalization words, and 5 words with unvalued groups).
5. **No pre-bare-page freeze claimed:** In `prabal-rje/branicki-1757`, `hopken-1739/key.tsv` (`SHA-256 0ecff0eef88e9f0cd09dc57a7298f1f4d0a46c1844776434d18e29a8412e0395`) and `transcription.txt` were committed together in commit `b647718bcd3a8b373ccdddecad6a2e6afee02811` (`2026-11-23 22:19:06 -0500` / `2026-11-24 03:19:06 UTC`). No earlier timestamped Tier-1 freeze exists, so zero leakage is not claimed.
6. **Duplicate-despatch discovery, printed-edition search, and ledger status:** Checking the surrounding openings of `R0003582` established that **all 11 unglossed pages (`p114R` to `p118R`, `p120L` to `p120R`, plus `p119L` to `p119R`) duplicate the interlinearly glossed copy (`Douppelt`, Relation No. 6, received 25 June 1739) bound earlier in the same volume at `p029R` to `p035R`**. The unglossed copy (`p087R` to `p141R`, marked `N:o 5.`, received 28 Sept. 1739, stamped *Från Dublettsamlingen 1907*) is the later-arriving first fair copy (*Första utskriften*) of the same 1/12 April 1739 relation; its November-December dates belong to **1738**, not 1739. Because the 23 Nov decode had not opened `p029` to `p033` or `p035`, the glossed twin provides an independent chancery audit (summarized in `prabal_addendum/check.md`, resolving all 6 open tokens and correcting `1173` from `ra` to `ny` in *nyttan*). Five English and Swedish web searches on 24 Nov 2026 found no printed edition of Relation No. 5/6. The 11 pages are filed in `profile.json` as `decoded, not read` (`documents[].read = "not read"`) pending maintainer review, leaving `outcome.class` (`read in part`) and WAINUT's credits unchanged.

## Addendum: Prabal Gupta's value corrections applied to images 255-260 (2 Dec 2026)

Decision by Daniel Bourdeau, 2 Dec 2026 (review of PR #1142, merged 2 Dec 2026). The six corrections of
`prabal_addendum/check.md` are applied to WAINUT's reading in `addendum_2026-12-02/`, made by
`addendum_2026-12-02/rebuild.py`: it writes `key_corrected.tsv` (WAINUT's `key.tsv` with the corrections), then runs
WAINUT's own `decode.py`, `make_reading.py` and `check_marks.py`, unchanged, on a temporary copy of the inputs with that
key, and copies back the decryptions, the readings and `counts.txt`. WAINUT's `key.tsv`, decryptions, readings and the
frozen held-out key (`FROZEN.sha256`) are not changed; the held-out result (111 of 164 groups, frozen key) is unaffected.

| Group | WAINUT (3 Nov) | Corrected | Effect on 255-260 |
|---|---|---|---|
| 1462 | rince (confirmed 2/3) | nce, with 1143 = pri (which the 1462 correction implies; WAINUT's own 261 r09 *surprise*) | 256 r29 *Puissances* and 256 r15 *instances* now follow the key; 260 h08/h10 *Prince* unchanged (pri-nce) |
| 1021 | fensive (hand-set) | f | 260 h04 *def:* now follows the key; 257 r38 *defensive*: the gloss writes out the abbreviation, so "ensive" is now marked as resting on the gloss |
| 1601 | s (confirmed 2/2) | stra | both French places depart and are marked: 255 r06 *tems*, 260 h11 *pas* (already "1601?"); 256 r16 *Turcs* (X run) too. Prabal Gupta reads them as 1501 misread (5/6); not checked on the images here |
| 1624 | ble (confirmed 2/2) | ku | both places depart and are marked: 255 r07 *honorable*, 256 r32 *redoutable* ("1624?"). Read by Prabal Gupta as 1524 = ble misread; not checked on the images here |
| 1529 | [B] (speaker tag) | b | the margin tag "B 1529" is the code for the letter B; not in the runs, no count change |
| 1173 | (not in the key) | ny | does not occur in 255-260 |

Recount (check_marks.py, "OK: no unmarked departure"), 316 glossed words as before:

| | confirmed key values | single/mixed | gloss alone |
|---|---|---|---|
| WAINUT, 3 Nov 2026 | 186 (58.9%) | 49 (15.5%) | 81 (25.6%) |
| with the corrections, 2 Dec 2026 | 183 (57.9%) | 47 (14.9%) | 86 (27.2%) |

Per document: 255-257 dialogue 140 / 39 / 55 of 234 (was 143 / 41 / 50); 257 "N 2" 5 / 2 / 7 of 14 (unchanged); 260
38 / 6 / 24 of 68 (unchanged: *def:* gains, *pas* loses). The share from the key falls slightly because 1601 and 1624
lose their French places; if the four places are 1501 and 1524 misread, as Prabal Gupta proposes, the transcription
changes there, not the key, and those words return to the key count. That needs a look at the images (255 r06, 255 r07,
256 r32, 260 h11), not done here. Class unchanged (read in part, through the gloss); the 263 postscript decodes `1021=f`
in place of `fensive` and stays decoded, not read. Credit: Prabal Gupta, key corrected (issue #924, PR #1142).

## Addendum: bare Swedish passage, 1/12 July 1738 (Riksarkivet image 139)

The opening at National Archives of Sweden, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/24,
catalogue 2245, carries 119 cipher groups across eleven left-page lines. The right page adds the date, Pera in
Constantinople, and the Höpken and Carlson signatures. The published first-system key gives 113 direct groups
on the preferred tape, with 112 independent of the disputed digits. The envoys infer that the Emperor and
the Porte may make a separate peace. The 39 exact words of 53 come from the existing key and reviewed signs.
Marking the remaining 14 words keeps the proposed reading provisional pending maintainer review.
[Image](https://sok.riksarkivet.se/bildvisning/R0003590_00139) · [Evidence and replay](addendum_2026-12-12_image139/METHOD.md) · [Swedish](addendum_2026-12-12_image139/reading_sv.md) · [English](addendum_2026-12-12_image139/reading_en.md)

### Transcription doubts

- Line 5 group 5, `1098/1998`. The first interior figure is ambiguous. The independent Swedish gloss
  *bref* at 034R_r07 supports 1098 followed by 1021. Retain both digit readings and mark *br[e]f*.
- Line 6 group 2, `1606/1608`. The frozen digit readings diverge. The alternate 1608 would give the attested
  *armeen* sequence. Retain the disputed figure and mark *[ar]meen* in the reading.
- Line 9 group 10, `1437/1457`. The third glyph matches the 3 of 1632 on the same line. The coordinating
  crop check and the first blind pass favor 1437. Preserve the second reader’s original 1457.
- The two clear phrases and the supralinear marks are compared in the addendum. Both readers retain 1628,
  and the suggested repair *[em]elan* remains marked.

Credit for the existing key and prior survey remains with WAINUT, and the Swedish gloss values and corrections
with Prabal Gupta and Daniel Bourdeau. Andrew Beling directed the new work. GPT-6.2 Sol (high) transcribed and
prepared the new reading, and GPT-6.3 Astra (high) coordinated and checked the disputed digits. The earlier
holdings, readings and aggregate counts apply with their original scope.

## Addendum: a proposed key for the postscript of images 263 and 264L (issue #2534, 17 Dec 2026)

Vincent Johansson (OrjanLax345; an AI assistant, Antigravity / Gemini, as he states) sent, in issue #2534, a decode of the open postscript of 23 Nov / 4 Dec 1739 (images 263, 55 groups, and 264 left, 228 groups) in the code of this folder
("Code 1"), with a table of 225 values (`results_constantinople_1740.json` in his repository, `early_modern_wave2/data/`, fetched read-only on 17 Dec 2026). **Held as a proposal: `key.tsv`, the statuses, the counts and the 15 unresolved groups of 263 above are not changed.**
Files in `addendum_2026-12-17_johansson/`: `proposal_263_264L.tsv` (his value against ours for the 141 groups used, with the relation) and `tokens_263_264L.txt` (his token lists, not compared with the images).

- His reading is connected Swedish: the Porte's dragoman came to the envoys with a question from the Grand Vizier and the Reis Effendi about the number of troops each high contracting party would stipulate in the defensive alliance;
  "totis viribus terra marique" seemed to them far too general and could give rise to quibbles, and they thought it better to name a fixed number of ships and men; the envoys objected that the number must be proportioned to the enemy's force. It fits the treaty of the same month
  (see `../hopken1739_treaty2digit/`). It is a hypothesis built on a different key, not a check of ours.
- **Against our key** (the 141 distinct groups of 263 + 264L): 60 agree, 51 are not in our key, 21 differ where ours is `single`, `mixed` or a code word set by hand (often a difference of granularity: his `nu`/`nn`, our `s`, ...), 5 fill our unresolved EM fillers by sense (1621, 1106, 1507, 1415, 1481), and **4 contradict a value we hold as confirmed**:
  1084 (his `c`, ours `ci`, 2 of 2), 1220 (his `a`, ours `e`, 9 of 10; the six-conflict check of `prabal_addendum/check.md` had already upheld `e`), 1624 (his `ku`, ours `ble`, 2 of 2) and 1639 (his `dro`, ours `d`, 2 of 2).
- Nothing is adopted. To settle the four, he would say from which glossed page each of his values comes; the 263 passage stays "decoded, not read" and 264L "not attempted" (our status) until a pass of our own under the blind-pass rules of this folder reconciles them.
- "Code 2" of the issue is the code of `../hopken1740/` (50 of 55 shared groups agree, our key already reads 107 of the 109 groups of 470R-471L, which our notes list as duplicates of glossed dispatches); image 115R repeats issue #924. Nothing new there.
- Credit: Vincent Johansson for the proposal (not for a change of this folder's key).

### His answer of 17 Dec 2026 (issue #2534), checked 18 Dec 2026 (issue #2663)

- He accepts our values for three of the four: 1084 = ci, 1220 = e, 1624 = ble (264L pos. 10 he now takes as a
  probable clerk slip).
- On 1639 this folder's own files support him. In `pairs_258_261.tsv` (258 r08) the gloss "la guerre" stands over
  1020 1267 1209 1076 1220, de la gue rr e, so 1209 = gue, not `ro` (`key.tsv`, single). 255 r01 1655 1639 1209 1548
  "Le Drogueman" then reads le dro gue man: 1639 = dro, 1548 = man. `key.tsv` has `d`, `ro`, `gueman`, which spell the
  same word, so `pairs.tsv` alone could not decide. 260 h11 1242 1045 1639 1474 "prendroit" fits pr en dro it.
- 1474 = it fits the later glosses at fait (257 r47, 1169 1474), seroit (261 l13, 1352 1718 1474), auroit (261 l14),
  resulteroit (258 r18) and amitie (260 h09); `key.tsv`, built from `pairs.tsv`, leaves it unresolved. Line starts that
  are out of step with their gloss (258 r25, 261 l15) do not fit.
- So 1209 = gue, 1639 = dro, 1548 = man and 1474 = it rest on this folder's glossed pairs. `key.tsv` is not changed
  in this note: it is built from `pairs.tsv` only. The next pass should feed `pairs_258_261.tsv`, `pairs_259.tsv` and
  `heldout.tsv` (the last only after its held-out test is closed) to the key build and recount. His five fillers
  (1621 ho, 1106 pe, 1507 pu, 1415 me, 1481 st) agree with the guesses already noted in `key.tsv` but rest on his
  unglossed Swedish only; they stay open.

## Addendum: Relation No. 30 of 2/13 Dec 1739, images 263-269, and its glossed copy 248R-253R (21 Dec 2026)

William L. L. Williams V, worked with Claude (Anthropic). Files, method, limits and credit in
[addendum_2026-12-21_williams](addendum_2026-12-21_williams/README.md). `key.tsv`, its statuses and the counts above are not changed.

- Image 263 is not a postscript. It opens Relation No. 30 (images 263-269, bare), and images 248R-253R are the same
  relation with the decipherment of the time between the lines. All 55 groups of 263 stand on 248R in the same order.
- The published Swedish and French values (WAINUT, Prabal Gupta, Viktor Kvant) were pooled and frozen, 333 groups, before images
  264-269 were decoded: 589 of 814 cipher words exact against the gloss (72.4%). With values corrected from the gloss,
  so not held out: 729 of 814 (89.6%). A word is exact when its own groups spell it (corrected at integration from 607 and 743).
- The last paragraph (268R line 18 to 269 line 5, 48 groups) stands only in the bare copy. It reads from the frozen key's groups:
  the Turkish version of the defensive alliance was finished the evening before, the Grand Vizier is to go through it that day,
  and no answer has come from Russia.
- 133 of the 141 values in Johansson's proposal are the values this gloss gives; see the README there for the rest.
- [Swedish](addendum_2026-12-21_williams/reading_sv.md) · [English](addendum_2026-12-21_williams/translation_en.md) · [Key changes with places](addendum_2026-12-21_williams/key_changes.tsv)
