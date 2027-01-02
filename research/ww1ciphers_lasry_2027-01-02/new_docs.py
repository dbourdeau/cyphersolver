"""Part C: the new telegrams become documents of targets/slatercanada1900 and targets/kodst1920c -> new_docs.json.
Word checks: Slater, as 2026-12-31/slater_share.py (his key number applied with the index of targets/hill1893);
Kod St I, as 2026-12-31/kod_apply.py (key.tsv, or the same value in two telegrams). Unconfirmed words stand in [ ]."""
import collections, sys, importlib.util
from common import *
import measure27 as ME
import slater_share as SS, kod_apply as KA
KA.running = lambda rec: rec.get('german') or ''
sys.path.insert(0, str(ROOT / 'docs')); sp = importlib.util.spec_from_file_location('cp', ROOT / 'docs/_check_profile.py'); cp = importlib.util.module_from_spec(sp); sp.loader.exec_module(cp)
DRY = '--write' not in sys.argv
GRADES = inp('grades.json') if (HERE / 'grades.json').exists() else {}      # one reader's grade per text, not stamped by script
# A text whose standing words build no sentences (grade C of the reader) is decoded, not read, whatever its share.
flat = lambda s: ' '.join((s or '').split()); unlink = lambda s: re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s or '')
def isword(g): return g['note'] != 'en clair' and re.sub(r'\W', '', g['group']).lower() != re.sub(r'\W', '', g['reading']).lower() and re.search('[a-zA-Z]{3}', g['group'])
def slater(x):
    """Words in order; a name spelled letter by letter is one word. Unconfirmed words are bracketed where they stand."""
    r = x['record']; k = r['key'].split('key number')[1]; ks = [int(a) for a in re.findall(r'\d+', k)]; s = -1 if 'deducted' in k else 1; W1 = []
    for g in ME.G(x):
        if not isword(g): continue
        c, p = g['group'], g['reading'].strip(); A, B = SS.forms(c), SS.forms(p) | {y for w in re.findall('[A-Za-z]+', p) for y in SS.forms(w)}
        ok = any(min((a - s * q - b) % 25000, (b - a + s * q) % 25000) <= 1 for a in A for b in B for q in ks); one = bool(re.fullmatch('[A-Za-z]', p))
        if one and W1 and W1[-1][2]: W1[-1][0].append(p); W1[-1][1] &= ok; continue
        W1.append([[p], ok, one and p.upper() not in 'AI'])
    t = r['german'].replace('*', ''); cur = 0
    for ps, ok, _ in W1:
        p = ' '.join(ps); m = re.compile(r'(?<!\w)' + r'[\W_]+'.join(re.escape(w) for w in p.split()) + r'(?!\w)', re.I).search(t, cur) if re.search('[A-Za-z]', p) else None
        if m and m.start() - cur > 160: m = None
        if m:
            if ok or t[:m.start()].count('[') > t[:m.start()].count(']'): cur = m.end(); continue
            t = t[:m.start()] + '[' + m[0].replace('[', '').replace(']', '') + ']' + t[m.end():]; cur = m.start() + len(m[0]) + 2
        elif not ok:
            q = re.compile(r'[^\w\[]*\[[^\]]*(?:\[[^\]]*\][^\]]*)*\]').match(t, cur)
            if q: cur = q.end()
            else: t = t[:cur] + ' […]' + t[cur:]; cur += 4
    n = len(W1); h = sum(not w[1] for w in W1)
    return ' '.join(t.split(' ')), n, h, 'Key number ' + ', '.join(map(str, ks)) + (' deducted.' if s < 0 else ' added.')
