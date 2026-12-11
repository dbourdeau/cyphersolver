#!/usr/bin/env python3
"""verify_av.py v1.0 (11 Dec 2026): independent recount per FREEZE_v1_0.md.
Usage: python3 -I verify_av.py <gerlach_reading_pages.json> <aureumvellus.txt> <out_dir>
"""
import json, re, sys, unicodedata, statistics, os, hashlib

G_JSON, AV_TXT, OUT = sys.argv[1:4]
T0, T1 = 14995, 15823  # 1-based inclusive lines of "Modus procedendi"

def norm_words(s):
    s = unicodedata.normalize('NFD', s)
    o = []
    for ch in s:
        if ch in '̃̄':
            o.append('n')
        elif unicodedata.combining(ch):
            continue
        else:
            o.append(ch)
    s = ''.join(o)
    for a, b in (('ſ', 's'), ('ß', 'ss'), ('ꝛ', 'r'), ('æ', 'ae'), ('Æ', 'ae'), ('œ', 'oe'), ('&', ' et ')):
        s = s.replace(a, b)
    s = s.lower()
    s = re.sub(r'[^a-z]+', ' ', s)
    out = []
    for w in s.split():
        w = w.replace('j', 'i').replace('y', 'i').replace('v', 'u')
        for a, b in (('ph', 'f'), ('th', 't'), ('dt', 't'), ('tz', 'z'), ('ck', 'k'), ('c', 'k')):
            w = w.replace(a, b)
        w = w[:1] + w[1:].replace('h', '')
        w = re.sub(r'(.)\1+', r'\1', w)
        if w:
            out.append(w)
    return out

def clean_g_line(l):
    l = re.split(r' {3,}', l)[0]
    l = re.sub(r'\[[^\]]*\]', '', l)
    l = l.replace('clear:', ' ')
    if re.fullmatch(r'\s*\(.*\)\s*', l):
        return ''
    return l

def av_join(lines):
    buf = []
    for l in lines:
        s = l.rstrip('\n').strip()
        if s and s[-1] in '⸗-¬=':
            buf.append(s[:-1])
        else:
            buf.append(s + ' ')
    return ''.join(buf)

def grams(ws):
    return [tuple(ws[i:i+4]) for i in range(len(ws) - 3)]

G = json.load(open(G_JSON, encoding='utf-8'))
keys = list(G.keys())
def pnum(k):
    m = re.match(r'p\.(\d+)', k); return int(m.group(1))
SECT = {
    'A pp.20-29': lambda k: 20 <= pnum(k) <= 29,
    'B pp.30-38': lambda k: 30 <= pnum(k) <= 38,
    'C pp.40-68': lambda k: 40 <= pnum(k) <= 68,
    'D pp.69-98': lambda k: 69 <= pnum(k) <= 98,
    'E pp.99-106': lambda k: 99 <= pnum(k) <= 106,
    'F pp.107-178': lambda k: 107 <= pnum(k) <= 178,
}
gpages = {k: norm_words(' '.join(clean_g_line(l) for l in G[k])) for k in keys}

lines = open(AV_TXT, encoding='utf-8').readlines()
pre, tgt, post = lines[:T0-1], lines[T0-1:T1], lines[T1:]
w_pre, w_tgt, w_post = norm_words(av_join(pre)), norm_words(av_join(tgt)), norm_words(av_join(post))
L = len(w_tgt)
book = w_pre + w_tgt + w_post
ex0, ex1 = len(w_pre) - 500, len(w_pre) + L + 500
ctrl = []
s = 5000
while s + L <= len(book):
    e = s + L
    if e <= ex0 or s >= ex1:
        ctrl.append((s, e))
    s += L

def score(slice_words, sect):
    gs = set(grams(slice_words))
    pos, types, nw, perpage = 0, set(), 0, {}
    for k in keys:
        if not SECT[sect](k):
            continue
        ws = gpages[k]; nw += len(ws)
        hit = [g for g in grams(ws) if g in gs]
        pos += len(hit); types.update(hit)
        if hit: perpage[k] = len(hit)
    return pos, len(types), nw, perpage, sorted(' '.join(t) for t in types)

res = {'L_target_words': L, 'book_words': len(book), 'target_word_span': [len(w_pre), len(w_pre)+L],
       'controls': ctrl, 'n_controls': len(ctrl), 'sections': {}}
log = [f"AV sha256 {hashlib.sha256(open(AV_TXT,'rb').read()).hexdigest()}",
       f"Gerlach json sha256 {hashlib.sha256(open(G_JSON,'rb').read()).hexdigest()}",
       f"target lines {T0}-{T1}; L={L} words; book={len(book)} words; controls={len(ctrl)} windows: {ctrl}", '',
       '| Section | Gerlach words | shared runs (positions) | distinct runs | per 1,000 | controls (positions) | control max | control mean per 1,000 | target above every control |',
       '|---|---|---|---|---|---|---|---|---|']
for sect in SECT:
    pos, nt, nw, pp, types = score(w_tgt, sect)
    cs = [score(book[a:b], sect)[0] for a, b in ctrl]
    rate = 1000 * pos / nw if nw else 0
    cmean = 1000 * statistics.mean(cs) / nw if nw else 0
    above = pos > max(cs)
    res['sections'][sect] = {'words': nw, 'shared_positions': pos, 'distinct': nt, 'per_1000': round(rate, 1),
                             'controls': cs, 'control_max': max(cs), 'control_mean_per_1000': round(cmean, 2),
                             'above_all_controls': above, 'per_page': pp, 'shared_runs': types}
    log.append(f"| {sect} | {nw} | {pos} | {nt} | {rate:.1f} | {','.join(map(str,cs))} | {max(cs)} | {cmean:.2f} | {'yes' if above else 'no'} |")
log.append('')
for sect, r in res['sections'].items():
    log.append(f"{sect} per page: {r['per_page']}")
    log.append(f"{sect} shared runs: {r['shared_runs'][:60]}")
os.makedirs(OUT, exist_ok=True)
json.dump(res, open(os.path.join(OUT, 'verify_av.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(OUT, 'verify_av.log'), 'w', encoding='utf-8').write('\n'.join(log) + '\n')
print('\n'.join(log[:13]))
