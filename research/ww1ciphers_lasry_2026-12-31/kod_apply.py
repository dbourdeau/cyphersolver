"""Merge George Lasry's fuller Kod St I readings into targets/kodst1920 and kodst1920b.

For each request whose code units match a document of ours: his running text becomes the reading, every word that has a
letter not confirmed by our key.tsv or by the same value in two or more different telegrams is put in [ ], and our
earlier reading is kept below it. Only where the measured share rises. The unit values go to lasry_verification.tsv,
which replay.py applies to that document only. key.tsv is not changed."""
import json, re, sys, difflib, hashlib, collections
from measure import R, KOD, H, ROOT, groups, plain, running, sect, KEY, occ, vn, kodstream, fold
from kod_match import U, A, B
DATE = '2026-12-31'
K = json.loads((H / 'kod_match.json').read_text(encoding='utf-8'))

def tokens(text):
    t = re.sub(r'\[…\]|…|\[\.\.+\]', '⟦', text.replace('*', ''))
    out, depth = [], 0
    for tok in t.split():
        bare = '⟦' in tok or depth > 0 or '[' in tok or ']' in tok
        depth = max(0, depth + tok.count('[') - tok.count(']'))
        out.append([tok, bare])
    return out
def bracket(tok):
    if tok.strip('.,;:') == '⟦' : return tok.replace('⟦', '[...]')
    if '⟦' in tok or '[' in tok or ']' in tok:
        s = tok.replace('⟦', '…').strip('[]') if tok.count('[') == tok.count(']') == 0 else tok.replace('⟦', '…')
        s = re.sub(r'[\[\]]', '', s)
    else: s = tok
    m = re.fullmatch(r'([^\w…]*)(.*?)([.,;:?!)]*)', s, re.S)
    return f'{m[1]}[{m[2]}]{m[3]}' if m[2] else s
def merged(rec, stream):
    ts = tokens(running(rec)); a = ''; span = []
    for tok, br in ts:
        f = fold(re.sub('⟦', '', tok), False); span.append((len(a), len(a) + len(f))); a += f
    b = fold(stream, False); hit = [-1] * len(a)
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n): hit[i + k] = j + k
    out = []
    for (tok, br), (s, e) in zip(ts, span):
        good = not br and (e == s or (all(hit[k] >= 0 for k in range(s, e)) and hit[e - 1] - hit[s] == e - 1 - s))
        out.append(tok if good else bracket(tok))
    return ' '.join(out)
def value(v): return re.sub(r'[\[\]·…]', '', v).strip()

