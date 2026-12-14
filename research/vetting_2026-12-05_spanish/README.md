# Vetting, dbourdeau (2026-12-05)

Run for dbourdeau by a Claude Code subagent (Claude Opus 5.5, batch "spanish"), following `research/VET.md`. Leads:
4016-4020 (Brice Dudout, issues #1193/#1215, `research/dudout_leads_2026-12-05_issues1193_1215/`), 3981-3983 (re-issued
from lead 2253, `research/dudout_leads_2026-11-04/`), 3988, 3989, 3992 (`research/dudout_existing_2026-12-04/`).
`vetting.json` passes `python research/vet.py --check`. Result: 1 open, 3 read, 2 partly read, 2 duplicate, 3 unvetted.

Open issues and PRs: the GitHub search (public API, no `gh` on this machine) found nothing open on any of the eleven ids.
Issue #1215 (open) is the finder's own report for 4016-4019; it describes the letters and does not read any of them,
so it was not treated as work in progress.

## Leads

- **4016 Philip III to Osuna, 1617-19: read.** Image 18 (the duplicate of 16 Nov 1617) has the decipherment in its margin.
  The copy-book (images 96-97) gives a "Descifrado" for 16 Nov 1617, 11 Apr 1618 and the system-B letter. The copy-book
  dates that letter **21 Dec 1619**, which answers the lead's "1618 or 1619".
- **4017 Peñaranda to Infantado, Dec 1649: read.** Each of the three cipher letters (images 2-3, 9-18, 26-31) is followed
  by a clear text of the time (images 4, 19-25, 32-34). K2 of `targets/albornoz1648`.
- **4018 Grana to Infantado, Madrid 9 Apr 1650: open.** About 40 lines of numbers 2-99 with three-digit codes, on images
  2-3. All 31 images were viewed: the only decipherment in the unit belongs to the 28 Apr letter, and image 1 has an
  endorsement summary, not a decipherment. That pair is in the same unit and is key material. Images are 1247 px wide,
  the most PARES serves for this unit (zoom 20 and 40 return thumbnails). Every numeral is legible at that size.
- **4019 Ronquillo to Balbases, 1675: unvetted.** The Hamburg letter (3528993 images 10-13) has its decipherment beside the
  cipher. Brussels 25 Mar 1675 (3688100 images 63-64) has a short gloss and a bare page. Before a verdict the lead needs:
  a list of the letters with no gloss, by image; the unseen 300+ images; and an answer on printed editions. It should
  then be split.
- **3981 Constable of Castile: duplicate** of `targets/condestable1675` (in progress, opened on this lead).
- **3982 Monterrey 1675: duplicate** of `targets/monterrey1675` (in progress, read in part, opened on this lead).
- **3983 Borja to Villahermosa: unvetted.** bnedigital.bne.es returns 403 to scripts, so it needs Chrome. No target exists
  for this system.
- **3989 Philip IV to Caracena, 1664: read.** The decipherments of the time are 81/35 and 81/37 (images 26-27, 30).
- **3992 AGS Guerra y Marina 46: partly read.** Figueroa's letters have their decipherments in the bundle (image 190 seen).
  The Gonzaga copy (images 206-209) has none and should come back as its own lead after a search of AGS Estado (Milán).
- **3988 Mancini, Barb. lat. 9848-9849: partly read.** A decifrato was seen (9848 f. 27r), and the series is paired. The
  second letters and postscripts on 9849 ff. 70r, 91r, 147r and 149r are not yet matched by date: a lead for later.
- **4020 Khevenhüller 1623, Innsbruck: unvetted.** Archive only. The finder's scans are private, so the leaf was not seen.

## Routes

- PARES: worked with curl, a cookie jar, the `catalogo/show/<id>` page first, then
  `ViewImage.do?accion=42&txt_descarga=1&...&txt_zoom=10`, one image every 3 s. There were no 429s. Image 35 of 3939341
  came back empty.
- DigiVatLib IIIF (`digi.vatlib.it/iiifimage/.../full/1600,/0/default.jpg`): worked.
- BNE Digital: 403 to curl. Needs Chrome.
- Cryptiana `GL.htm`, `spanish4.htm` and `crypto.htm`, and archive.org full text: worked.

Images were kept in the session scratch directory, never in the repository.

## Left to do

- 3983 in Chrome.
- 4019: list the letters and split the lead.
- 4020: get a scan.
- Re-issue the Gonzaga copy (3992) and the unmatched Mancini pieces (3988) as their own leads.
