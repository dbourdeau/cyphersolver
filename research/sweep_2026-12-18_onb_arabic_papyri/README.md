# Vienna Arabic papyri, image screen (18 Dec 2026)

Every Arabic papyrus and paper document of the Austrian National Library's Papyrussammlung that has images online,
screened by eye for ciphertext of the kind of PERF 844 (P.Vindob. A. P. 11016, a 9th-century letter in an invented sign
set, the one cipher this collection is known to hold). Plan: `research/arabic_next_2026-12-18` (Tier 1, item 2).

**Result: 6,131 papyri screened, no new ciphertext.** One low lead kept (A. P. 06736, lead 11300). PERF 844 itself was
on sheet b04_051 and was picked out by the screen, so the method catches the target class.

## Route

- Records: ONB Alma SRU, `https://obv-at-oenb.alma.exlibrisgroup.com/view/sru/43ACC_ONB?version=1.2&operation=searchRetrieve&query=...`
  (MARCXML; capped at 10,000 per query). Queries: `"A.P."` (first 10,000), `"Mellon-Projekt"` split by cataloguing year
  2012-2026, `"A. Ch."`. 21,488 distinct records; kept the Arabic ones (041 = ara, or "A. P." / "A. Ch." shelfmarks)
  with an 856 link `data.onb.ac.at/dtl/<n>`: **6,154**, of which 6,131 had images. Field 520 carries the Mellon-project
  German content description, which explains most odd-looking pages.
- Images: `https://api.onb.ac.at/iiif/presentation/v3/manifest/DTL_<n>`, then `<service>/full/900,/0/default.jpg` for
  the first two canvases. The host drops idle keep-alive connections ("connection reset"); retrying at once on a fresh
  connection works (`Connection: close` and a browser User-Agent help). Two workers, about 33 papyri a minute together.
  Some records link a Church Slavonic manuscript page with a colour guide as their second image (mislink at ONB).
- Scripts: `harvest.py` (SRU), `screen_text.py` (catalogue-text filter), `fetch_images.py` (IIIF, sharded),
  `sheets.py` (contact sheets of 6 papyri, recto and verso). Images, sheets and raw records are git-ignored.
- Screening: `SCREEN_BRIEF.md`; Sonnet agents, at most two at a time, one JSONL line per sheet (`screen/A*.jsonl`),
  flags A (cipher), K (key), B (charakteres/magic); every A or unexplained flag fetched at 1800 px and checked in four
  orientations; every A re-checked by the main session. Per-batch results: `screen/RESULTS.md`.

## Catalogue-text filter (before images)

A. P. 11016 "Brief in Geheimschrift" (PERF 844, known); A. P. 01256 Arabic and Hebrew alphabet exercise; A. P. 10024
Arabic-inspired magic script with a demon drawing. Nothing else in 520/500 fields named secret writing.

## What the false alarms were

Greek-numeral accounts and tax registers (by far the most), Coptic and Greek texts (often photographed upside down),
the large loose hand of a letter's address side, pen trials, protocols, kufic exercises, and amulets: ring-letters
(Brillenbuchstaben), hexagrams, magic squares, scorpion charms, and lists of magical names in Greek/Coptic capitals
and charakteres after an Arabic prayer (A. Ch. 16088, whose prayer ends "وهذه الأسماء"). A. P. 11171 (1st c. AH)
looks like Pahlavi cursive catalogued as Arabic (not checked by a specialist).

## Kept

| Lead | Shelfmark | Date | What | Verdict |
|---|---|---|---|---|
| 11300 | P.Vindob. A. P. 06736 | 2nd-3rd c. AH | about 11 lines of letters written one by one, mostly Arabic forms, some Greek- or foreign-looking; catalogue "magischer Text (?)"; max image 829x989 px | low lead, most likely magic (letter test 19 Dec, below) |

## Limits

- Only the first two canvases of each record were screened at 900 px; a short sign group in a small hand could be missed
  (the Geniza follow-up showed sheet screens miss short passages inside letters).
- Records without images (about 70% of the 21,488 harvested) were covered only by the catalogue-text filter.
- Greek, Coptic and Hebrew papyri of the collection were not screened.

## A. P. 06736: letter test (19 Dec 2026)

The recto was read again at twice the size, contrast stretched (the largest ONB image is 829 x 989 px). The lines are
single, unjoined Arabic letters and short ligatures (ط ر ز ا س; ها د), Arabic-style numeral signs, a sign shaped like a
4, and one line where Greek or Coptic capitals run as a word (roughly ϨΛΟΥΝΝ...) beside Arabic letters. Lone letters,
numeral signs and Greek voces magicae together are the make-up of Egyptian Arabic amulets of the 2nd-4th c. AH; a
substitution cipher would not change script inside a line. **Verdict: magic, not cipher.** The lead stays in leads.json
for the record, but it should not be vetted further unless a better image shows a repeating sign set.

