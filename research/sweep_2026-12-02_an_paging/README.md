# Archivi Nazionali digitised series, paging (2 Dec 2026)

Goal: page the digitised diplomatic series that the portal's description search cannot reach (follow-up to
`../sweep_2026-11_an_digitised/README.md`, "Not reached").

## Route found (the earlier note said the manifest pattern was unknown)

- Record page `.../unita-archivistica/-/ua/view/<id>` carries `data-url-manifest="https://public-api.prod.os01.ocp.cineca.it/api/v1/apipublic/resource/<uuid>/manifest/<uuid2>"` (curl, no cookie).
- That manifest and the IIIF 3 images answer plain curl with no token: `.../apipublic/resource/iiif/3/<imageid>/full/1272,/0/default.jpg`. About 1.4 images a second with 4 workers, no block seen.
- Tree walk: `walk.py <entitaId> out.json` (children endpoint, `hasOggettiDigitali` per node). `fetch.py` resolves units to manifests and downloads; `score.py`, `sheets.py` rank pages and build contact sheets. Images, sheets and `res.json` are git-ignored.

## What is digitised (tree walks, 2 Dec 2026)

| Set | Entity | Digitised units | Canvases |
|---|---|---|---|
| ASVe Miscellanea documenti turchi | 43014609 | 1,806 of 2,152 (all "senza titolo", dated 1454-1700s) | 7,563 |
| ASMi Potenze sovrane (Sforza letters) | 20556198 | 168 with images (of 343 nodes) | 7,626 |
| ASGe Archivio Segreto digitale (treaties 958-1613; Diversorum 1382-1510; Litterarum 1427-1447) | 17073321 | 1,150 nodes, not resolved yet | ? |
| ASVe Senato Deliberazioni, Collegio Notatorio/Secreti/Relazioni, Dieci Deliberazioni | 42633606, 42632295, 42632361, 42653139 | registers, not walked | ? |

Not digitised (zero units): Lettere e scritture turchesche, Misc. documenti Algeri/Egitto/..., Podocataro, documents found in the Doge's Palace restorations 1906, Avvisi, Commemoriali, Annali, Misc. ducali.

## Detector limit

`det.py`/`det2.py` (from `sweep_2026-11-13_map_paging`) rank dense handwriting, printed circulars and account tables as high as cipher on this material (Milan top 24 = no cipher). Contact-sheet viewing at 8 pages a sheet is about 950 sheets per set. Nothing in `candidates.json` yet.

## Paging log

