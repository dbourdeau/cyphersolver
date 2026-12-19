# Riksarkivet Skrivelser till konungen sweep (2026-12-19)

Run by Muthana03, with Claude Code (Anthropic Fable agent), 19-20 Dec 2026. Reserved in issue #2825.

Scope: Riksarkivet (Stockholm), "Skrivelser till konungen" (SE/RA/1133), series 1133.01-1133.05 (1521-1609) and
the units of 1133.07 (Gustav II Adolfs tid) that the 13 Nov 2026 paging sweep
(`research/sweep_2026-11-13_nordic_paging/`) could not load, nos. 26-35.

Result: every unit is resolved to its image series. Seven volumes of 1133.07 were paged leaf by leaf (1,537 images).
Four candidate rows (none vetted), one key lead. **1133.01-1133.05 were resolved but not paged**: the image
budget went on the 1133.07 volumes first. They are listed under "What is left".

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
- R0002221, R0002223, R0002226, R0002228, R0002230: no cipher seen.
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

Images are in a scratch folder outside the repo (`C:\Users\Muthana\ciphers\scratch\riksarkivet\`), not committed.
