# Riksarkivet Skrivelser till konungen sweep (2026-12-19)

Run by Muthana03, with Claude Code (Anthropic Fable agent), 19-20 Dec 2026. Reserved in issue #2825.

Scope: Riksarkivet (Stockholm), "Skrivelser till konungen" (SE/RA/1133), series 1133.01-1133.05 (1521-1609) and
the units of 1133.07 (Gustav II Adolfs tid) that the 13 Nov 2026 paging sweep
(`research/sweep_2026-11-13_nordic_paging/`) could not load, nos. 26-35.

Result: every unit is resolved to its image series. Seven volumes of 1133.07 were paged leaf by leaf (1,537 images).
Four candidate rows (none vetted), one key lead. In part 2 (below), twelve volumes of 1133.02-1133.05 were paged in
full (3,815 images) with no cipher lead; 1133.01/1-5, 1133.02/2, 1133.05/6-10 and 1133.07/34 (3,779 images) are
still unpaged. The "Paged here" column of the units table is part 1 only.

## Routes

Worked, no login and no bot check:

- `https://data.riksarkivet.se/api/records?text=*&max=100&offset=N&facet=PartOfArchive:Skrivelser till konungen`
  lists the 329 units of SE/RA/1133.
- `https://data.riksarkivet.se/archive/<id>.jsonld` lists **all** IIIF manifests of a unit.
- `https://lbiiif.riksarkivet.se/arkis!<series>/manifest` and
  `https://lbiiif.riksarkivet.se/arkis!<series>_<nnnnn>/full/900,/0/default.jpg`, sent with
  `Referer: https://sok.riksarkivet.se/`. One request every 2.2 s; no 403, no 429, no failed image.
- de-crypt.org record search through `research/sweep_2026-11-11_german/decode_search.py`.

Blocked or dead:

- `sok.riksarkivet.se/oxenstierna?...` (the Oxenstierna edition search) answered with a "Verifiera att du är
  människa" check. Left alone; nothing was fetched from that path.
- The first manifest of each 1133.07 unit 26-35 (R0001313-R0001322) returns HTTP 400. That is why the 13 Nov
  sweep recorded these units as not loading. Each unit has a second, live series (R0002221-R0002230), found in
  the JSON-LD. The same may hold for other Riksarkivet units recorded as dead elsewhere.

## Units resolved

`resolve.py` writes `units.json`. Image counts are canvases in the manifest.

| Unit | Content | Series | Images | Paged here |
|---|---|---|---|---|
| 1133.01/1 | to Gustav I, 1521-25 | R0000447 | 292 | no |
| 1133.01/2 | 1526-30 | R0000448 | 235 | no |
| 1133.01/3 | 1531-35 | R0000449 | 354 | no |
| 1133.01/4 | 1536-45 | R0000450 | 261 | no |
| 1133.01/5 | 1546-60 | R0000451 | 349 | no |
| 1133.01/6 | undated | not digitised (no manifest) | | |
| 1133.02/1 | to Erik XIV: priests, soldiers, Narva trade, unknown | R0000482 | 421 | no |
| 1133.02/2 | I-Ö | R0000483 | 358 | no |
| 1133.03/1 | to Johan III | R0000486 | 401 | no |
| 1133.03/2 | A-E | R0000487 | 221 | no |
| 1133.03/3 | F-J | R0000488 | 306 | no |
| 1133.03/4 | K-R | R0000489 | 339 | no |
| 1133.03/5 | S-Ö | R0000490 | 345 | no |
| 1133.03/A:1 | 1581 | not digitised (no manifest) | | |
| 1133.04/1 | to Sigismund | R0000549 | 288 | no |
| 1133.05/1 | to Karl IX: admirals, captains | R0000583 | 201 | no |
| 1133.05/2 | | R0000584 | 298 | no |
| 1133.05/3 | 1601-09 (Count Johan of Nassau, Duke Hans Adolf of Holstein ...) | R0000585 | 382 | no |
| 1133.05/4 | A-B | R0000586 | 335 | no |
| 1133.05/5 | | R0000587 | 278 | no |
| 1133.05/6 | | R0000588 | 305 | no |
| 1133.05/7 | | R0000589 | 307 | no |
| 1133.05/8 | | R0000590 | 319 | no |
| 1133.05/9 | | R0000591 | 356 | no |
| 1133.05/10 | | R0000592 | 239 | no |
| 1133.07/26 | Johan Casimir 1622-28 | R0002221 (R0001313 dead) | 308 | 1-308 |
| 1133.07/27 | Johan Casimir 1629-32 | R0002222 (R0001314 dead) | 227 | no: already in the catalogue |
| 1133.07/28 | Radziwil-Rosladin | R0002223 | 234 | 1-234 |
| 1133.07/29 | Rostein-Ryning | R0002224 | 168 | 1-168 |
| 1133.07/30 | | R0002225 (R0001317 dead) | 352 | no: paged by the 13 Nov sweep |
| 1133.07/31 | Schrapfer, Adam | R0002226 | 208 | 1-208 |
| 1133.07/32 | So-Sy | R0002227 | 318 | 1-318 |
| 1133.07/33 | T | R0002228 | 140 | 1-140 |
| 1133.07/34 | U-Ö | R0002229 (R0001321 dead) | 404 | no |
| 1133.07/35 | Varjehanda | R0002230 | 161 | 1-161 |

