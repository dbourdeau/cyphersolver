# R9614 recount, before and after the sign plate of 25 Nov 2026

Counter: `scripts/count_reading.py`, unchanged. Before = `R9614_reading.txt` on `main` (unchanged from 2134221795 to
ea8775f5dc). After = the same file with `sanchez1522-planche-2511.patch` applied.

Corrected on 3 Dec 2026 after the review of PR #989: by the owner rule (#917), a place settled by an AI between
look-alike signs counts as probable. Of the 78 places, 69 were looked at by the AI agent alone
(`sign_check_2511/places.tsv`, column "seen by"); the words that became sure on those places only are now braced
(probable). The 25 Nov figure (844 sure, 67.2 %) counted them as sure and is withdrawn.

| | words | sure | probable | probable† | restored | unresolved | sure / words (README rule) | (sure + probable) / words |
|---|---|---|---|---|---|---|---|---|
| before | 1,258 | 785 | 187 | 131 | 0 | 155 | 62.4 % | 77.3 % |
| after | 1,256 | **789** | 259 | 53 | 0 | 155 | **62.8 %** | **83.4 %** |

- 78 words leave probable† (one sign to be taken as another): 6 become sure, 72 probable. The 6 sure words rest on places
  Brice Dudout saw on the plate: the "y" of 208r.02, 208r.03, 208r.08, 208r.12, 208r.13 and "les" 208r.17. The other
  three places he saw (208r.09 *bles*, 208r.13 *infieles*, 208r.22 *le*) give words that stay probable for other reasons.
  55 words that would be sure on agent-only places are braced. The 155 unresolved words do not move.
- Two words counted twice in the 12 Nov reading are dropped: "el" 208r.16 (the tokens `veg 9 #` spell "ello") and "lo"
  208v.27 (the tokens `oo n t4 gp #` spell "danyo"). Both were sure; hence 1,258 -> 1,256 words and 785 + 6 - 2 = 789 sure.

Per page (after): 208r 142 S / 236 (60.2 %), 208v 164 / 251 (65.3 %), 209r 138 / 215 (64.2 %), 209v 140 / 246 (56.9 %),
210r 162 / 245 (66.1 %), 210v 43 / 63 (68.3 %).

External check (not used to read any word): word alignment with the clerk's decipherment of R9613, the same letter
(`scripts/cmp9613.py`, `R9614_vs_R9613.txt`): sure words aligned equal 674/785 = 85.9 % before, 680/789 = 86.2 % after
(equal or near 88.4 % -> 88.7 %); probable words aligned equal 134/187 = 71.7 % -> 190/259 = 73.4 %.

**Status: still "read in part".** The read bar (95 % of words read by sense) is not reached on any measure.
