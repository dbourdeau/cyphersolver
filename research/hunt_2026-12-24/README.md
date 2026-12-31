# Archive hunt, 24 Dec 2026

Fourth hunt, 24-25 Dec 2026, stopped before it was finished. **18 entries promoted** on 30 Dec 2026: 10 seen on a scan and 8 not online,
entered from an edition's or archive's description. Each promoted record had a second reader (`<lane>/verified.json`) and a duplicate
search against the catalogue of 30 Dec (`final_checks.py`; the stored DECODE dumps were not in that checkout). Rules: `BRIEF.md`, `VERIFY.md`.

| Lane | Promoted | Scan | Not online | Catalogue ids |
|---|---|---|---|---|
| [mpr2](mpr2/README.md) | 1 | 1 | 0 | 13146 |
| [pilsudski](pilsudski/README.md) | 1 | 1 | 0 | 13147 |
| [print3](print3/README.md) | 5 | 2 | 3 | 13148-13152 |
| [print4](print4/README.md) | 1 | 0 | 1 | 13153 |
| [print5](print5/README.md) | 2 | 2 | 0 | 13154-13155 |
| [print6](print6/README.md) | 2 | 0 | 2 | 13156-13157 |
| [print7](print7/README.md) | 1 | 0 | 1 | 13158 |
| [wbh_w1](wbh_w1/README.md) | 5 | 5 | 0 | 13159-13163 |

Not merged: lane `cehm6` (4 records of Manuel Garza Aldape, 1913, no second reader yet) and lane `avr3` (2 records, to be left out).
Those lanes and the ones with nothing promoted are on the branch `hunt1000c`, not here.

## Notes on existing entries

- `mpr2/attach.json`, one dictionary for 11702, 11735-11744 and 12001: overtaken. All twelve were read on 25 Dec 2026 with the printed *Diccionario Cryptographico*
  (Lisbon, 1890) and removed from the catalogue: `targets/rocha1916`, `targets/palma1916`, `targets/fazenda1917`. The book is one, as the lane found; each office numbered its pages its own way.
  The conjectures in `mpr2/messages.json` are replaced by those readings.
- `mpr2/attach.json`, 11657: both clear records were opened again on 30 Dec 2026 and the probable text is now noted on the entry, which stays listed because the telegram has not been seen.
- `wbh_w1/attach.json`: not applied.
