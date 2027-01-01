"""Measure each 'fuller reading' request under the read bar of README Conventions -> measure.tsv, measure.json.

his_*   : words of his running text; a word with [ ] or an ellipsis is a hole (supplied, corrected or unread).
ours    : a sure word of his text is confirmed when every one of its letters stands, in order and unbroken, in OUR
          mechanical decryption (outcome.texts[].decryption) after both are folded to one Latin spelling.
Kod St I: units, not letters. His group table gives the frame number of each group; 'key' = our key.tsv has the same
          value, 'recurs' = the same value at the same frame number in two or more different telegrams of his list."""
import json, re, collections, unicodedata, difflib
from pathlib import Path
H = Path(__file__).parent; ROOT = H.parents[1]
R = json.loads((H / 'records.json').read_text(encoding='utf-8'))
CY = dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюя', ['a','b','v','g','d','e','e','j','z','i','i','k','l','m','n','o','p','r','s','t','u','f','h','c','ch','sh','sc','','y','','e','iu','ia']))
CY.update({'і': 'i', 'ѣ': 'e'})
def fold(s, ru):
    o = []
    for ch in s.lower():
        if ch in CY: o.append(CY[ch]); continue
        for c in unicodedata.normalize('NFD', ch.replace('ł', 'l').replace('ß', 'ss')):
            if c.isascii() and c.isalpha():
                if ru and c in 'xq': continue
                o.append('iu' if ru and c == 'w' else c)
    return ''.join(o)
def sect(rec, name):
    m = re.search(r'^\*\*' + name + r'[^\n]*\n+(.*?)(?=^\*\*(?:Running|English|Notes|Groups|Transcription|Contemporary)|^#### |\Z)', rec, re.S | re.M)
    return m.group(1).strip() if m else ''
def running(rec): return sect(rec, 'Running text')
def words(text):
    """[(word, sure)]. Brackets may span words; letters in ( ) inside a word are supplied too. Where he prints the cipher
    words in bold, only those count (README Conventions, 16 Nov 2026: the read share counts cipher words only)."""
    t = re.sub(r'\[\^?\d+\]|\]\(https?://[^)]*\)', '', text)
    bold = '**' in t
    t = re.sub(r'\[…\]|…|\[\.\.+\]', ' ⟦ ', t)
    t = t.replace('**', '\x01').replace('*', '')
    out, depth, on = [], 0, False
    for tok in t.split():
        n = tok.count('\x01'); inside = on or n > 0
        if n % 2: on = not on
        tok = tok.replace('\x01', '')
        if '⟦' in tok:
            out.append(('…', False)); continue
        br = depth > 0 or '[' in tok or ']' in tok or bool(re.search(r'\w\([^\W\d_]+\)|\([^\W\d_]+\)\w', tok))
        depth = max(0, depth + tok.count('[') - tok.count(']'))
        if re.search(r'[^\W\d_]', tok) and (inside or not bold): out.append((tok, not br))
    return out
def groups(rec):
    rows = []; hdr = None
    for l in sect(rec, 'Groups and readings').split('\n'):
        c = [x.strip() for x in l.strip().strip('|').split(' | ')] if l.startswith('| ') else None
        if not c: continue
        if c[0] == '#': hdr = [x.strip() for x in l.strip().strip('|').split('|')]; continue
        if hdr:
            c = [x.strip() for x in re.split(r'(?<!\\)\|', l.strip()[1:-1])]
            rows.append(dict(zip(hdr, c)))
    return rows
def plain(v): return v not in ('', '?', '—', '-', '…') and '?' not in v
KEY = {}
for l in (ROOT / 'targets/kodst1920/key.tsv').read_text(encoding='utf-8').split('\n'):
    if l and not l.startswith('#'):
        c = l.split('\t')
        if c[0].isdigit(): KEY[c[0]] = (c[1].strip(), c[2].strip() if len(c) > 2 else '')
KOD = [r for r in R if 'Kod St I' in r['key'] or set(r['targets']) & {'kodst1920', 'kodst1920b'}]
occ = collections.defaultdict(lambda: collections.defaultdict(set))
def telno(r):
    m = re.search(r'\(No\. ([^)]*)\)', r['title']); return m.group(1) if m else r['id']
def vn(v): return re.sub(r'[\[\]·.…]', '', v).strip().lower()
for r in KOD:
    for g in groups(r['record']):
        u = g.get('code value', '')
        if re.fullmatch(r'\d{4}', u) and plain(g['reading']): occ[u][vn(g['reading'])].add(telno(r))
