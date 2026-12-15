# H2 pack notes (key v8 held-out test), v1.0 4Dec2026

Made by a key-naive packing agent on 4 Dec 2026 (Brisbane). No person has checked it. Nothing sent, posted or filed.
Role: packer only. No H2 page was transcribed or decoded. No key file was opened. ZAB_1023_V8_FREEZE_COMMENT.md was grepped for its posting-status and timestamp lines only (hashes, no key values).

## Authority to open H2: ORDER NOT CONFIRMED
- The caller stated that key v8 is frozen and its hash was posted on #1023 "at about 2026-12-04T01:05Z".
- H2 fetches ran 2026-12-04T01:00:35Z to 01:02:23Z (dl/SHA256_ALL_H2.tsv). That is 3 to 5 minutes BEFORE the stated posting time. The posting could not be checked: GitHub access to dbourdeau/cyphersolver is not enabled in this session (gh api and unauthenticated REST both refused).
- Local evidence: ZAB_1023_V8_FREEZE_COMMENT.md (last modified 2026-12-04T00:58:13Z) still reads "Draft only: NOT posted ... before any H2 page is opened". FREEZE_KEY_v8.txt is dated Fri Dec 4 00:57:41 UTC 2026 with RFC 3161 stamps at 00:57:42Z, i.e. the key was frozen and stamped before the first H2 fetch.
- PROTOCOL / HELDOUT require frozen + stamped + hash posted before H2 pages are opened. Check the #1023 comment time against 01:00:35Z before relying on this pack set. If the post is later, record it as a protocol deviation (freeze and stamps predate the fetch; the post does not).

## Method (same as H1)
- Fetch: scripts/fetch_h2.py = h1/scripts/fetch_h1.py with two changes: H2 scans removed from the closed set; disk pause lowered from 2 GB to 0.3 GB (disk had about 1.2 GB free, so the 2 GB guard would have stopped every fetch). Plain GET, one at a time, 1 s apart, no other route, no retries. No fetch failed; nothing refused.
- Hashes: dl/SHA256_ALL_H2.tsv (47 scans: 41 full size, 6 mid size for next-heading checks only). Raw scans deleted after the packs were built and verified; hash lists kept.
- Header strips: scripts/strips.py (unchanged copy). Strip images in work/hs_*.jpg. Layout thumbnails in work/layout_*.jpg.
- Packs: scripts/make_packs_h2.py (same gutter cut, templates, zips and index as make_packs_h1.py). Index packs/PACKS_H2.tsv (source and file sha256; all 41 rows re-verified, zips tested and byte-compared). Copies in /home/claude/zab_copy_h2/<No>_<side>/ (diff -r identical, 12 folders).
- Briefs: Phase 1 templates verbatim plus one added Rules bullet in both: "Scratch files: name every crop or zoom you make crop_*.png, and delete only those. Never delete a file whose name starts with z (the given images)." The template phrase "dated (by an index made from thumbnails, not checked)" was left as in Phase 1/H1, though the dates given are now the full-size header readings (239: 31 Dec 1791; 196: 12 May 1791).
- Every next-scan left page after a despatch (s108L, s126L, s234L, s300L, s306L, s313L) is given in the cipher pack, as H1 did with s211L/s219L/s302L. All six look blank at 300 px layout scale; the transcriber will say. No NEXT14 run-on note was needed.

## Header check: HEADER_CHECK_H2.tsv. All six PASS. No replacement.
| No | cipher header (z14) | clear heading | cipher pages | clear pages |
|---|---|---|---|---|
| 239 | N° 239, 31 Decembre 1791 (s299R) | N° 239, 31 Decembre 1791, reçue 6 Janvier 1792 (z373 s521) | s299R s300L | z373 s521-522 |
| 243 | N° 243, 14 Janvier 1792 (s304R) | N° 243, 14 Janvier 1792, reçue 20 (z373 s531) | s304R s305 s306L | z373 s531-534 |
| 246 | N° 246, 25 Janvier 1792 (s309R) | N° 246, 25 Janvier 1792, reçue 29 par Estaffete (z373 s541) | s309R s310-312 s313L | z373 s541-545 |
| 113 | N° 113, 15 Juin 1790 (s107R) | N° 113, 15 Juin 1790, reçue 25 (z372 s619) | s107R s108L | z372 s619-620 |
| 125 | N° 125, 3 Aout 1790 (s124R) | N° 125, 3 Aout 1790, reçue 9 (z372 s734) | s124R s125 s126L | z372 s734-735 |
| 196 | N° 196, 12 Mai 1791 (s232R) | N° 196, 12 mai 1791, reçu le 16 (z373 s302) | s232R s233 s234L | z373 s302-309 |

## Corrections to the draw record
- No 239: date is 31 Dec 1791 on both sides (draw: "27?").
- No 196: date is 12 May 1791 on both sides (draw: "1?"); cipher number confirmed 196.
- No 125: cipher number confirmed 125 (thumbnail "123?"). s126R belongs to No 129 (24 Aout 1790); s126L given.
- No 246: date confirmed 25 Jan 1792.
- No 243 clear: z373 s534 starts a second item headed "Berlin ce 14. Janvier 1792." (same date). No 246 clear: a large-script line near the top of s545 (possibly another part; not read). The clear brief tells the transcriber how to handle same-date parts and other items.

## Exposure (anything seen beyond a bare header strip)
1. First strip band (2-10% of height) on z14 showed only book edges; second band (11-21%) used.
2. z14 s124L strip: the top cipher line of that page (end of No 123, H1, spent) at readable size. s124L is cut out of the H2 pack.
3. z14 s125R, s305L, s310L strips: the top cipher line of each (Nos 125, 243, 246) at readable size; s311L and s312L partly.
4. z14 s305R and s234R strips: part of one clear line (salutation-like) at the top of the page; s234R belongs to No 197 (not H2).
5. z373 s735 strip: the first text line of the page (No 125 clear copy, about 8 French words) at readable size. s303, s542-s544 strips: fragments of one clear line, partly legible. s545: one large-script line, partly legible.
6. work/layout_clear_250px.jpg: first pages of the six clear copies at 250 px wide. Some words are legible at that size (an error of method: H1 used 300 px only for cipher volumes). Not read for content, not recorded.
7. Layout thumbnails of cipher scans at 300 px (s107, s108, s126, s232, s234, s299, s300, s306, s313) and the crop check at 150 px: groups not readable.
8. Fetched, not viewed beyond strips/layout: z14 s108R (No 114), s126R (No 129), s234R (No 197), s300R (No 240, H1, spent), s306R (No 244), s313R (No 247); mid-size next headings z372 s621, s736, z373 s310, s523, s535, s546.
Nothing read was written down. A12 may need to cover items 3 and 5-6.
