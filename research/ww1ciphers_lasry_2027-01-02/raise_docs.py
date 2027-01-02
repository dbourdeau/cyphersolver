"""Part B, documents our own key supports: his text with the unconfirmed words in [ ] is added as the first reading, and the
state follows the read bar of 1 January 2027 (75% read, 40% read in part). Only when more words stand than in our count, his
text is mostly free of brackets, and the folder's own checks still pass; otherwise the folder is put back. -> raised.json"""
import collections, sys, subprocess, difflib, os
from concurrent.futures import ThreadPoolExecutor
from common import *
import threading, measure27 as ME, measure as O, kod_apply as KA
KA.running = lambda rec: rec.get('german') or ''
R = {x['no']: x for x in ME.R}; M = inp('matched.json'); V = inp('measure.json'); LV = {'read': 2, 'read in part': 1}
ENV = {**os.environ, 'PYTHONUTF8': '1', 'PYTHONDONTWRITEBYTECODE': '1'}
LOCK = threading.Lock()
HOLDDOC = {('kaspij1920', '9546'): 'two figures that our own reading marks as doubtful are not counted here; with them it is 9 of 13',
           ('kaspij1920', '8533-14'): 'the folder keeps this copy outside its count, because a translation of the time exists',
           ('kaspij1921no4op', 'cat9547'): 'the words that stand do not build followable sentences; nearly every verb is in brackets',
           ('chicherin1920no6953', '6911'): 'the words that stand do not build followable sentences'}
def text(x):
    if x in ME.KOD: return KA.merged(x['record'], ME.kodstream(ME.G(x)))
    ours, _ = O.ourtext(M[x['no']]['folder'], M[x['no']]['doc']); ru = bool(re.search('[а-я]', x['record']['german']))
    with LOCK:
        old = KA.fold; KA.fold = lambda s, _: O.fold(s, ru)
        try: return KA.merged(x['record'], ours)
        finally: KA.fold = old
HOLD = {'kain1915': 'the folder counts sure words by its own rule, agreed by two readers', 'oreol1920': 'the reading rests on repaired figures, and the page does not count these messages', 'madero1910': 'the printed letters differ from the output of the key in the bracketed words', 'coahuila1906': 'our document holds nine telegrams and is counted as a whole',
        'colonias1916': 'the other words rest on values our table marks uncertain, most of them seen once', 'sofia1917': 'the key is proposed, not validated'}
