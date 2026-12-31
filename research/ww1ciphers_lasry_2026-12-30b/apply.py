"""George Lasry's second file of 30 Dec 2026 (decryptions.md, 122 messages read on ww1ciphers).

Catalogue: each message is matched to an entry by its ww1ciphers /message/<slug> link, not by the ids the file
names (for 8556 and 9391 it names entries that are other messages on the same frame). A single-message entry
becomes 'read elsewhere' with his credit line (tools/ww1_sync.py wording), not counted, unless he reads less than
half of the groups (then 'Read in part, less than half', still open). Family entries get a status sentence.
Leads: the two leads that hold one of his messages get a note. Writes messages.md, the table of all 122."""
import json, re, sys, datetime
from common import ROOT, HERE
sys.path.insert(0, str(ROOT / 'tools'))
import ww1_sync as W  # noqa: E402

MARK = "George Lasry's second file of 30 Dec 2026"
FOLDER = 'research/ww1ciphers_lasry_2026-12-30b'
recs = json.loads((HERE / 'records.json').read_text(encoding='utf8'))
raw = (ROOT / 'catalogue.json').read_bytes()
data = json.loads(raw.decode('utf-8'))
cat = {e['id']: e for e in data['entries']}
by_slug = {}
for e in data['entries']:
    for l in e.get('links', []):
        m = re.search(r'ww1ciphers\.com/message/([\w-]+)', l.get('href') or '')
        if m:
            by_slug.setdefault(m.group(1), set()).add(e['id'])
FAMILY = {'nara-rg59-m316-r46-0182-4-unidentified': 12054, 'nara-rg59-m316-r46-0264-1-unidentified': 12054,
          'nara-rg59-m316-r46-1127-1-unidentified': 12054, 'nara-rg59-m316-r47-0191-3-unidentified': 12060}
CAW = {'caw-wbh-i301-8-648-1-p024': 7079, 'caw-wbh-i301-8-653-6-p073': 6528, 'caw-wbh-i301-8-653-6-p076': 6529,
       'caw-wbh-i301-8-653-6-p079': 6527, 'caw-wbh-i301-8-653-6-p081': 6600, 'caw-wbh-i301-8-653-6-p088': 6530,
       'caw-wbh-i301-8-653-6-p089': 6531}   # these entries link the CAW scan page, not a /message/ page
HELD_HERE = {'nara-rg59-m316-r42-0865-1-unidentified':
             'decrypted here first, 14 Dec 2026, by Craig Vander Galien: targets/swet1921_latin/parallel/376 (a table check, not counted)'}
LEADS = {'cehm-dcxxi-6-624-2': 12918, 'cehm-dli-35-6902-1-0001': 12926}


def slug(x):
    return x['title'].rsplit('— ', 1)[-1].strip()


def credit(f):
    c = f.get('Requested credit', '')
    m = re.search(r'credit line on ww1ciphers: (.*)', c)
    return ' '.join((m.group(1) if m else c).split()).rstrip('.;')


def share(f):
    v = next((v for k, v in f.items() if k.startswith(('Code groups read', 'Groups read', 'Code words read', 'Counts'))), '')
    m = re.search(r'ww1ciphers (\d+) of (\d+)', v)
    return (int(m.group(1)), int(m.group(2))) if m else None


done, rows, family = {}, [], {}
for x in recs:
    s, f = slug(x), x['fields']
    ln, sh = credit(f), share(f)
    cover = f' ({sh[0]} of {sh[1]} groups)' if sh else ''
    ids = sorted(by_slug.get(s, set()) | ({CAW[s]} if s in CAW else set()))
    here = 'catalogue ' + ', '.join(map(str, ids)) if ids else HELD_HERE.get(s) or (f'lead {LEADS[s]}' if s in LEADS else 'not here')
    if s in FAMILY:
        family.setdefault(FAMILY[s], []).append(x)
        here = (here + '; ' if ids else '') + f'family entry {FAMILY[s]}'
    rows.append((x['section'], x['title'], x['ww1'], f.get('Archive', '').split('; scan')[0], ln + cover, here))
    for i in ids:
        e = cat[i]
        if e.get('outcome', '').startswith('read elsewhere') or MARK in (e.get('status') or ''):
            continue
        status = f'{ln}{cover}, first on The WWI Cipher Repository in December 2026 ({x["ww1"]}; {MARK}, {FOLDER}).'
        if not W.STOCK.match(e.get('status') or ''):
            status += ' Earlier: ' + e['status']
        e.setdefault('links', [])
        if not any(l.get('href') == x['ww1'] for l in e['links']):
            e['links'].append({'label': f'WWI Cipher Repository ({MARK})', 'href': x['ww1']})
        if sh and sh[0] / sh[1] < 0.5:
            e['status'] = f'Read in part, less than half: {status} The rest is open.'
            done[i] = 'read in part, stays open'
        else:
            e['counted'], e['outcome'], e['status'] = False, W.outcome_of(ln), status
            add = (f"Read on George Lasry's WWI Cipher Repository ({MARK}). Not counted; the reading is his, "
                   "and is linked, not copied.")
            e['note'] = f"{e['note'].rstrip()} {add}" if e.get('note') else add
            done[i] = 'read elsewhere'

for i, xs in family.items():
    e = cat[i]
    if MARK in (e.get('status') or ''):
        continue
    e['status'] = (e.get('status') or '').rstrip() + (
        f' {len(xs)} message(s) of this entry are read, in whole or in part, on The WWI Cipher Repository ({MARK}; '
        f'{FOLDER}/messages.md): ' + ', '.join(x['ww1'] for x in xs) + '.')
    done[i] = 'family entry noted'

text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
(ROOT / 'catalogue.json').write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw[:200] else text).encode('utf-8'))

lp = ROOT / 'research' / 'leads.json'
lraw = lp.read_bytes(); ldata = json.loads(lraw.decode('utf-8'))
for l in ldata['leads'] if isinstance(ldata, dict) and 'leads' in ldata else []:
    for s, lid in LEADS.items():
        if l.get('id') == lid and MARK not in (l.get('status') or ''):
            x = next(r for r in recs if slug(r) == s)
            ref = re.search(r'(DCXXI|DLI)\.[\d.]+\d', x['fields']['Archive']).group(0)
            l['status'] = (l.get('status') or '').rstrip() + (
                f' {ref} is read on The WWI Cipher Repository ({x["ww1"]}; {credit(x["fields"])}; {MARK}).')
            done[f'lead {lid}'] = 'noted'
ltext = json.dumps(ldata, ensure_ascii=False, indent=1) + '\n'
lp.write_bytes((ltext.replace('\n', '\r\n') if b'\r\n' in lraw[:200] else ltext).encode('utf-8'))

md = [f"# The 122 messages of {MARK}", '',
      'Each message is read on The WWI Cipher Repository; the reading, the transcription and the credit are George Lasry\'s '
      '(or the solver he names) and are linked, not copied. "Here" is what this repository held on 30 Dec 2026, matched by '
      'the message\'s own ww1ciphers link and then by archive reference. His file is `decryptions.md`.', '']
sec = None
for s_, t, u, a, c, h in rows:
    if s_ != sec:
        md += ['', f'## {s_}', '', '| Message | Archive | Credit (his groups read) | Here |', '|---|---|---|---|']; sec = s_
    md.append(f'| [{t}]({u}) | {a} | {c} | {h} |'.replace('\n', ' '))
(HERE / 'messages.md').write_text('\n'.join(md) + '\n', encoding='utf8', newline='\n')
print(done)
print(sum(1 for r in rows if r[5] == 'not here'), 'not here')
