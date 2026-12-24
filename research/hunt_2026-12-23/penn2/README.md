# Lane penn2: OPenn (openn.library.upenn.edu), 23 Dec 2026

## Summary
- ready.json: empty. The one record, Penn Ms. Codex 545, was broken by the second reader on 23 Dec 2026 and moved to held.json (codex545_reading.md, verified.json).
- held.json: 8 records (Codex 545; Codex 537 ff. 8v-9r; LJS 423; LJS 225; LJS 382 ff. 57r-60v; LJS 236 f. 275v; Codex 535 vol. 1, montauti1692 system; Codex 326 ff. 398v-399v, key and ciphertext together).
- attach.json, messages.json: empty.

## Access, blocks, breaches
- Host openn.library.upenn.edu only, one process (daemon.py), at least 3.05 s after the end of each request, 20 s after a failure. No 403, 429 or bot challenge all day; about 14 time-outs (code 000), each retried once. robots.txt bars only the TIFF masters (first lane's note); only web JPEGs and TEI files were fetched.
- The downloader crashed once at 11:12 (a local race between my deletions and its disk-size count, not a refusal) and was restarted at 11:18 as a new process; stopped for good at 11:44 with a STOP file. About 6,030 requests in all.
- Downloads kept in my scratch folder, deleted after viewing (peak well under 3 GB); all deleted at the end.
- Breaches: none known. One slip: the broad description screen (kw.py) was run only on the first ~600 TEIs; the TEI files fetched later (to 1,022) had only the strict screen (kw2.py) before I deleted them.

## A. Descriptions (TEI)
- Fetched 1,022 Penn Codex TEI records (of 1,315 queued Penn Codex records; 293 not fetched). Strict cipher-word screen on all 1,022: hits were watermarks "too faint to decipher", undeciphered ownership notes and the like, plus Codex 534 (montauti1692 target, known) and **Codex 326** ("a cipher (f. 398v-399v)"), which was opened: key and ciphertext, held.
- Not fetched: 293 Penn Codex TEIs, teiA (725) and teiB (512) lists, and the 9,238 lowest-priority descriptions in teiC (mostly Indic mscoll390, Free Library leaves, rent and church books).

## What is left
- Codex 545: versos of images 313-1687 viewed by the second reader (lane penn3), no further cipher. The cipher is broken, about 20 units still open (codex545_reading.md).
- Codex 326 ff. 398v-399v: decode with the keys on the page.
- (Taken up in lane penn3, see its README for what was viewed) Codex 535 vol. 1 images 690-1150 and all of vol. 2 (images 1151-1902, an 18th-century copy); Codex 538 images 299-1044.
- (Taken up in lane penn3, see its README) Unpaged LJS ranked next: LJS 441 (261 images), 251 (283), 479 (49), 492 (17), 449 (81), 456 (56), 455 (477), 458 (399).
- Broad TEI screen for the later-fetched records; the unfetched TEIs above.

## C. Codex 466 Dieci key against catalogue 4491, 4492, 4493, 4503: not testable here
All four records are `not online` (Archivio di Stato di Firenze, Otto di Pratica, Responsive, filza 53, cc. 10-11, 73, 108, 71), known only from the
inventory. A search of the checkout for "filza 53", "Tedaldi" and "Carnesecchi" found the catalogue rows and the sweep files of 6 Dec 2026, and no
transcription, image or cipher text. So no decode and no shuffled control was run, and the key was not transcribed. It needs scans of filza 53.

## B. Pages (progress log; image numbers count from 0 at the front cover)
- Codex 538: images 0-298 viewed, no cipher.
- Codex 537: all 1101 images viewed (pages without ink, about half, sorted out by script); cipher ff. 8v-9r only (codex537_reading.md).
- LJS 423: images 0-176 viewed (177-178, back cover, not); cipher manual with keys, held.
- LJS 165: all 193 images, no cipher (English household recipes).
- LJS 225: all 49 images; manual with keys, no ciphertext, held.
- LJS 382: all 203 images. F. 93v has one coded word group under "Almasar" (about 10 letters, "vfvfdd drfs"): under the minimum, not kept. Sign cipher ff. 57r-60v = target ljs382, read through, held (ljs382_reading.txt).
- LJS 484: all 193 images, no cipher (formal veterinary text; seen at 250 px per page, enough for signs, not for a coded line in the text hand).
- LJS 220: all 299 images, no cipher (French medical recipes; the letter pairs in the margins, aa-dz, are index marks).
- LJS 236: all 473 images (0-472; 467 and 471 sorted out as blank by script). One recipe on f. 275v has three words with dots for vowels, all glossed: held. No other cipher. The accounts and pen trials on ff. 164v-167v and 265r-266r are plain Italian.
- Codex 1055 (picked from its description): all 25 images (0, 1, 23, 24 blank by script). Seals and characters of planets and angels with French labels; not cipher.
- Codex 124: all 185 images (0, 3, 4, 5, 7, 168-170, 173-181, 183, 184 blank by script), no cipher; alchemical signs, with their key on pp. vii-viii.
- Codex 1264: all 25 images (0, 2, 3, 21-24 blank by script). Planet seals and number squares with German text; not cipher.
- Codex 128: all 49 images (0, 1, 48 blank by script), no cipher; German and Latin alchemy in clear.
- Codex 535 vol. 1: images 0-689 viewed (blanks by script; the sorting was checked by eye on images 0-59 and was right). Cipher seen on ff. 16v, 48v, 54r, 63r-63v, 65r-65v, 84r-85r, 93r-93v, 95r, 101r (one word), 123r-123v, 154r, 157v, 158r, 184v; short runs in long text pages can have been missed. The montauti1692 system, readable, held. No cipher seen on images 376-689 (ff. 187r-343v, March 1694 to February 1696), so the volume was dropped under the 300-page rule; images 690-1150 of vol. 1 and all of vol. 2 (18th-century copy) not viewed.
- **Penn Codex 545** (Segreteria di Stato to Vidoni, 1686-1697; 1,689 images): images 0-312 viewed (ff. 1r-154r of vol. 1, Malta, July 1686 to December 1688), no cipher.
  Images 313-662 rectos viewed (ff. 155r-329r, Jan 1689 - Dec 1691; versos are show-through or blank, checked on the 0-312 run, not viewed for 313-662). **Find: f. 235r (image 474), a full page of digit cipher, Rome 6 Jan 1691, to the nuncio in Florence**: transcription `codex545_f235r.txt`, record in `ready.json`. Facing leaves 471, 473, 475, 477 checked: no decipherment. Segmentation: singles 2, 4, a; pairs otherwise (324 groups, 59 types). Homophonic anneal (it-cinquecento, scratch scripts) did not converge; a shuffled control is not a fair test here because shuffling removes the long repeats.
  Rectos 664-1012 viewed (vol. 1 ff. 330r-437r, Dec 1691 - Dec 1692; vol. 2 ff. 1r-61r, Jan - Sept 1693): no cipher.
  Rectos 1014-1280 viewed (vol. 2 ff. 62r-195r, Sept 1693 - Apr 1695): no cipher.
  Rectos 1282-1612 viewed (vol. 2 ff. 196r-361r, Apr 1695 - June 1697): **two more pages in the same cipher, vol. 2 f. 236r (image 1362, Rome 22 Oct 1695) and f. 248r (image 1386, Dec 1695)**, transcribed in `codex545_v2_f236r_f248r.txt` and added to the one `ready.json` record (the two 1695 pages share 13 runs of ten figures, so one key; the 1691 page has the same parse and frequency profile but shares no run of eight figures with them, so the same key is probable, not proved; kept as one record). Rectos 1614-1682 viewed (vol. 2 ff. 362r-396r, June - Dec 1697): no cipher; 1684-1688 are blank or binding (script sort). Versos of images 313-1688 not viewed: on 0-312 every verso was blank or show-through, so only rectos were queued.
