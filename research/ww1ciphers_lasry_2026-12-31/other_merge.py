"""His running text of a request with every word that OUR decryption does not give letter for letter put in [ ]."""
import re, difflib, json
from measure import R, H, ROOT, running, sect, fold, ourtext, words
from kod_apply import bracket
M = json.loads((H / 'measure.json').read_text(encoding='utf-8')); BY = {r['id']: r for r in R}
def merge(rid, extra=None):
    r = BY[rid]; d = M[rid]; txt, x = ourtext(d['target'], d['doc']) if extra is None else (extra, None)
    raw = running(r['record']); ru = bool(re.search('[а-я]', raw)); bold = '**' in raw
    t = re.sub(r'\[\^?\d+\]|\]\(https?://[^)]*\)', '', raw); t = re.sub(r'\[…\]|…|\[\.\.+\]', '⟦', t).replace('**', '\x01').replace('*', '')
    ts, depth, on = [], 0, False
    for tok in t.split():
        n = tok.count('\x01'); inside = on or n > 0
        if n % 2: on = not on
        tok = tok.replace('\x01', '')
        br = depth > 0 or '⟦' in tok or '[' in tok or ']' in tok or bool(re.search(r'\w\([^\W\d_]+\)|\([^\W\d_]+\)\w', tok))
        depth = max(0, depth + tok.count('[') - tok.count(']')); ts.append((tok, br, inside or not bold))
    a = ''; span = []
    for tok, br, c in ts:
        f = fold(tok.replace('⟦', ''), ru) if c else ''; span.append((len(a), len(a) + len(f))); a += f
    b = fold(txt, ru); hit = [-1] * len(a)
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n): hit[i + k] = j + k
    out = []; w = h = 0
    for (tok, br, c), (s, e) in zip(ts, span):
        if not c: out.append(('{' + tok + '}') if bold else tok); continue
        good = not br and (e == s or (all(hit[k] >= 0 for k in range(s, e)) and hit[e - 1] - hit[s] == e - 1 - s))
        if good and e == s: out.append(tok); continue
        w += 1; h += not good; out.append(tok if good else bracket(tok))
    return ' '.join(out).replace('} {', ' '), w, h
if __name__ == '__main__':
    import sys
    for i in sys.argv[1:]:
        t, w, h = merge(i); print(f"\n{i} {M[i].get('target')} {M[i].get('doc')} {w-h}/{w} ours {M[i].get('our_share')} {M[i].get('state')}\n{t}")