def run(*a): r = subprocess.run([sys.executable, *a], cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace', env=ENV, timeout=100); return r.returncode, r.stdout + r.stderr
def folder(t, ks):
    res = {}; p = load(t); new = False; files = []
    cls0 = p['outcome']['class']
    for k in ks:
        x = R[k]; r = x['record']; doc = M[k]['doc']; tx = text(x); n = V[k]['words']; h = n - V[k]['confirmed']   # cipher words only, where he marks them in bold; e = next((y for y in p['outcome']['texts'] if doc in (y['doc'] if isinstance(y['doc'], list) else [y['doc']])), None)
        s = (n - h) / n if n else 0; st = 'read' if s >= .75 else 'read in part' if s >= .4 else None
        e = next((y for y in p['outcome']['texts'] if doc in (y['doc'] if isinstance(y['doc'], list) else [y['doc']])), None)
        ow = (e.get('cipher_words') or 0) if e else 0; osure = ow - (e.get('holes') or 0) if e else 0
        why = None
        if t in HOLD or (t, doc) in HOLDDOC: why = HOLD.get(t) or HOLDDOC[t, doc]
        elif not e or isinstance(e['doc'], list): why = 'the document has no text of its own in our profile'
        elif not st or LV[st] <= LV.get(e.get('state'), 0): why = 'no higher state by our count'
        elif ow and not .7 <= n / ow <= 1.3: why = 'his record covers another part of the document, or cuts it differently'
        elif ow and (n - h <= osure and s < .75 or s <= osure / ow): why = 'no more sure words than ours'
        elif (V[k]['his_share'] or 0) < .6: why = 'too many brackets in his own text to follow it'
        if why: res[k] = dict(target=t, doc=doc, words=n, holes=h, raised=False, why=why); continue
        fn = 'ww1ciphers_' + re.sub(r'[^\w-]+', '_', doc) + '.md'; url = W + str(x['m']); cr = ' '.join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', r['decryption']).split())
        wr(f'targets/{t}/{fn}', f'# {doc}: {r["title"]}\n\n{tx}\n\n## Source\n\n{url}. {cr}. Copied at George Lasry\'s request of {DAY}. A word in [ ] is open or supplied in his text, or has a letter that our own key on our own transcription does not give. {n - h} of {n} words stand.\n'); files.append(fn)
        L = lambda v: [v] if isinstance(v, str) else list(v or []); old = e.get('state')
        e['reading'] = [fn] + [y for y in L(e.get('reading')) if y != fn]
        if r.get('english') and 'English' not in (r.get('plaintextLanguage') or ''):
            tn = fn[:-3] + '_en.md'; wr(f'targets/{t}/{tn}', f'# {doc}: {r["title"]}, in English\n\n{r["english"]}\n\n## Source\n\n{url}. The translation is of his full text; it also renders words that stand in [ ] in our copy.\n'); files.append(tn); e['translation'] = [tn] + [y for y in L(e.get('translation')) if y != tn]
        e.update(state=st, cipher_words=n, holes=h, read_share=round(s, 3)); e.pop('floor_used', None)
        e['reading_review'] = {'grade': 'A' if not h else 'B', 'by': 'PR review of #6203 (AI agent, for the maintainers); not a person', 'reader_kind': 'model', 'independent': False, 'date': TODAY, 'note': 'Connected sentences' + ('.' if not h else ', broken at the bracketed words, which are holes, not readings.')}
        for d in p['documents']:
            if d['id'] == doc: d['read'] = st
        res[k] = dict(target=t, doc=doc, words=n, holes=h, raised=True, old=old, state=st, file=fn); new = True
    if not new: return res
    T = p['outcome']['texts']; o = p['outcome']
    if cls0 == 'not read': o['class'] = 'read' if all(y.get('state') == 'read' for y in T) else 'read in part'
    if len(T) == 1: o.update(fraction_read=T[0]['read_share'], fraction_read_unit='words', fraction_read_method='measured', fraction_read_source=f"{T[0]['cipher_words'] - T[0]['holes']} of {T[0]['cipher_words']} words of {files[0]} stand without brackets ({LIST}).")
    if o['class'] == 'read in part' and not o.get('gaps'): o['gaps'] = [{'item': 'bracketed words', 'blocker': 'workable', 'detail': 'Words our key does not give letter for letter.'}]
    save(t, p); bad = []
    c, s = run('docs/_check_profile.py', t); bad += [] if 'result: valid' in s else ['profile: ' + ' / '.join(l.strip() for l in s.split('\n') if 'error' in l.lower() or 'FAIL' in l or '!' in l)[:300] or s[-300:]]
    c, s = run(str(ROOT.parent / 'r58/rd.py'), t); bad += ['reading: ' + s[-400:]] if 'problem' in s else []
    if (ROOT / f'targets/{t}/replay.py').exists() and (ROOT / f'targets/{t}/replay.json').exists():
        c, s = run('docs/_replay.py', t, '--check'); bad += [f'replay: {s[-300:]}'] if c else []
    if bad:
        subprocess.run(['git', 'checkout', '-q', '--', f'targets/{t}/profile.json'], cwd=ROOT)
        for f in files: (ROOT / 'targets' / t / f).unlink()
        for k in res:
            if res[k]['raised']: res[k].update(raised=False, why="the folder's own checks hold it to its own count", log=' | '.join(bad))
    return res
if __name__ == '__main__':
    by = collections.OrderedDict()
    for k, v in V.items():
        m = M[k]
        if R[k]['kind'] == 'reading' and m['folder'] and m['doc'] and (v.get('conf_share') or 0) >= .35: by.setdefault(m['folder'], []).append(k)
    only = set(sys.argv[1:]); by = {t: k for t, k in by.items() if not only or t in only}; out1 = {}
    with ThreadPoolExecutor(4) as ex:            # one folder per worker; nothing shared is written
        for r in ex.map(lambda a: folder(*a), by.items()): out1.update(r)
    if not only: out('raised.json', out1)
    for k, v in out1.items(): print(k, v['target'], v['doc'], f"{v['words'] - v['holes']}/{v['words']}", v.get('old'), '->', v.get('state') if v['raised'] else 'KEPT: ' + v['why'] + ' ' + v.get('log', '')[:260].replace('\n', ' '))
