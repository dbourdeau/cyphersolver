"""Write the verdicts of both passes into research/leads.json.

    python research/vetting_2026-12-27_oldest/scripts/apply.py

Reads second_pass.json and open_pending.json beside this folder. "open" and closing verdicts get a vetting block; an unvetted lead gets a
dated line in prior_art saying what is still missing. Then: python docs/_check_catalogue.py --promote <ids printed at the end>.
"""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
LEADS = ROOT / 'research' / 'leads.json'
rd = lambda p: json.loads(p.read_text(encoding='utf-8'))
raw = LEADS.read_text(encoding='utf-8'); D = json.loads(raw); L = {e['id']: e for e in D['leads']}
P = rd(HERE / 'second_pass.json'); opens = []
for k, b in rd(HERE / 'open_pending.json').items():
    if int(k) in L:
        L[int(k)]['vetting'] = b; opens.append(int(k))
for k, r in P.items():
    e = L.get(int(k))
    if not e: continue
    e.update(r.get('lead_corrections', {}))
    if r['verdict'] == 'unvetted':
        note = f" Vetting 27 Dec 2026, not settled: {r['why']} Still to check: {r['missing']}"
        if 'Vetting 27 Dec 2026' not in e['prior_art']: e['prior_art'] = e['prior_art'].rstrip() + note
        continue
    e['vetting'] = r['block']
    if r['verdict'] == 'open':
        opens.append(int(k))
        if r['block']['seen']['kind'] == 'not online': e['access'] = 'archive'
for i in opens:                       # _repositories.guess() takes the Dukes' palace in Vilnius for Duke University
    if i in (12823, 12869): L[i]['repository'] = 'unidentified'
LEADS.write_text(json.dumps(D, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('open:', *sorted(opens))
