AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# Deviations from PREREG_1792_v8_v1.0_4Dec2026.md (PC run), v1.0 4Dec2026

Every departure from the frozen pre-registration (SHA-256 c323b5cff24309235fef01204c3d307a86b3d61c4aad84f10b9a4760f421f43f)
is listed here with its time (Brisbane, AEST, UTC+10) and reason, before the step it affects. No rule is changed.

## Path mappings (cloud path in the prereg -> PC path)

| prereg path | PC path | what |
|---|---|---|
| `/home/claude/zab_pr2/targets/zablocki1780` | `C:\cb\repo2\targets\zablocki1780` | target working copy (fork branch `zablocki1780-key-4dec2026`, read-only clone) |
| `/home/claude/zab_p1/freeze_v8/key_v8.tsv` | `C:\cb\repo2\targets\zablocki1780\key\v8\key_v8.tsv` | key v8 (sha256 checked against the prereg) |
| `/home/claude/zab_upstream` (commit 64a0ad9b) | `C:\cb\main` (upstream main, commit 64a0ad9f) | counter `research/reading_audit/v10_relabel.py`, `v2_score.py` (sha256 checked against the prereg) |
| `/home/claude/zab_copy_h2/*/BRIEF_CIPHER.md` | `C:\cb\h2\239_cipher\BRIEF_CIPHER.md` (from 239_cipher.zip, SHA-256 checked) | H2 brief used as the template |
| `/home/claude/zab_b2r_248/img/`, `/home/claude/zab_p1/dl/z14/`, `/home/claude/zab_b2r_258/img/`, `/home/claude/zab_b2r_289/img/` | not available on the PC | the 9 scans "already on disk" in the cloud: fetched afresh here (below) |
| working folders for packs, copies, decodes, readings | `C:\cb\r1792\` (`raw\`, `packs\`, ...) | work |
| `stamp.sh` | `C:\cb\tools\stamp.py` (same four parts: MANIFEST.sha256, FreeTSA, Sectigo, OpenTimestamps) | stamping |

## Departures

1. **13:10 All 81 scans fetched on the PC, including the 9 the prereg lists as already on disk.** Reason: those files
   are on the cloud machine. Same route (plain GET from `photos.szukajwarchiwach.gov.pl/<image_hash>_max`, one at a
   time, 1 s pause); sha256, bytes and UTC time logged in `raw\SHA256_FETCH.tsv`. The batch-1 hashes and
   `dl/SHA256_ALL.tsv` the prereg names for checking those 9 are not on the PC, so they are logged, not checked.
2. **13:12 One fetched scan differs from the cloud fetch: s348.** 13 of the 14 rows of `SHA256_FETCH_1792.tsv` match
   byte for byte; s348 (same URL) is 2,151,493 bytes, sha256 86004b2d... here against 2,151,475 bytes, 6d2ff346... in
   the cloud. Plan v1.1 says the fetches must match. Action: one more plain GET of s348 by the same route after the main
   fetch, and a pixel comparison; pack 262 (which uses s348) is held until then. Result recorded below.
3. **13:12 Packer.** The PC coordinator session acted as packer, mechanically (prereg allows "the coordinator acting
   mechanically"). This session has seen old readings in round 1 (the independent review); it does not read, decode
   or copy in this test, and packs contain only images and the brief.
4. **13:12 Disk.** The 300 MB budget and the batch-by-batch deletion were set for the cloud disk; the PC has room.
   Raw scans are kept until all 39 copies are frozen, then deleted with their hashes kept (plan v1.1). Packs are kept
   until the copies are frozen.
5. **13:12 Dates in the briefs** come from the round 1 review index (header dates of the filed transcriptions), marked
   "from an index, not checked", as the prereg says.
6. **s348 resolved (13:16).** A second plain GET of the same URL returned 2,151,475 bytes, sha256
   6d2ff346a2e9b0ee1c2b567f771947fd50a06317ce65158decf2f38364c10713, identical to the cloud fetch. The first PC fetch
   decodes to the same pixels (Pillow `ImageChops.difference` bounding box: none); it differs only in a JFIF header
   block added by the server. The re-fetched file (matching the cloud) is the one packed for No 262; both are logged
   (`refetch348\`).
7. **13:16 The slip's image is cut to the slip only** (see `PACK_NOTES.md`), so that No 298's header and lines on
   s411R are not in the slip's pack. The prereg names the slip on s411R but not the cut; the cut follows its rule that
   no page of another despatch is included.
8. **13:18 Clipped L pages: packs rebuilt, four pieces copied again.** The first L-page cuts stopped at the darkest
   column near the gutter, which on several scans lies inside the last group of each line. Copyists of Nos 258, 261 and
   265 reported line ends cut by the image edge (17, 4 and 8 groups marked `?` at the edge, and possibly whole groups
   lost); a strip check of every L page around its cut (`thumbs/Ledges_*.png`) shows the same on s362L (No 267) and
   s386L, s392L, s396L, s404L, s414L, s416L (not yet copied). Fix: every L page is now cut 150 px past the gutter
   (s411L 30 px, because No 298's page begins just beyond it); the strips show blank paper in that band on every L scan
   but s411. Rule, fixed now and before any decode: for Nos 258, 261, 265 and 267 the copy of record is a new blind copy
   made by a new copyist from the rebuilt pack (`packs_redo\`); the clipped first copies are kept unchanged and
   reported, never used as input. No copy is edited. The prereg's "first frozen fresh transcription" is read as the
   first one made from a pack that shows the whole page; the clipped copies could not be complete. Malcolm may prefer
   to treat the clipped copies as the record; both are kept so either can be used.

9. **Clear text runs past the last image (13:25 Brisbane).** The recut copies of Nos 258 and 265 report that the cipher ends on the pages given (258 at s335L24, 265 at s358L14) and that a clear French paragraph follows, whose catchword ("encore", "Son") shows it continues on the next page (s335R, s358R). Those pages are not in the prereg page list because they carry no cipher. No change: the count is over cipher words only (prereg s5), so nothing measured is missing. Recorded so the reading can say the clear text is not given.
10. **Batches and decoys fixed before any decode (13:25 Brisbane).** `step3/make_batches.py` puts the 39 pieces in 8 batches in date order (7 of 5, 1 of 4) and draws one decoy per batch with random.Random(20261204 + batch): source piece from another batch and its position. Labels R01-R47 run in reading order. Output `step3/BATCHES_1792.tsv` (coordinator only).
11. **13:28 The slip's first cut clipped its right edge.** The copyist of the slip reported lines 01-03 cut at the image edge. A low-resolution view of s411 (thumbs/slip_edge.png, about 540 px wide; no group noted) shows the slip runs to about x 3350, past the first cut at 3290. Recut at x 1795-3400, y 965-2810 into `packs_redo/298slip_cipher` (hashes in packs_redo/PACK_HASHES.tsv) and copied again by a fresh agent. The clipped first copy is kept in copies/clipped_first and is not input.
12. **13:36 Reader and C4 model not on this PC.** fr-1750-nospace is built by lang/lm.py from Project Gutenberg texts fetched on first use; it is not cached in the repository. Readers are told they may use it as a check (prereg s5) and C4 needs it. Building it means fetching public corpora. Left for step 5: build it then (plain GET of the Gutenberg texts named in lang/corpora.py), or run C4 and the readers' check without it if Malcolm prefers. It is not part of the figure of record.
13. **13:36 Neutral line labels.** Reader folders replace the copies' line labels (s<scan><page><nn>) with L01, L02 ... so that scan numbers do not show date order or mark a decoy. Maps stay with the coordinator; lint maps them back.
14. **13:36 Raw scans deleted** after all 39 copies were frozen (RAW_HASHES_AT_DELETE.tsv; also No 246's five scans, RAW246_HASHES_AT_DELETE.tsv). Packs (cut pages) kept for C6 adjudication.
15. **Line-label conventions differ between copies.** Some copyists counted wholly clear lines in the line numbers (Nos 262, 284, 289, 290, 294), others numbered cipher lines only. The decode is line by line and the count is over groups, so nothing measured changes; C6 alignment must match by groups, not labels.
16. **03:51 #1023 post confirmed; French model route.** Malcolm posted the inputs hash on #1023 (comment 7400414401, created 2026-12-04T03:45:07Z, body carries 1125c076...; read by public REST, saved as C:\cb\repro\comment_7400414401.json). He confirmed the recut copies (item 11) and directed: use the registered model fr-1750-nospace via lang.lm.load, do not build a new one, record its SHA-256 and the repo commit, then decode at once. fr-1750-nospace **is** registered (lang/models.json at commit 1ddbbd7388dc57273f4fdd3f961c1913487d267d: order 5, no spaces, norm modern, source fr-gutenberg = 28 Gutenberg texts listed in lang/sources.json). Its recipe is fixed by these committed files: models.json 9e8ba4aa8ef86295113e8d10fca7fd709f7e338a08b7f29984f4624739634bf4, sources.json 586aa8c32bc23556cbb018e07ef3f2bf16a9b576c35531f97d771087b4e3117b, lm.py c563c7f0a006c1305203bcd93ee481af62675d765a8bd111f5ca4d7cbc66abb4, corpora.py 8c9fb1da43ba9f1a67e158d923f428f6358b3d5ea0653530505da9d66373062c. lm.load builds the cache on first use by plain GET of those 28 texts. At 13:50 the first GET (pg5158) returned HTTP 503 from gutenberg.org (curl confirms 503 on both URL forms). Because the model is fixed by the committed recipe, not by anything chosen here, the decode goes ahead now as directed (the decode does not use the model). lm.load is retried in the background from a copy of lang/ in C:\cb\r1792\lm\ (the repo export is not changed). The built model's file SHA-256 will be recorded here when it loads; C4 and the readers' model check wait for it. If gutenberg.org stays down, readers start without the model check (it is optional in the brief) and C4 is reported as not run.
17. **13:57 Readers started without the French model.** Decode run 1 at 03:53:38Z (FREEZE_DECODE_1792.txt; RUN1_HASHES sha256 dabbce22...); C2 second run byte-identical, 40/40 files. Reader packs built by make_reader_packs.py and frozen 03:55:57Z (READER_PACK_HASHES sha256 41abe1d6...). gutenberg.org still returned 503, so the eight Opus 5.5 readers were told the model is not available in this run (the brief lists it as an optional check only). The readers' prompt is otherwise the brief plus folder isolation.
18. **Pre-decode stamp came late.** At 13:51:52 the stamp of PC21792 (with item 16 in it) wrote MANIFEST.sha256 84a167ecbca252ce12831e6e5d32db46886d2e298401c301133324ae5eecaf68, but the time-stamp servers were slow; the stamp script retried and both tokens were granted at 03:58:24Z (FreeTSA and Sectigo), 4 min 46 s after the 03:53:38Z decode. So the external timestamp does not prove item 16 was written before the decode; the evidence for that order is local (file times and this log). The folder is stamped again with everything in it.
19. **14:10 Lint v1.1 written after the readings came back; v1.0 kept and reported.** The frozen lint v1.0 (SHA-256 8a749813...) failed all 47 readings for two reasons that are not reading faults: (a) it aligns line by line, but readers wrote a word that runs over a line end whole on its starting line (the brief said one reading line per decode line and did not say how to split words); (b) its banned-form scan covered the whole file and read the mandated AI-work header and English notes as '(x)' or '[Word]'. lint_1792_v11.py imports v1.0's rules unchanged and changes only: whole-piece alignment, 'xx-' / '-yy' joined, banned-form scan over reading lines only with '(x)' matched without spaces (decoder T form), bare punctuation tokens (a decoder '(') not words, and a forward search instead of recursion. Its --fix mode makes the only correction the prereg allows: the word at the first point that does not align is turned into a hole as '[?word]', letters unchanged, then the search reruns; each correction is logged (LINT_<label>_v11.txt) and given a gap-table line (linted/GAPS_<label>.tsv). Result: 47 of 47 clean, 26 labels with corrections, 62 corrections in all, banned forms 0, missing lines 0. Per-label v1.0 outputs are kept beside them (LINT_<label>_v10.txt). The real unmarked changes it caught are of the kind the review found (e.g. 'port- -ra' read 'portera'; 'vœ- eux' read 'vœux'; 'ra- port' read 'rapport').
20. **14:14 First-pass figures frozen** (FREEZE_FIRST_PASS_1792.txt, FIRST_PASS_HASHES sha256 ab2f4d17...): raw readings and gap tables, linted readings, lint outputs both versions, MEASURE_1792.tsv. No reading was changed except by item 19's logged marks.
21. **C5 decoy line crossed in batch 6.** Decoy R34 (No 275 under permuted key) measures 1 - 215/(312 + 215) = 0.592, at or above the 0.50 line, though its reader called it not French and wrote no translation. By the prereg, batch 6 is read again by a fresh reader; both figures are given and the first stays the figure of record.
22. **14:25 fr-1750-nospace built from the official PGLAF mirror.** www.gutenberg.org kept returning HTTP 503 (seven probes 03:50Z to 04:15Z, lm/RETRY_LOG.txt). gutenberg.pglaf.org (Project Gutenberg's own mirror) served the same /cache/epub/<n>/pg<n>.txt files. I fetched the 28 texts named in sources.json (fr-gutenberg) one at a time, 1 s apart (lm/PGLAF_FETCH.tsv: number, HTTP 200, bytes, SHA-256, time), and wrote the corpus exactly as corpora.fetch does (strip_gutenberg on each, joined by blank lines) to lang/corpora/fr-gutenberg.txt in the copy (SHA-256 b4f3f9ddf0c2228fbf06468ff176be2c1b7de188b5098531070f1c1e3a6cbc23, 13,417,276 bytes). The only change from lm.load's own route is the host. Then lm.load('fr-1750-nospace') built the registered recipe (commit 1ddbbd7388dc; models.json, sources.json, lm.py, corpora.py hashes in item 16): DenseLM order 5. Model files: fr-1750-nospace.o5.ns.npy SHA-256 582ec00154da41e2147c88c739e5873c5ca024b831800951ed5b759c4f7fa0d2; .json 709a1961c838eecceafdfdbe1bd338518c5d06304c7c96a010036da20462190f. The readers had already worked without it (item 17); it is used for C4 only.
23. **C4 first run discarded.** The first C4 run scored the joined values without lang.lm.norm, so capitals, accents, apostrophes and digits went to the model unnormalised (No 282 came out rank 781). The script was corrected to normalise as the model was built (lm.norm modern, no spaces) and run again; both outputs are kept: c4/C4_1792.tsv, and c4/C4_1792_unnormalised.tsv regenerated with the first-run script (c4_language_unnormalised_FIRST_RUN.py; it reproduces No 282 rank 781). C4 is descriptive and not part of the bar.
