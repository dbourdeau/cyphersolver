# H3 header check notes (key v8, ZbPop 21 1793 overlay pairs), v1.0 4Dec2026

Made by a key-naive packing agent (Claude Opus 5.5) on 4 Dec 2026 (Brisbane, about 14:20-15:00 AEST; fetches
2026-12-04T04:27:36Z to 04:37:47Z). No person has checked it. Nothing sent, posted or filed. No key file was opened
(key_v8.tsv was hashed only: sha256 f90fb1b2c1577a71cc610aa2164e5175afbe45acda89417d21a38df68f57cf82, same in
freeze_v8 and h2/measure). No page was transcribed or decoded. No pack built. No cipher copied.

## Method (as H1/H2)
- Fetch: scripts/fetch_h3.py = h2/scripts/fetch_h2.py with three changes (diff in the file head): unit 21 only; pause when
  this folder passes 110 MB; docstring. Plain GET, one at a time, 1 s apart, no retries, no other route. 78 full-size
  ("_max") scans of ZbPop 21: s26-38, s60-83, s96-105, s113-117, s131-135, s147-162, s173-177. None failed.
- Scan ids: every URL id was taken from the record scan list
  zab_pr2/targets/zablocki1780/record/scan_lists/list_21.txt (identical to zablocki1780/raw/list_21.txt) and re-checked
  after the run: 0 mismatches. Byte sha256 of every scan: dl/SHA256_ALL_H3.tsv (78 rows).
- Raw scans deleted after each batch's strips (five batches; folder peak 49 MB, now about 5 MB).
- Header strips: scripts/strips.py, unchanged copy (md5 bbf702763ff1bd9d7c3613c4c55380e7, same as H1/H2). Strips in
  work/hs_*.jpg. Layouts: scripts/layout.py (whole scan, 300 px) and scripts/halves.py (half page, 180 px), new, not
  readable at that size; images work/layout_*.jpg, work/halves_*.jpg.
- Result table: HEADER_CHECK_H3.tsv.

## Result
- PASS, in H3 (12 of the 15 grade A): 311, 316, 317, 318, 324, 328, 334, 337, 338, 339, 340, 344.
- PASS, added: 325 (23 Apr 1793). The survey's "No 324" row joined two despatches: No 324 (20 Apr, cipher s97-99) and
  No 325 (23 Apr, original s100R/s104R, clear sheet folio 88). The survey's "No 325, 20 Avril" was a misreading of the
  two stacked headings. See PREREG section 2 for why 325 is in.
- FAIL: 310 (the clear sheet laid over it has no heading: it starts mid-sentence), 319 (no clear sheet: the sheet on its
  page is folio 62, a headless continuation of No 318's clear copy; folios 64-67 are German news enclosures).
- PASS but ineligible: 308 (number-neighbour of No 309, whose text is in key v8; HELDOUT_H1_H2 candidate rule (3) names
  308 and rule (5) excludes it).
- Corrections to the survey: No 316 is dated 23 Mar (not 22); No 310 is dated 26 Feb; No 339 carries no number on
  either side (identified by order and folio); No 340 has the day blank on both sides.

## How the overlay scans are laid out (bears on packs)
- Each despatch: (1) the cipher original's first page with the Warsaw clear sheet lying on its lower part (overlay
  scan); (2) the next scan shows the sheet's back on the left page and the original page uncovered on the right;
  (3) the original's further pages. The clear sheet and the cipher page are on the SAME scan in (1).
- Longer clear copies have a continuation sheet with no heading, photographed lying on the NEXT despatch's first page
  (No 316: folio 52 on s65R; No 317: folio 56 on s69R; No 318: folio 62 on s75R). The folio sequence ties each to the
  earlier despatch.
- No 324/325: two clear sheets (folios 85 and 88) stacked on the No 325 original (s100R-s103R).
- So a copyist must get crops: clear pack = the sheet cut inside its own edges; cipher pack = only the uncovered
  views of the original. PREREG rules P1-P4.

## Exposure (anything seen beyond a bare header strip). Nothing read was written down.
Cipher side:
1. s36R (No 311) overlay heading strip: one full cipher line of No 311's first page, above the sheet, at readable size.
2. s27R (No 308, excluded): part of one cipher line above the sheet, partly legible.
3. Cipher group ends at sheet edges, a few groups each: s33R (310), s148R (337), s155R (339), s159R (340), s75R/s100R
   right margins.
Clear side:
4. s33R (No 310, excluded): first line of the headless clear sheet (about 8 words).
5. s65R (folio 52, No 316 continuation): one line (about 8 words).
6. s69R (folio 56, No 317 continuation): first two lines.
7. s75R (folio 62, No 318 continuation): fragment of one line.
8. s100R strip 35-42%: about three lines of the folio 85 sheet (No 324 clear copy), lines 2-4 after its heading.
9. s101R strip 29-35%: two lines of the folio 88 sheet (No 325 clear copy).
10. s159R (No 340): first text line after the heading.
11. s71R, s72R, s77R-s80R: German enclosure headings and one line each (not clear copies of any H3 despatch).
12. Layout images (300 px whole scans, 180 px half pages) of all 78 scans and the 3 Dec survey contact sheets
    (zab_more/view/z21_*.jpg, 400 px tiles): text not readable at those sizes.
Prior exposure by others (not by this agent): the 3 Dec clear-search header strips of ZbPop 21
(zab_clear_search/view/h21_*.jpg) and the survey's thumbnail reading; H1 fetched z21 s33-38 and made 300 px layouts of
s33-45 (H1_PACK_NOTES items 8-9). Whether any reading agent of the 37 targets saw ZbPop 21 1793 pages at readable size
was not checked: report as unknown.
A12 (first two written lines of each clear continuation page) covers items 5-7 and the continuation page of item 9 if
P3 makes s101R a continuation page; items 8 and 10 lie on heading pages, which A12 as written does not cover: reported,
not compensated (as H2-3 item 6).
