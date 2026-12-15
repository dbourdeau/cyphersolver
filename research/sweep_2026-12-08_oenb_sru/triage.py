"""Merge hits.jsonl by record id and print one line per manuscript/papyrus record for reading.

python triage.py hits.jsonl > triage.tsv
Columns: id, terms, digitised (DTL id or -), date, shelfmark, title | notes (500/520 trimmed), collection.
"""
import sys, json, re

recs = {}
for line in open(sys.argv[1], encoding='utf-8'):
    h = json.loads(line)
    d = h['rec']
    rid = (d.get('009') or d.get('001') or ['?'])[0]
    r = recs.setdefault(rid, {'terms': set(), 'd': d})
    r['terms'].add(h['term'])


def sub(fields, code):
    out = []
    for f in fields:
        for part in f.split(' | '):
            if part.startswith(code + ':'):
                out.append(part[len(code) + 1:])
    return out


print('\t'.join(['id', 'terms', 'dtl', 'date', 'shelf', 'title_notes', 'coll']))
for rid, r in sorted(recs.items()):
    d = r['d']
    dtl = '-'
    for f in d.get('856', []):
        m = re.search(r'dtl/(\d+)', f)
        if m:
            dtl = m.group(1)
    date = '; '.join(sub(d.get('264', []), 'c'))[:40]
    shelf = '; '.join(sub(d.get('506', []), 'a') + [x for x in sub(d.get('974', []), 'a') if 'Inventar' in x])[:60]
    title = ' '.join(sub(d.get('245', []), 'a') + sub(d.get('245', []), 'b'))
    notes = ' // '.join(sub(d.get('520', []), 'a') + sub(d.get('500', []), 'a') + sub(d.get('300', []), 'a'))
    tn = (title + ' || ' + notes).replace('\t', ' ').replace('\n', ' ')[:600]
    coll = ','.join(sub(d.get('980', []), 'a'))
    print('\t'.join([rid, ','.join(sorted(r['terms'])), dtl, date, shelf, tn, coll]))