def kod(r):
    c = collections.Counter(); new = {}
    for g in groups(r['record']):
        u = g.get('code value', '')
        if not re.fullmatch(r'\d{4}', u): continue
        c['units'] += 1; v = g['reading']
        if not plain(v): c['open'] += 1; continue
        k = KEY.get(u, ('', ''))[0]
        if k and vn(k) == vn(v): c['key'] += 1
        elif len(occ[u][vn(v)]) >= 2: c['recurs'] += 1; c['differs' if k and k != '?' else 'new'] += 1
        else: c['once'] += 1; c['differs' if k and k != '?' else 'new'] += 1
    return dict(c)
def kodstream(r):
    """Letters of the units confirmed by our key or by recurrence; '^n' keeps n letters of the unit before it."""
    out = []; ok = False
    for g in groups(r['record']):
        u = g.get('code value', '')
        if not re.fullmatch(r'\d{4}', u):
            if g.get('note') == 'en clair': out.append(g['reading'])
            continue
        v = g['reading']
        m = re.fullmatch(r'\^(\d)', v)
        if m and out: out[-1] = re.sub(r'[\[\]·.…]', '', out[-1])[:int(m.group(1))]; continue
        k = KEY.get(u, ('', ''))[0]
        good = plain(v) and ((k and vn(k) == vn(v)) or len(occ[u][vn(v)]) >= 2)
        out.append(re.sub(r'[\[\]·.…]', '', v) if good else '#')
    return ' '.join(out)
def ourtext(t, doc):
    p = json.loads((ROOT / 'targets' / t / 'profile.json').read_text(encoding='utf-8'))
    for x in p['outcome'].get('texts') or []:
        if x['doc'] == doc or (isinstance(x['doc'], list) and doc in x['doc']):
            fs = x.get('decryption') or []; fs = [fs] if isinstance(fs, str) else fs
            txt = ''
            for f in fs:
                q = ROOT / 'targets' / t / f
                if not q.exists(): continue
                ls = [l for l in q.read_text(encoding='utf-8').split('\n') if l.strip() and not l.startswith('#')]
                if q.suffix == '.tsv' and ls:
                    cols = [l.split('\t') for l in ls]; n = max(map(len, cols))
                    def col(i): return [c[i] for c in cols[1:] if i < len(c)]
                    hd = [h.lower() for h in cols[0]]
                    pick = next((i for i, h in enumerate(hd) if h in ('mechanical', 'output', 'literal', 'plain', 'value', 'decode', 'letters', 'text')), None)
                    if pick is None: pick = max(range(n), key=lambda i: sum(ch.isalpha() for s in col(i) for ch in s))
                    txt += ' '.join(col(pick)) + ' '
                else: txt += ' '.join(ls) + ' '
            return txt, x
    return '', None
def confirm(ws, ours, ru):
    b = fold(ours, ru); a = ''; span = []
    for w, sure in ws:
        f = fold(w, ru); span.append((len(a), len(a) + len(f), sure, w)); a += f
    if not a or not b: return None
    hit = [-1] * len(a)
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n): hit[i + k] = j + k
    ok = 0; bad = []
    for s, e, sure, w in span:
        if e == s or not sure: continue
        if all(hit[k] >= 0 for k in range(s, e)) and hit[e - 1] - hit[s] == e - 1 - s: ok += 1
        else: bad.append(w)
    return ok, round(sum(h >= 0 for h in hit) / len(a), 3), bad
if __name__ == '__main__':
    M = json.loads((H / 'matched.json').read_text(encoding='utf-8'))
    out = {}
    for r in R:
        ws = words(running(r['record'])); n = len(ws); s = sum(x[1] for x in ws)
        d = dict(words=n, sure=s, his_share=round(s / n, 3) if n else None)
        if r in KOD:
            d['kod'] = kod(r); c = confirm(ws, kodstream(r), False)
            if c: d.update(confirmed=c[0], letters=c[1], conf_share=round(c[0] / n, 3), unconfirmed=c[2][:25])
        if r['id'] in M:
            t, hit, _ = M[r['id']][0]; doc = hit[0] if hit else None
            d.update(target=t, doc=doc)
            if doc and r not in KOD:
                txt, x = ourtext(t, doc)
                d['state'] = x.get('state') if x else None; d['our_share'] = x.get('read_share') if x else None
                c = confirm(ws, txt, bool(re.search('[а-я]', running(r['record'])))) if txt else None
                if c: d.update(confirmed=c[0], letters=c[1], conf_share=round(c[0] / n, 3), unconfirmed=c[2][:25])
        out[r['id']] = d
    (H / 'measure.json').write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