if __name__ == '__main__':
    P = {t: json.loads((ROOT / 'targets' / t / 'profile.json').read_text(encoding='utf-8')) for t in ('kodst1920', 'kodst1920b')}
    rows = collections.defaultdict(list); log = []; best = {}
    for r in KOD:
        if not r['type'].startswith('Mark'): continue
        t, doc, s1, s2 = K[r['id']]['best']
        if s1 < .95 or s2 < .7 or r['id'] == 'R139': log.append((r['id'], '', '', '', 'no document of ours has these units')); continue
        text = merged(r['record'], kodstream(r)); w, h = A.count(text)
        x = [y for y in P[t]['outcome']['texts'] if y['doc'] == doc][0]
        old = (x['cipher_words'] - x['holes']) / x['cipher_words']
        if doc in [d[1] for d in best] and best[t, doc][0] >= (w - h) / w: log.append((r['id'], t, doc, f'{w-h}/{w}', 'other copy read further')); continue
        if (w - h) / w <= old + .005 or w - h <= x['cipher_words'] - x['holes']: log.append((r['id'], t, doc, f'{w-h}/{w}', f'not raised: ours is {x["cipher_words"]-x["holes"]}/{x["cipher_words"]}')); continue
        best[t, doc] = ((w - h) / w, r, text, w, h, x)
    for (t, doc), (sh, r, text, w, h, x) in best.items():
        his = [g for g in groups(r['record']) if re.fullmatch(r'\d{4}', g.get('code value', ''))]
        ours = U[t, doc]; al = {}
        for i, j, n in difflib.SequenceMatcher(None, [g['code value'] for g in his], ours, autojunk=False).get_matching_blocks():
            for k in range(n): al[i + k] = j + k
        for i, g in enumerate(his):
            if i not in al or not plain(g['reading']): continue
            u = g['code value']; kv, kg = KEY.get(u, ('', '')); v = value(g['reading'])
            if re.fullmatch(r'\^\d', v) or not v: continue
            same = kv and vn(kv) == vn(v)
            if same and (t == 'kodst1920' or kg in 'AB'): continue
            n = len(occ[u][vn(v)])
            verdict = 'key' if same else ('consistency' if n >= 2 else 'plausible')
            basis = f'key.tsv has it at grade {kg}' if same else (f'same value in {n} different telegrams of his list' if n >= 2 else 'one telegram only')
            rows[t].append([doc, str(al[i] + 1), g['group'], u, kv or '[no value]', v, verdict, basis])
        f = ROOT / 'targets' / t / 'texts' / f'{doc}_reading.md'; o = f.read_text(encoding='utf-8')
        m = re.search(r'^## Reading[^\n]*\n(.*?)(?=^## |\Z)', o, re.S | re.M)
        link = 'https://www.ww1ciphers.com/m/' + r['ww1'][0]
        new = (o[:m.start()] + '## Reading\n\n' + text + '\n\n## Source of this reading\n\n'
               f'George Lasry\'s fuller reading on ww1ciphers.com ({link}), adopted at his request of 31 December 2026. A word in square '
               'brackets is unread, supplied, or has a letter that neither our key.tsv nor a second telegram confirms.\n\n'
               '## Our earlier reading\n\n' + m.group(1).strip() + '\n' + (('\n' + o[m.end():]) if o[m.end():].strip() else ''))
        f.write_text(new, encoding='utf-8', newline='\n')
        tr = x['translation']; tr = tr[0] if isinstance(tr, list) else tr
        g = ROOT / 'targets' / t / tr; eo = g.read_text(encoding='utf-8'); en = sect(r['record'], 'English')
        if en:
            g.write_text(f'# Catalogue {doc}: English translation\n\n## Translation\n\n{en}\n\nGeorge Lasry\'s translation of his full text ({link}). It also renders '
                         'words that stand in square brackets, as unconfirmed, in the Polish.\n\n## Our earlier translation\n\n' + re.sub(r'^#+ [^\n]*\n+', '', eo, flags=re.M).strip() + '\n', encoding='utf-8', newline='\n')
        log.append((r['id'], t, doc, f'{w-h}/{w}', f'raised from {x["cipher_words"]-x["holes"]}/{x["cipher_words"]}'))
        x.update(cipher_words=w, holes=h, read_share=round((w - h) / w, 3))
    for t in rows:
        f = ROOT / 'targets' / t / 'lasry_verification.tsv'; cols = 'doc position cipher_unit frame_unit our_value his_value verdict basis'.split()
        o = f.read_text(encoding='utf-8').rstrip('\n') + '\n' if f.exists() else '# George Lasry\'s readings checked against our key (fields as in targets/kodst1920b/lasry_verification.tsv).\n' + '\t'.join(cols) + '\n'
        o = o.replace('\ndoc\t', '\n# Rows for other documents than 6735: his list of 31 Dec 2026, written by research/ww1ciphers_lasry_2026-12-31/kod_apply.py.\ndoc\t', 1)
        f.write_text(o + ''.join('\t'.join(c) + '\n' for c in rows[t]), encoding='utf-8', newline='\n')
    json.dump({'log': log, 'texts': {f'{t}/{d}': [v[3], v[4], v[1]['id']] for (t, d), v in best.items()}}, open(H / 'kod_apply.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    for t in P:
        q = ROOT / 'targets' / t / 'profile.json'; ind = len(re.match(r'\{\n( *)', q.read_text(encoding='utf-8'))[1])
        q.write_text(json.dumps(P[t], ensure_ascii=False, indent=ind) + '\n', encoding='utf-8', newline='\n')
    for l in log: print(*l)
    print({t: collections.Counter(c[6] for c in rows[t]) for t in rows})