- 2 Dec, pass 1: Turchi top 136 pages by run-rank and Milan top 80 (of the ~2,300 then downloaded) viewed on 256-400 px contact sheets, 7 opened at full size. **No cipher.** False positives: Greek-language letters (the Turchi fonds holds Greek, Ottoman with tughra, Venetian copies), printed circulars (Milan 20555268), ducat account lists with margin tick marks (Milan 20555160, 20555163), seal and stamp pages. Checked and dropped at full size: Turchi 43015272 p1 and 43015710 p1 (Greek letters), 43015335 p1 (Greek lists), 43017426 p3 (clear Italian, a village-name list).
- 2 Dec, pass 2 (Turchi ~2,670 and Milan ~2,670 images then on disk): Turchi 60 more and Milan 40 more by run-rank. **No cipher.** Many Turchi units share the same page images (one 1570-72 Venetian document reappears as p005/p021/p040 in about a dozen units; ~15 units repeat the same 3 pages), so rank lists fill with duplicates; dedupe by image id before paging further. Milan 20554956 (1451-1480 letters, pos. 1-300) is clear text with seals. Total viewed across both passes: about 320 pages, 0 candidates. Downloads were still running at about 0.3 images a second a set.
- 2 Dec, pass 3 (dedupe + block test): IIIF image ids are all distinct, but 28% of Turchi files and 16% of Milan files are byte-identical (md5) to another: `winscore.py` dedupes by md5. It scores each page for a concentrated block of sign runs (`win` = best 5 consecutive 22 px bands; `tail` = same in the lower 45%); `sheets2.py` builds sheets from it. On ~3,800 Turchi and ~2,850 Milan images then on disk, top 60 unique pages each viewed. **No cipher.** `win` picks up: Ottoman and Arabic-script pages (several with tughra; 43019088 p1, 13 Apr 1590, a ruled register of repeated formula lines with witness seals, opened at full size: Turkish, not cipher), Greek, signature blocks and seals (Milan 20556087 1459 letters, 20556102 1457), modern ruled name lists (Milan 20555121 p4, p6). The feature has not been validated on a known cipher page (the Florence MAP server did not answer from here), so a miss is not a negative. About 440 pages viewed in all, 0 candidates.
- 2 Dec, pass 4 (everything on disk, by reader agents): downloaders stopped; 3,523 Milan and 5,759 Turchi valid images; 3,343 + 2,868 unique unseen pages laid out in scan order, 20 a sheet (`sheets3.py`, `<set>/full/fNNNN.jpg`, `index.tsv`), read by sonnet agents in blocks of ~25 sheets, findings in `<set>/full/findings_*.txt`, every CANDIDATE/UNSURE checked by me at full size. Blocks done so far: Milan f0000-f0027 (none; UNSURE 20554956 p409 = seal and a short upside-down list of names and sums), Turchi f0000-f0023 (none; UNSURE 43015473 p1 = merchant accounts, 43015116 p2 = bleed-through, **43014831 p1 = Italian letter dated 5 Jul 1488 written in Greek letters** ("mio fillo", "Illustrissimo principe"; from the mother of a "soldà"'s son): script transliteration by a Greek scribe, not cipher, worth a note for anyone reading the Venetian-Ottoman Greek letters).

### Pass 4 checks (cont.)
- turchi 43016880 p001 (11 Feb 1544 / docket 1543): full page of cursive pseudo-script with three seals; docket on p002 says Turkish original of a letter from the commander of Clissa, with translation. Not cipher.
- milan 20555160 p066/p111: merchant inventory (goods to Madrid) with marginal monograms and sums. Not cipher.
- Paged so far: Milan sheets f0000-f0083, Turchi f0000-f0047; no candidates. Milan f0084-0111 and Turchi f0048-0071 in progress.
- Paged so far: Milan f0000-f0111, Turchi f0000-f0071; no candidates. UNSUREs opened at full size and closed: turchi 43017837 p001 (Italian, Greek-letter flourishes), 43018332 p001 (Latin notarial), milan 20555283 p020 (1463 letter, monogram), 20555331 p051 (1531 letter, strike-throughs, show-through). Others (narrow strips, show-through) not opened.
- Paged so far: Milan f0000-f0139, Turchi f0000-f0095. Turchi f0095 candidate 43019436 p001 (28 Mar 1599, DT 1097): dense lines of cursive signs with strike-throughs, right-hand-aligned, same hand type as 43016880 p001. p002 of the same unit is a Greek heading plus arithmetic exercises (multiplication, 12 x ...), so the unit is Greek/Levantine; p001 reads as an Arabic-script (Ottoman) draft, not a cipher, but nobody who reads Ottoman has looked. Leave in UNSURE, not in candidates.json.
- Paged so far: Milan f0000-f0167 (all), Turchi f0000-f0119; Turchi f0120-0143 running. No candidates.
- turchi 43019877 p001 (21 Jul 1617, DT 1210): Ottoman Turkish letter (Arabic script) from "Mehmet Chiaus et altri mercanti" at Galata, per the docket on p002 (asking for reimbursement of damages to merchants' goods), with a signature roster and a rotated block of dense numeral-like glyphs. The block reads as Ottoman siyaqat numerals (accounts), the same glyph type as 43019436 p001. Probably not cipher; no Ottoman reader has checked. Not in candidates.json.
- Milan UNSUREs from f0140-0167 (flourish lines under letters in 20556660, marginal sums 20556681 p024, tally ticks 20556684 p032) judged chancery formulas/tallies from sheets only; not opened.

## Result (2 Dec 2026)
All downloaded images paged by reader agents on scan-order contact sheets: Milan f0000-f0167 (3,523 images), Turchi f0000-f0143 (5,759). No cipher found; candidates.json stays empty. Not paged: ~4,100 Milan and ~1,800 Turchi images never downloaded, the Genoa Segreto set (resolver crashed), registers. Reader agents were fast (about 1 minute per 24-28 sheets) and were not spot-checked on their "none" sheets, so a negative here is weak evidence. Two Ottoman pages with siyaqat-like numeral blocks (43019436 p001, 43019877 p001) have no Ottoman reader's opinion.