Unit descriptions for 1133.05/2 and /5-/10 are in `units.json`.

## How the volumes were paged

Every image was downloaded at 900 px (`dl.py`), laid out on contact sheets (`sheets.py`), and every sheet was
looked at. The digit-texture detector (`digi.py`, `top.py`) ranked the windows of each volume and the top 64 were
viewed as crops (the second 64 too for R0002224 and R0002227). Suspects were opened at 2000 px (`rik.py pick`).

Limits: a contact sheet shows a block of numbers or symbols, not a few cipher words inside a cursive letter. The
Spens and Rusdorf passages were first seen on the sheets and confirmed by the detector; a letter with one or two
enciphered names could have been missed. Johan Casimir's French autographs (R0002221) are damp-stained and the
Schrapfer file (R0002226) is faint in places; both were judged from the sheets and the detector crops only.

Requests: 1,537 images at 900 px, 14 at 2000 px, about 40 manifest and JSON-LD calls, 4 API pages.

## Finds

Rows are in `candidates.json`. No row has a vetting block: the editions that could cover them were not opened.

1. **Sir James Spens to Gustav II Adolf, London, 10 Sep, 20 Sep and 2 Oct 1626** (three rows). 1133.07/32,
   R0002227 images 54-60. Latin letters, about half in a number cipher: comma-separated two-digit homophones
   (16-89) and three-digit codes with Latin endings. No decipherment on the leaves. The 20 Sep letter is there
   twice (two bare copies). A note in a later hand says the originals are also in the collection Anglica.
2. **Rusdorf to Elizabeth of Bohemia, London, April 1625** (one row). 1133.07/29, R0002224 images 89-91. French
   newsletter with about 20 lines of the same number cipher, no decipherment on the leaves.
3. **Key lead** (`key_leads.json`): in the same Rusdorf file, R0002224 images 85-88, the French "Resolution
   donnée en Gallia à Mr Bellin" (1625) twice: once in cipher, once in plain text with the cipher numbers over
   every word. It is a worked decipherment, so not a lead, but the table can be read off it.

The Spens letters and the Rusdorf letter use the same cipher as the Bellin resolution. This was checked on a few
words only (Bellin table: g,o,r,d,?,n,i,? for Spens's "17,22,34,28,46,18,25,49"; "mariage" and "fiat" in
Rusdorf). Nothing was deciphered in this sweep. The four rows are class A for that reason, and should be easy.

The same table should be tried on DECODE R4333-R4337 (Rusdorff to Oxenstierna, 1628, catalogue 207) and on the
comma-separated cipher noted in leads 3980 and 3991 (Camerarius volumes, Munich). Not tested here.

## Checked and left out

- R0002224 images 85-88, the Bellin resolution: deciphered at the time. Key lead only.
- R0002224 images 76-84: Rusdorf to Frederick of Bohemia, March 1625, clear. The cover note says it is printed in
  the Rusdorf *Mémoires et négociations*.
