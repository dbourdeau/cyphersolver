"""Run before merge.py --write: note this hunt's attachments (messages in a system the catalogue already has) and cribs on the existing
entries, and write merge_exclude.json. Outcomes of existing entries are not changed. Safe to run twice.
Usage: PYTHONUTF8=1 python research/hunt_2026-12-23/prepare.py [--write]"""
import json, glob, os, re, sys, collections
sys.path.insert(0, 'docs')
import _check_catalogue as C
H = 'research/hunt_2026-12-23/'; WRITE = '--write' in sys.argv
cat, entries = C.load(C.CAT, 'entries'); by = {e['id']: e for e in entries}
TAG = 'Hunt of 23 Dec 2026'
read = lambda f: json.load(open(f, encoding='utf8'))
def cut(t, n):
    t = ' '.join(str(t or '').split())
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:') + ' ...'
notes = collections.defaultdict(list); missing = []
for f in sorted(glob.glob(H + '*/attach.json')):
    lane = os.path.basename(os.path.dirname(f))
    for a in read(f):
        i = a.get('catalogue_id', a.get('id'))
        name = cut(a.get('title') or a.get('system'), 150); n = len(a.get('messages') or [])
        text = name + (f" ({cut(a['shelfmark'], 90)})" if a.get('shelfmark') else '') + (f' ({n} message{"s" * (n != 1)})' if n else '')
        for x in i if isinstance(i, list) else [i]:
            if x in by: notes[x, 'folio_note', lane, 'attach.json'].append(text)
            else: missing.append((lane, x or a.get('target'), name))
for f in sorted(glob.glob(H + '*/cribs.json')):
    lane = os.path.basename(os.path.dirname(f))
    for c in read(f):
        x = c['catalogue_id']; text = f"page {c['page']}: {cut(c['why'], 220)}"
        if x in by: notes[x, 'status', lane, 'cribs.json'].append(text)
        else: missing.append((lane, x, cut(c['why'], 80)))
for (i, field, lane, src), v in sorted(notes.items()):
    head = f"{TAG}, {'related pieces found' if field == 'folio_note' else 'outside plaintext found, reading not entered'} ({H}{lane}/{src}): "
    old = by[i].get(field) or ''
    if head in old: continue
    by[i][field] = (old.rstrip() + ' ' + head + '; '.join(t.rstrip('.') for t in v) + '.').strip()
    print(i, field, lane, len(v))
# 1468: one telegram proved to have its own table and is a new entry (cehm5)
e = by[1468]; s = e['shelfmark']
if '2.41.23-41, ' in s or '2.41.23-41;' in s:
    e['shelfmark'] = s.replace('2.41.22-41, 2.41.23-41;', '2.41.22-41;')
    assert e['shelfmark'] != s
    e['status'] += f" {TAG}: 2.41.23-41 uses its own table and is now a separate entry."
    print('1468: 2.41.23-41 taken out')
print(len(notes), 'notes;', len(missing), 'not in the catalogue (left in the lane files):')
for m in missing: print('  ', *m)
if WRITE:
    C.save(C.CAT, cat); json.dump([], open(H + 'merge_exclude.json', 'w', encoding='utf8', newline='\n'))
