"""Catalogue entries named in George Lasry's list of 30 Dec 2026.
Single-message entries: 'read elsewhere' with his credit line (tools/ww1_sync.py wording), not counted, unless he reads
less than half of the groups (then 'Read in part, less than half', still open). Group entries (several messages): a status
sentence with the count of his readings and a pointer to this folder; they stay open and counted."""
import json, re, sys, collections, datetime
from common import ROOT, HERE
sys.path.insert(0, str(ROOT / 'tools'))
import ww1_sync as W  # noqa: E402

TODAY = datetime.date(2026, 12, 30)
recs = json.loads((HERE / 'assigned.json').read_text(encoding='utf8'))
raw = (ROOT / 'catalogue.json').read_bytes()
data = json.loads(raw.decode('utf-8'))
cat = {str(e['id']): e for e in data['entries']}


def share(f):
    """(read, total) of his reading from the count fields, or None."""
    for k, v in f.items():
        if k.startswith(('Code groups read', 'Groups read', 'Counts', 'Code words read')):
            m = re.search(r'ww1ciphers (?:reads )?(\d+)(?: of (\d+))?', v) or re.search(r'site (\d+)(?:/\d+)?/(\d+)', v) or re.search(r'site (\d+) of (\d+)', v)
            tot = re.search(r'total (\d+)', v)
            if m:
                n = int(m.group(1)); t = int(m.group(2) or (tot.group(1) if tot else 0))
                if t:
                    return n, t
    return None


def line_of(f):
    c = next((f[k] for k in ('Requested credit', 'Requested credit (as on ww1ciphers)', 'Requested credit list', 'Site credit', 'ww1ciphers credit') if k in f), '')
    c = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'\1', c)
    c = re.sub(r'\s*\((?:ww1ciphers|site commit)[^)]*\)', '', c)
    if re.match(r'(first reading )?George Lasry\b', c):
        c = re.sub(r'^(first reading )?George Lasry\s*[—-]?\s*', '', c)
        c = 'Modern decryption by George Lasry, December 2026' + ('; ' + c.split(';', 1)[1].strip() if ';' in c else (': ' + c if c else ''))
    return ' '.join(c.split()).rstrip('.;')


def outcome(line):
    if re.match(r'(contemporary )?clear text', line, re.I):
        return "read elsewhere: a contemporary decryption on record, in George Lasry's WWI Cipher Repository (read from existing decipherment)"
    return W.outcome_of(line)


done = collections.Counter()
groups = collections.defaultdict(list)
for x in recs:
    if x['target'] == 'swet1921no560':
        continue                      # credit only (Oranchak), handled in apply_part9_credits.py
    for c, kind in x['cat_kind'].items():
        if kind == 'group' or x['target']:   # several messages, or held by one of our targets: noted, stays as it is
            groups[c].append(x); continue
        e = cat[c]
        if e.get('outcome', '').startswith('read elsewhere'):
            done['already read elsewhere'] += 1; continue
        f = x['fields']; ln = line_of(f); sh = share(f)
        cover = f' ({sh[0]} of {sh[1]} groups)' if sh else ''
        status = f'{ln}{cover}, first on The WWI Cipher Repository in December 2026 ({x["ww1"]}; George Lasry\'s list of 30 Dec 2026, research/ww1ciphers_lasry_2026-12-30).'
        if not W.STOCK.match(e.get('status') or ''):
            status += ' Earlier: ' + e['status']
        e.setdefault('links', [])
        if not any(l.get('href') == x['ww1'] for l in e['links']):
            e['links'].append({'label': 'WWI Cipher Repository (George Lasry, list of 30 Dec 2026)', 'href': x['ww1']})
        if sh and sh[0] / sh[1] < 0.5 and not re.match(r'(contemporary )?clear text', ln, re.I):
            e['status'] = f'Read in part, less than half: {status} The rest is open.'
            done['partial, stays open'] += 1
        else:
            e['counted'], e['outcome'], e['status'] = False, outcome(ln), status
            add = (f"Read on George Lasry's WWI Cipher Repository (his list of 30 Dec 2026). Not counted; the reading is his, "
                   "or the named solver's, and is linked, not copied.")
            e['note'] = f"{e['note'].rstrip()} {add}" if e.get('note') else add
            done['read elsewhere'] += 1

for c, xs in groups.items():
    e = cat[c]
    mark = 'George Lasry\'s list of 30 Dec 2026'
    if mark in (e.get('status') or ''):
        continue
    urls = ', '.join(x['ww1'] for x in xs[:6]) + (' ...' if len(xs) > 6 else '')
    e['status'] = (e.get('status') or '').rstrip() + (
        f' {len(xs)} message(s) of this entry are read, in whole or in part, on The WWI Cipher Repository ({mark}; '
        f'list and credits in research/ww1ciphers_lasry_2026-12-30/by_catalogue.md): {urls}.')
    done['group entries noted'] += 1

text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
(ROOT / 'catalogue.json').write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw[:200] else text).encode('utf-8'))

md = ['# Messages of George Lasry\'s list of 30 Dec 2026, by catalogue entry', '']
for c, xs in sorted(groups.items(), key=lambda kv: int(kv[0])):
    md += [f'## {c}: {cat[c]["title"]}', '']
    md += [f'- [{x["title"]}]({x["ww1"]}). {line_of(x["fields"])}' for x in xs] + ['']
(HERE / 'by_catalogue.md').write_text('\n'.join(md), encoding='utf8', newline='\n')
print(dict(done))
