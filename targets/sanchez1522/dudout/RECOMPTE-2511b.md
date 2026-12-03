# R9614 recount, before and after the second sign plate of 25 Nov 2026 (2511b, `oo` / `OO`)

Counter: `scripts/count_reading.py`, unchanged. Before = `R9614_reading.txt` with `sanchez1522-planche-2511.patch` applied.
After = the same file with `sanchez1522-planche-2511b.patch` applied on top.

Corrected on 3 Dec 2026 after the review of PR #989 (owner rule #917, as in `RECOMPTE-2511.md`): 12 of the 22 places
were looked at by the AI agent alone (`sign_check_2511b/places.tsv`); words resting on them are probable. The 25 Nov
figure (845 sure, 67.4 %) is withdrawn.

| | words | sure | probable | probable† | restored | unresolved | sure / words (README rule) | (sure + probable) / words |
|---|---|---|---|---|---|---|---|---|
| main (ea8775f5dc) | 1,258 | 785 | 187 | 131 | 0 | 155 | 62.4 % | 77.3 % |
| after plate 2511 | 1,256 | 789 | 259 | 53 | 0 | 155 | 62.8 % | 83.4 % |
| after plate 2511b | 1,254 | **789** | **269** | 45 | 0 | **151** | **62.9 %** | **84.4 %** |

- 22 lines change; 14 words change status or reading, 8 unresolved words only change their raw spelling.
- probable† -> probable: *tregua* ×6, *entregar*, *gascones* (209v.24, an agent-only place, so probable, not sure).
  Unresolved -> sure: *gana* (208v.12, seen by Brice, q01); unresolved -> probable: *postigo*, *Pregay* (a proper name,
  so taken from the sense and kept probable).
- Two merges (two words fewer): "al <dvnas>" -> *algunas* (sure; code al + g v n a s, split over 208r.15-16; the g seen by
  Brice, q04) and "en {danyo}" -> {*enganyo*} = *engaño* (208v.27, probable: its OO was seen by Brice, q11, but its y is an
  agent-only place of plate 2511). The sure word "en" goes into it.
- One wrong sure word corrected: 210r.26 *de* -> *ge* ("yo ge los dixe"; R9613 "yo ge les"; seen by Brice, q03).
- Sure: 789 + 1 (*gana*) - 1 ("en" merged into the probable *enganyo*) = 789.

Per page (after): 208r 142 S / 235 (60.4 %), 208v 164 / 250 (65.6 %), 209r 138 / 215 (64.2 %), 209v 140 / 246 (56.9 %),
210r 162 / 245 (66.1 %), 210v 43 / 63 (68.3 %).

External check (not used to read any word), `scripts/cmp9613.py`: sure words aligned equal with R9613's decipherment
680/789 = 86.2 % -> 682/789 = 86.4 % (equal or near 88.7 % -> 89.1 %).

**Status: still "read in part".** The read bar (95 % of words read by sense) is not reached on any measure.
