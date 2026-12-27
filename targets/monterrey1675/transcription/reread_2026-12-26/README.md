# The new reading of the cipher pages, 26 December 2026

The old transcriptions had mixed up signs that look alike. The counted pages were read again from the images by two AI agents
who had neither the key nor the text and were not told which reading was wanted. The older transcriptions are kept unchanged.

- `N1.tsv`, `N2.tsv`: the two new blind readings of the counted pages (Mss/2408 151R, 152L, 152R; Mss/2410 235R, 236L, 259R, 260L). `V1.tsv`: a third blind reader who counted the bars of the crosses and named a few look-alike letter codes on translated pages.
- `merged.tsv`, `disputes.tsv`: the two new readings and the old settled one put together by a rule fixed beforehand
  (`verification/RULE_reread.md`); made by `scripts/merge_reread.py`. `a|b` = left open.
- `corrections.tsv`: the places changed after the merge, each with its reason. Rows marked `rule`: the merge script had settled the place against the rule.
- `<letter>_prepared.tsv`, `repeat_signs.tsv`: the groups that key v6 is counted on; made by `scripts/prepare_keyv6.py`.
- `cut_places.tsv`: groups cut by the binding, and five doubtful signs that the sentence settles (`scripts/cut_groups.py`).

Page names are image numbers with L or R (left or right half of the image). `~` before a sign means struck out in 1675 and a bar
over the number in 1674. `sh scripts/check_reread.sh` rebuilds everything here and compares it.
