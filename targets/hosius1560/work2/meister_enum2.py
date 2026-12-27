"""Follow-up to meister_enum.py: the coverage gain could come only from repeated pairs (a concentrated pair
distribution), which shuffling destroys. Statistic here: Meister coverage minus the best coverage by ANY 21 (42) cells
(top pair types); real versus 200 shuffles; and the 'any cells' statistic alone, to show the effect of concentration."""
import random, json, time, os, collections
from common import runs, shuffle_runs, HERE
from meister_enum import pairs_of, best_cover
rows = []
for view, null, orient, pc in [('groups',0,'tu',2),('groups',0,'ut',1),('nom',3,'ut',2),('groups',0,'ut',2),('groups',6,'tu',2),('nom',0,'ut',1)]:
    R = runs(view)
    def stat(R):
        P = pairs_of(R, null); m = best_cover(P, orient, pc)[0]
        top = sum(v for _, v in collections.Counter(P).most_common(21 * pc))
        return m, top, m - top
    real = stat(R); ctrl = [stat(shuffle_runs(R, random.Random(s))) for s in range(200)]
    row = dict(view=view, null=null, orient=orient, cols_per_group=pc, real_meister=real[0], real_anycells=real[1],
               p_anycells=sum(c[1] >= real[1] for c in ctrl) / 200, real_diff=real[2],
               ctrl_diff_median=sorted(c[2] for c in ctrl)[100], p_diff=sum(c[2] >= real[2] for c in ctrl) / 200)
    rows.append(row); print(row, flush=True)
json.dump(rows, open(os.path.join(HERE, 'out', 'meister_enum2.json'), 'w'), indent=1)
with open(os.path.join(HERE, 'WORKLOG_swarm.md'), 'a', encoding='utf-8') as f:
    f.write(f"- {time.strftime('%Y-%m-%d %H:%M')} meister_enum2: Meister coverage relative to best-any-cells coverage for the 6 lowest-p configs: "
            + '; '.join(f"{r['view']}/null{r['null']}/{r['orient']}/{r['cols_per_group']}col p_anycells={r['p_anycells']} p_diff={r['p_diff']}" for r in rows) + "\n")