- R0002224 images 28-45: Jacob Roussel's printed *Epistolae* (1632). Print.
- R0002227 images 53 and 60-62: Spens letters of 23 Aug 1626 and later, clear.
- R0002223 images 67-73: Thomas Roe, 1630, clear.
- R0002227 images 261-262 and R0002230 image 9: columns of figures (accounts, muster lists), not cipher.
- R0002221, R0002223, R0002226, R0002228, R0002230: no cipher seen. **Corrected 29 Dec 2026:** R0002230 images 35-36 hold a French letter to Gustav II Adolf partly in
  number cipher (issue #4055, and `research/sweep_2026-12-28_riksarkivet_varjehanda/`).
- R0002222 (1133.07/27): not paged. The volume already has catalogue entries 5348, 5349, 5392, 5436 and 5437
  (Johan Casimir, 1631-32).

## Prior art searched

- `known.py`: "Spens", "Jakob Spens", "James Spens", "1133.07", "Rusdorf", "Bellin". No row for either volume.
- DECODE: "Spens" 0, "Riksarkivet Skrivelser till konungen" 0, "Johan Casimir" 0, "Bellin" 0; "Rusdorf" and
  "Rusdorff" give R4333-R4337 only.
- Cryptiana snapshot (`unsolved.htm`): no Spens or Rusdorf entry.
- Web: four searches on Spens's cipher letters, one on the Rusdorf edition. No published decipherment found.
- **Not opened** (so no vetting): A. Jönsson (ed.), *Letters from Sir James Spens and Jan Rutgers* (AOSB II:13,
  2007; Spens to Oxenstierna); A. Duncan, *The Diplomatic Correspondence of Sir James Spens of Wormiston*
  (typescript, Uppsala UB E 379 d:1); E. W. Cuhn (ed.), *Mémoires et négociations secrètes de Mr. de Rusdorf*,
  vol. 1 (Leipzig 1789); Rusdorf, *Consilia et negotia politica* (1725).

## What is left

- **All of 1133.01-1133.05**: 23 digitised volumes, 7,190 images (series in the table). This is the main part of
  the reservation and is untouched. 1133.05/3 (foreign princes, 1601-09) and 1133.03 (Johan III) look the most
  likely places for cipher.
- 1133.07/34 (R0002229, 404 images): not paged by either sweep.
- 1133.07/27 (R0002222, 227 images): in the catalogue for 1631-32, but not paged in full for 1629-30.
- 1133.01/6 and 1133.03/A:1 have no images.
- Open the four editions above, then vet or drop the four rows.
- Spens's originals in Anglica: not among the three Anglica volumes the `sweep_2026-11_riksarkivet_west` sweep
  found digitised.
- The Oxenstierna edition search behind the human check was not used.

## Files

- `resolve.py`, `units.json`: unit to image series.
- `rik.py`, `digi.py`, `top.py`, `dl.py`: copied from `sweep_2026-11-13_nordic_paging`, with the scratch path
  changed, a stop on 403/429 and a 2.2 s pause.
- `dlq.sh`, `sheets.py`: download queue and contact sheets.
- `build_candidates.py`: writes `candidates.json` and `key_leads.json`.

Images are in a scratch folder outside the repo (a local scratch folder), not committed.

## Part 2 (1133.01–05)

Run 20 Dec 2026 by Muthana03 with Claude Code (a subagent), same method and limits as part 1: 900 px downloads
(`dl.py`, 2.2 s between requests), 30-leaf contact sheets (`sheets.py <series> a b 6 5 330`), every sheet looked at,
top-64 digit-texture crops per volume (`top.py`) looked at, suspects opened at 1500-1700 px (`rik.py pick`). No 403,
no 429, no check or login on any request.

**Result: no cipher lead in the 3,815 leaves paged. No row was added to `candidates.json` (still the four part-1
rows) and nothing to `key_leads.json` (still one entry).**

### Paged (all images of each volume, cover and "SLUT" card included)

| Unit | Series | Images | Result |
|---|---|---|---|
| 1133.05/3 (foreign princes, 1601-09) | R0000585 | 1-382 | no cipher |
| 1133.04/1 (to Sigismund) | R0000549 | 1-288 | no cipher |
| 1133.03/1 (to Johan III) | R0000486 | 1-401 | no cipher |
| 1133.05/1 (admirals, captains) | R0000583 | 1-201 | no cipher |
| 1133.02/1 (to Erik XIV) | R0000482 | 1-421 | no cipher |
| 1133.05/2 | R0000584 | 1-298 | no cipher |
| 1133.03/2 (A-E) | R0000487 | 1-221 | no cipher |
| 1133.03/3 (F-J) | R0000488 | 1-306 | no cipher |
| 1133.03/4 (K-R) | R0000489 | 1-339 | no cipher |
| 1133.03/5 (S-Ö) | R0000490 | 1-345 | no cipher |
| 1133.05/4 (A-B) | R0000586 | 1-335 | no cipher |
| 1133.05/5 (Spanish, French, Dutch, Latin letters, 1600s) | R0000587 | 1-278 | no cipher |

### Looked at and left out

- **Peasants' house marks (bomärken)** used as signatures or listed beside names, in rows of symbols under letters:
  R0000486 images 5, 44, 54, 55, 212, 232, 267, 374 (image 267 says "wårt bomärker"); R0000584 images 37, 38, 44,
  46, 49, 50, 53, 58, 60, 67, 85, 99, 200 (images 85 and 99 open at 1600 px: a row of signs under a clear letter;
  99 is signed by Hans Nilsson, bonde in Lippen Roden, and the text speaks of the jurors' "bomärken"); R0000587 image
  185 (a row of marks, each labelled with a name and parish, 1608). Marks are not a script and carry no text.
- **Merchants' marks**: R0000482 images 92-94, 232-233; **tally marks** R0000482 images 96-97; a tally-stick sketch on
  R0000490 image 277.
- **Show-through of ink from the other side of the leaf** that looks like symbols: R0000487 image 113, R0000489
  image 218 (opened at 1600 px: a letter written at right angles, reversed).
- **Columns of figures and word lists** (accounts, muster rolls, price lists): R0000487 images 99, 102; R0000488 70,
  71, 211; R0000489 95, 336, 337; R0000490 62, 185-187; R0000587 images 16, 24 (Dutch trade memorandum and peace
  articles, plain), 253-254; R0000482 image 353 (account figures).
- A sketch map, R0000488 image 99; a Latin letter, R0000488 image 124.
- Archivists' index slips pasted on the covers (dates in fractions), R0000586 images 3, 40, 104, 121, 246, 305 and
  R0000587 images 134, 139, 161, 178, 184, 195, 249, 262: not cipher.
- Not opened at high resolution: R0000583 image 126 (a small table in the margin on the sheet); R0000486 image 19
  (inventory list), judged from the sheet.

### Prior art

No candidate, so no per-candidate `known.py` or DECODE run. `known.py` was run on "Skrivelser till konungen",
"Johan III", "Karl IX" and "Riksarkivet" to see what the catalogue holds for these volumes: only the 1133.07 and
1133.08 rows from earlier sweeps and the part-1 rows; no entry for 1133.01-1133.05. The searches listed for part 1
(Konung Gustaf den förstes registratur; Handlingar rörande Skandinaviens historia; Tomokiyo's Cryptiana; Lasry)
were not repeated for lack of a find.

Limit, as in part 1: a contact sheet shows a block of symbols or numbers, not one or two enciphered words inside a
cursive letter. The detector crops (900 px) would show a number run in the body text, but not a single word.
Johan III's German and Latin correspondence (1133.03) and the Dutch and French letters of 1133.05/5 are the most
likely hiding places for a short cipher passage.

### What is left

- Unpaged: **1133.01/1-5** (R0000447, 448, 449, 450, 451; 292 + 235 + 354 + 261 + 349 = 1,491 images, 1521-60) and
  **1133.02/2** (R0000483, 358 images, I-Ö), **1133.05/6-10** (R0000588 305, R0000589 307, R0000590 319,
  R0000591 356, R0000592 239 = 1,526 images). A few images of R0000588 were downloaded before the queue was
  stopped; none was looked at. **1133.07/34** (R0002229, 404 images).
- Total unpaged in 1133.01-05: 3,375 images. Stopped at the image budget (3,815 of about 4,000) and the time
  budget (about 2 h 50 min).
- Part 1's "What is left" list is superseded for the volumes in the table above.

### Housekeeping

- The part-1 files were not in the main checkout's working tree (the folder was empty); they were restored from
  branch `sweep-riksarkivet-skrivelser` with `git show`. Nothing was committed.
- `rik.py` line 9 (the `SP = ...` default) was syntactically broken in the committed version (an unterminated
  string); repaired to `SP = os.environ.get('RIK_SP', 'scratch')`. Set `RIK_SP` to a local scratch folder.
- `queue.sh` (new): priority-ordered download queue for part 2, one `dl.py` call per volume. It was started with
  `RIK_SP` set and stopped by hand after R0000587.
