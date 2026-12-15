"""Search every Arabic passage in the LJS 51 records for a word run that fits 12v.8 / 12v.11.
Fit = group lengths (exact or within 1 per group) and, for exact runs, a consistent one-to-one substitution."""
import json, re, glob, sys, os
ROOT = 'targets/ljs51corpus/'
CH = {
 '12v.8':  "S1 S2 S3 S4 S5 S6 | S7 S8 S3 S7 S3 | S5 S4 S9 S6 | S3 S10 S11 S12 S7 | S13 S12 S7 S5 | S10 S3 S6 S12 S7 | S7 S5 | S14 S12 S15 S5 | S15 S1 S2 S16 S17 S7",
 '12v.11': "S1 S2 S3 S4 | S5 S4 | S6 S4 | S7 S8 S9 S3 S10 | S11 S12 S13 S13 | S6 S14 S15 | S6 S16 | S7 | S10 S2 S4 S1 | S5 S4 S13 S17 | S9 S14",
}
def norm(w):
    w = re.sub('[ً-ْٰـ]', '', w)
    return w.translate(str.maketrans('أإآىةؤئ', 'اااي' 'ه' 'وي'))
AR = re.compile('[ء-ي]+')
texts = []
def walk(x, src):
    if isinstance(x, str):
        ws = [norm(w) for w in AR.findall(x)]
        if len(ws) >= 3: texts.append((src, ws))
    elif isinstance(x, dict):
        for k, v in x.items(): walk(v, src + '/' + str(k)[:20])
    elif isinstance(x, list):
        for i, v in enumerate(x): walk(v, src)
for f in [ROOT + 'chains_all.json', 'research/ljs51_pass/pages_merged.json']:
    walk(json.load(open(f, encoding='utf8')), f.split('/')[-1])
for f in glob.glob(ROOT + 'chains_*.jsonl') + [ROOT + 'chains_missed.jsonl', ROOT + 'recheck_unanswered.jsonl']:
    for l in open(f, encoding='utf8'):
        if l.strip(): walk(json.loads(l), f.split('/')[-1])
for f in glob.glob(ROOT + 'translation_*.md') + glob.glob(ROOT + 'keys_eye/*.json'):
    for i, l in enumerate(open(f, encoding='utf8')):
        walk(l, os.path.basename(f) + f':{i+1}')
print('passages', len(texts), 'words', sum(len(w) for _, w in texts), file=sys.stderr)

def consistent(groups, words):
    m, r = {}, {}
    for g, w in zip(groups, words):
        for s, c in zip(g, w):
            if m.setdefault(s, c) != c or r.setdefault(c, s) != s: return False
    return True
for cid, line in CH.items():
    groups = [g.split() for g in line.split('|')]
    L = [len(g) for g in groups]; n = len(L)
    print(f'\n{cid}: groups {L} ({sum(L)} signs)')
    seen, hits = set(), []
    for src, ws in texts:
        for i in range(len(ws) - n + 1):
            win = ws[i:i+n]; key = ' '.join(win)
            if key in seen: continue
            seen.add(key)
            d = [abs(len(w) - l) for w, l in zip(win, L)]
            exact = sum(x == 0 for x in d)
            if exact >= n - 3 and max(d) <= 2:
                hits.append((exact, consistent(groups, win) if exact == n else None, src, key))
    hits.sort(key=lambda h: -h[0])
    for h in hits[:15]: print(h)
    print('windows tested', len(seen))
