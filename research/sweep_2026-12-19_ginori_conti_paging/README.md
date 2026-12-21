# Ginori Conti 29 visual paging (BNCF), 19 Dec 2026

Page-by-page look for cipher passages not yet in the leads or the catalogue, in BNCF Ginori Conti 29 (Teca, curl route,
825-1,160 px images). Brief: `BRIEF.md`; running log and resume point: `log.md`.

- Units: 111 Teca volumes, 6,330 images (`units.json`, from the 521 Manus records in `manus_gc.json`); paging order in
  `order.json` (shelfmark order, the 14 units already known to carry cipher deferred to the end).
- Pass 1 (19 Dec): 54 units, about 3,040 images, 29.1 to 29.67 c. 24r, every contact sheet seen and suspects opened at full
  size. **No cipher found.** Suspects ruled out: 29.17 c. 50r (signature mark), 29.54 cc. 18r and 25r (Latin title
  abbreviations), 29.63.1 cc. 234r and 239r (plain lists), mirror show-through on 29.46, 29.49, 29.63.1.
- Pass 2 (19 Dec): the 14 deferred known-cipher units (idx 97-110 plus 29.107 at idx 74 not yet) and idx 53-60 (29.67 to 29.74),
  about 1,150 images. **19 new rows in `candidates.json`**: 7 open (Antonio da Colle 1491 x2, Martelli 1496 x3, Alamanni 1492,
  and a Salzburg 1490 subscription, 29.68 c. 90r) and 12 partly_read (glossed letters: Lorenzo to Michelozzi 1483-84 and 1489-90 x6, Ugolini 1485,
  Martelli c. 54r, Ridolfi 1507). Not yet merged: run `research/archive_sweep_2026-10/merge.py --write`.
- Not yet paged in pass 2: 29.107 (idx 74, c. 10r known) and idx 61-96 (about 2,340 images). Resume at `order.json` index 61.
- Images and sheets stay in scratch (not committed). Scripts: `enum.py`, `units.py`, `dl.py`/`dl2.py`, `sheets*.py`.

## Pass 2 and merge (19 Dec 2026)
- Paged the 13 deferred known-cipher units and 29.67-29.74 (about 1,150 images). 19 rows; merged as leads 11348-11366.
- Spot-checked at full size: cc. 41r, 44r, 49r, 60r, 64r of 29.91.d/e and 29.104 c. 12r. c. 64r has the plaintext of its
  cipher block written below in a second hand, so lead 11353 is `read`; it is recorded as a held key source for the Martelli
  sign set on 11350 and 11352 (and catalogue 11297).
- **Promoted 5:** 11348, 11349 (da Colle 1491), 11350, 11352 (Martelli 1496), 11355 (Alamanni, Naples 1492).
- 12 `partly_read` leads (interlinear glosses; Lorenzo's letters to Michelozzi probably in *Lettere* XVI, not checked) stay leads.
  11366 (29.68 c. 90r, Salzburg 1490 subscription) is unvetted: may be mirror writing, not shown to be cipher.
- Still unpaged: order.json idx 61-96 (29.75.a on, about 2,340 images) and 29.107.

## Pass 3 (19 Dec 2026): collection closed
- Paged order.json idx 61-96 and 29.107/107bis (about 2,063 images). One new cipher volume: 29.83 ('Aloisius' to
  Michelozzi, Rome 1484-86), six leaves (cc. 22r, 23r, 24r, 26r, 29r, 33r) with interlinear glosses: merged as `partly_read`
  leads 11367-11372, not promoted. One sign family; the glosses give cribs for a joint solve.
- All 111 units are now paged (idx 97-110 were the deferred known-cipher units, done in pass 2). Nothing left to sweep here.
