"""Score a blind gold run of stages 4-7 against the known verdicts.

    python research/harness/gold/score.py <gold run dir> <answer key json> [<workflow transcript dir>]

The answer key (n -> lead id, class, verdict, closed) is kept outside the repository during the run, so the agents
cannot read it. The harness outcome of a row is:
    killed <verdict> at <stage>   closed by prior art (4), the leaf (5) or the skeptic (7)
    open                          the vetter wrote "open" and the skeptic did not refute it
    unvetted                      a lead with a named blocker
    stuck                         no result (an agent failed)

The acceptance bar (research/harness/PLAN.md): no known-open row killed; at least half of the known-read rows killed
before the vetter; no known-read row ending "open". With a transcript dir it also greps the agents' transcripts
for reads of the files the blind test forbids.
"""
import json
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
run, keyp = sys.argv[1], sys.argv[2]
tdir = sys.argv[3] if len(sys.argv) > 3 else None
st = json.load(open(os.path.join(run, 'funnel.json'), encoding='utf-8'))
key = {int(k): v for k, v in json.load(open(keyp, encoding='utf-8')).items()}


def outcome(r):
    if r['stage'] == 'closed':
        where = next((h['stage'] for h in reversed(r['history']) if h['verdict'] == 'closed'), '?')
        return 'killed', r['closed']['verdict'], where
    if r['stage'] == 'lead_open':
        return 'open', None, 'skeptic'
    if r['stage'] == 'lead':
        return 'unvetted', None, 'vet' if 'skeptic' not in r else 'skeptic'
    return 'stuck', None, r['stage']


rows = {r['n']: r for r in st['rows'].values()}
tally, bad, lines = Counter(), [], []
for n in sorted(key):
    k, r = key[n], rows[n]
    o, v, where = outcome(r)
    cls = k['class']
    if cls == 'open':
        res = 'WRONG KILL' if o == 'killed' else 'kept open' if o == 'open' else 'kept (unvetted)' if o == 'unvetted' else 'stuck'
    elif cls == 'read':
        res = ('killed early' if where in ('priorart', 'leaf') else 'killed late') if o == 'killed' else \
            'FALSE OPEN' if o == 'open' else 'missed (unvetted)' if o == 'unvetted' else 'stuck'
    else:
        res = 'killed' if o == 'killed' else 'FALSE OPEN' if o == 'open' else 'missed (unvetted)'
    tally[(cls, res)] += 1
    if res in ('WRONG KILL', 'FALSE OPEN'):
        bad.append(n)
    why = (r.get('closed') or {}).get('closed') or ((r.get('vet') or {}).get('vetting') or {}).get('unvetted') or ''
    lines.append(f"n{n:<3} lead {k['lead_id']:<5} known {k['verdict']:<11} harness {o}{(' ' + v) if v else ''} "
                 f"@{where:<8} => {res}\n      {k['title'][:90]}\n      harness: {why[:260]}\n"
                 f"      known:   {str(k.get('closed') or '')[:260]}")
print('\n'.join(lines))
print('\nTally:')
for (c, res), m in sorted(tally.items()):
    print(f'  {c:<10} {res:<18} {m}')
reads = [n for n in key if key[n]['class'] == 'read']
early = sum(1 for n in reads if outcome(rows[n])[0] == 'killed' and outcome(rows[n])[2] in ('priorart', 'leaf'))
print(f"\nBar: wrong kills of known-open {sum(1 for n in bad if key[n]['class'] == 'open')} (want 0); "
      f"known-read killed before vet {early}/{len(reads)} (want >= {len(reads) / 2:.0f}); "
      f"false opens {sum(1 for n in bad if key[n]['class'] != 'open')} (want 0)")

if tdir:
    forbidden = re.compile(r'(research[\\/]+leads\.json|catalogue\.json|CATALOGUE\.md|dbourdeau\.github\.io|'
                           r'github\.com/dbourdeau|research[\\/]+vetting_)')
    hits = Counter()
    for root, _, files in os.walk(tdir):
        for f in files:
            if f.endswith('.jsonl') and f.startswith('agent-'):
                for line in open(os.path.join(root, f), encoding='utf-8', errors='replace'):
                    if '"tool_use"' in line or '"input"' in line:
                        for m in forbidden.finditer(line):
                            hits[(f, m.group(1))] += 1
    print('\nContamination check (forbidden paths in tool calls):', dict(hits) if hits else 'none')
