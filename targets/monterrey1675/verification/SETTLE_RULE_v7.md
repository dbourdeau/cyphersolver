# Rule for settling the 31 Jul 1675 reader differences (written 2026-12-20T20:39:25Z, before any place is looked at)

1. The list of places is the 44 differences between reader X (pivot) and reader L in the order of the cipher, as produced
   by settle_list_v7.py (mechanical diff of the two token streams; the struck block on f. 70r is excluded as before).
2. Each place is looked at on a crop of the original JPEG (no enhancement other than enlargement) by the lead agent, who
   built key v4 and knows key v3. The lead does NOT decode any group, look at either key, or consider which reading
   gives sense: only the shape of the ink is judged, against the same writer's unambiguous forms of the same signs
   elsewhere on these pages.
3. A place goes to L only if the ink clearly shows L's form and excludes X's; otherwise X (pivot) stands. A group lost or
   partly hidden at the gutter is '?' (illegible) unless at least the whole group is visible.
4. Decisions are written to decisions_v7.tsv (place, X, L, decision, reason) and frozen with the settled text before any
   decode or measurement. The scores of the first run (M5 0.7901, M6 0.7879) are reported beside the new ones. The new
   run (M7 key v3, M8 key v4) is a re-measurement of an already measured passage, not a new held-out test.
