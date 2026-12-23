"""Merge the lanes' ready.json into research/leads.json and list the ids for `_check_catalogue.py --promote`.
Usage: PYTHONUTF8=1 python research/hunt_2026-12-22/merge.py [--write]     (without --write: dry run)"""
import json, glob, os, sys, copy
sys.path.insert(0, 'docs')
import _check_catalogue as C
H = 'research/hunt_2026-12-22/'
WRITE = '--write' in sys.argv
ld, leads = C.load(C.LEADS, 'leads'); cat, entries = C.load(C.CAT, 'entries')
new = max(int(e['id']) for e in leads + entries) + 1
by = {l['id']: l for l in leads}; incat = {e['id'] for e in entries}
excl = {(a, b) for a, b, _ in json.load(open(H + 'merge_exclude.json', encoding='utf8'))}
sim = list(entries); ids, bad, skipped = [], [], []
for f in sorted(glob.glob(H + '*/ready.json')):
    lane = os.path.basename(os.path.dirname(f))
    for rec in json.load(open(f, encoding='utf8')):
        if (lane, rec['title']) in excl: skipped.append((lane, rec['title'][:70], 'merge_exclude.json')); continue
        e = copy.deepcopy(rec); lid = e.pop('lead_id', None); split = e.get('split_from')
        if lid in incat: skipped.append((lane, lid, 'already in the catalogue')); continue
        if lid is not None and lid not in by and not split: skipped.append((lane, lid, 'lead gone')); continue
        if lid in by and not split:
            base = dict(by[lid]); base.update(e); e = base; e['id'] = lid
        else:
            e = {'id': new, **{k: v for k, v in e.items() if k != 'id'}}; new += 1
        e['counted'] = True; e['hunt_lane'] = lane
        rest = [l for l in leads if l['id'] not in (e['id'], split)]
        p = C.vetting_problems(e) + C.collisions(e, sim)
        if p: bad.append((lane, e['id'], e['title'][:90], p)); continue
        sim.append(e); ids.append(e['id'])
        if e['id'] in by: leads[leads.index(by[e['id']])] = e
        else: leads.append(e)
for b in bad: print(*b, sep=' | ')
for s in skipped: print('skipped', *s)
print(f'{len(ids)} pass the gate, {len(bad)} refused, {len(skipped)} skipped')
if WRITE:
    leads.sort(key=lambda x: x['id']); C.save(C.LEADS, ld)
    json.dump(ids, open(H + 'promoted_ids.json', 'w'))