def kod(x): t = KA.merged(x['record'], ME.kodstream(ME.G(x))); w, h = KA.A.count(t); return t, w, h, ''
def state(n, h): s = (n - h) / n if n else 0; return 'read' if s >= .75 else 'read in part' if s >= .4 else 'decoded, not read'
def add(t, rows, lang, country):
    p = load(t); have = {d['id'] for d in p['documents']}; tab = []; d = ROOT / 'targets' / t; res = {}
    for x, (text, n, h, note) in rows:
        r = x['record']; m = f"m{x['m']}"; st = 'decoded, not read' if GRADES.get(m, {}).get('grade') == 'C' else state(n, h); res[x['no']] = dict(target=t, doc=m, words=n, holes=h, state=st, text=text)
        if DRY or m in have: continue
        url = W + str(x['m']); g = ME.G(x); cr = flat(unlink(r['decryption']))
        wr(f'targets/{t}/texts/{m}_transcription.txt', r['transcription'].strip('\n') + '\n')
        code = [y['group'] for y in g if (isword(y) if t == 'slatercanada1900' else y['note'] != 'en clair' and y['group'].strip())]
        wr(f'targets/{t}/texts/{m}_cipher.txt', '\n'.join(' '.join(code[k:k + 10]) for k in range(0, len(code), 10)) + '\n')
        cols = ['group', 'code value', 'reading', 'note']; clean = lambda s: re.sub(r'[\t\n]+', ' ', s or '')
        wr(f'targets/{t}/texts/{m}_groups.tsv', '\t'.join(cols) + '\n' + ''.join('\t'.join(clean(y[c]) for c in cols) + '\n' for y in g))
        wr(f'targets/{t}/texts/{m}_reading.md', f'# {r["title"]}\n\n{text}\n\n## Source\n\n{url}. {cr}. [ ] = open, supplied, or not confirmed by the check described in NOTES.md. {note}\n')
        en = r.get('english')
        if en and lang != 'English': wr(f'targets/{t}/texts/{m}_translation.md', f'# {r["title"]}: English\n\n{en}\n\n## Source\n\n{url}. The translation is of the full text there; it also renders words that stand in square brackets in our copy of the reading.\n')
        ms = cp.measure(d / 'texts' / f'{m}_cipher.txt'); y = re.search(r'(18|19)\d\d', r['date'])
        mat = {'id': m, 'read': st if st != 'decoded, not read' else 'not read', 'shelfmark': unlink(r['archive']), 'date': r['date'], 'year': int(y[0]) if y else 1920, 'country': country, 'route': f"{r.get('from') or '?'} -> {r.get('to') or '?'}", 'language': lang,
               'cleartext_in_document': 'interspersed' if lang == 'English' else 'separate passages', 'plaintext': {'location': ['none']}, 'length': {'tokens': ms['tokens'], 'distinct': ms['distinct'], 'unit': 'code groups', 'measured': True, 'file': f'texts/{m}_cipher.txt'},
               'transcription': {'by': 'published', 'source': url, 'notes': 'Copied from ww1ciphers.com; not compared with the archive image here.'}}
        if r.get('from') and r.get('to'): mat['places'] = {'from': r['from'], 'to': r['to']}
        p['documents'].append(mat)
        e = {'doc': m, 'label': r['title'], 'state': st, 'transcription': [f'texts/{m}_transcription.txt', f'texts/{m}_cipher.txt'], 'decryption': f'texts/{m}_groups.tsv', 'reading': f'texts/{m}_reading.md', 'language': 'en' if lang == 'English' else lang, 'read_share': round((n - h) / n, 3) if n else 0, 'cipher_words': n, 'holes': h}
        if en and lang != 'English': e['translation'] = f'texts/{m}_translation.md'
        g = GRADES.get(m)
        if st != 'decoded, not read' and g: e['reading_review'] = {**g, 'by': 'PR review of #6203 (AI agent, for the maintainers); not a person', 'reader_kind': 'model', 'independent': False, 'date': TODAY}
        p['outcome']['texts'].append(e); tab.append(f'| [{m}]({url}) | {r["title"].replace("|", "/")} | {n - h} of {n} | {st} | {note} |')
    if tab:
        T = p['outcome']['texts']; N = sum(e['cipher_words'] for e in T); S = N - sum(e['holes'] for e in T); c = collections.Counter(e['state'] for e in T)
        p['outcome'].update(fraction_read=round(S / N, 4), fraction_read_source=f'{S:,} of {N:,} words stand without brackets (outcome.texts; research/ww1ciphers_lasry_2026-12-31/new_targets.py and ww1ciphers_lasry_2027-01-02/new_docs.py).')
        p['system']['distinct_symbols'] = len({z for e in p['documents'] for z in rd(f"targets/{t}/{e['length']['file']}").split()}); p['conditions']['last_date'] = TODAY
        step(p, f'{LIST}: {len(tab)} more message(s) copied from the records in the list, with transcription, groups, reading and credit line, and checked word by word in the same way (new_docs.py).'); save(t, p)
        s = rd(f'targets/{t}/NOTES.md'); a = re.search(r'^\d+ message\(s\): .*$', s, re.M); s = s.replace(a[0], f'{len(T)} message(s): ' + ', '.join(f'{v} {k}' for k, v in c.most_common()) + f'. {S:,} of {N:,} words stand ({100 * S / N:.1f}%). {len(tab)} of them were added on {DAY} ({LIST}); their states follow the read bar of 1 January 2027 (75% read, 40% read in part).')
        i = s.index('\n\n## Remaining gaps'); wr(f'targets/{t}/NOTES.md', s[:i] + '\n' + '\n'.join(tab) + s[i:])
    print(t, len(rows), collections.Counter(v['state'] for v in res.values()), sum(v['words'] - v['holes'] for v in res.values()), sum(v['words'] for v in res.values())); return res
if __name__ == '__main__':
    Q = [x for x in ME.R if x['kind'] == 'missing_telegram']
    a = add('slatercanada1900', [(x, slater(x)) for x in Q if x['target'] == 'slatercanada1900'], 'English', 'Canada'); b = add('kodst1920c', [(x, kod(x)) for x in Q if x['target'] == 'kodst1920c'], 'Polish', 'Poland')
    out('new_docs.json', {**a, **b})
    for k, v in {**a, **b}.items():
        if v['words'] and (v['words'] - v['holes']) / v['words'] < .75: print(k, v['doc'], v['words'] - v['holes'], v['words'], v['state'], '|', v['text'][:330].replace('\n', ' '))
