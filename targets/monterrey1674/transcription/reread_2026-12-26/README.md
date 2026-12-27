# The new reading of the cipher pages, 26 December 2026

The old transcriptions had mixed up signs that look alike. The counted pages were read again from the images by two AI agents
who had neither the key nor the text and were not told which reading was wanted. The older transcriptions are kept unchanged.

- `F1.tsv`, `F2.tsv`: the two new blind readings of the counted pages (160R, 161L, 161R, 192R, 251R, 252L, 340R, 341L, 343R), mixed with translated control pages (257R, 288R, 289L, 290R, 302R). `V2.tsv`: a third blind reader who listed every g, f, t, 47/97 and 94/99 on eight more translated pages.
- `0505_335R_one_reader.tsv`: the May letter (335R), read from the image with the new sign names by the agent that made key v6, so not blind. After the package was finished the checking agent transcribed the page again before opening this file: 68 of 69 groups the same, and the other (l.9, a y with a bar) has the same value (`corrections.tsv`).
- `merged.tsv`, `disputes.tsv`: the two new readings and the old settled one put together by a rule fixed beforehand
  (`verification/RULE_reread.md`); made by `scripts/merge_reread.py`. `a|b` = left open.
- `corrections.tsv`: the places changed after the merge, each with its reason. Rows marked `rule`: the merge script had settled the place against the rule.
- `<letter>_prepared.tsv`, `repeat_signs.tsv`: the groups that key v6 is counted on; made by `scripts/prepare_keyv6.py`.
- `cut_places.tsv`: groups cut by the binding, and two doubtful signs, one of them settled by the sentence (`scripts/cut_groups.py`).

Page names are image numbers with L or R (left or right half of the image). `~` before a sign means struck out in 1675 and a bar
over the number in 1674. `sh scripts/check_reread.sh` rebuilds everything here and compares it.
