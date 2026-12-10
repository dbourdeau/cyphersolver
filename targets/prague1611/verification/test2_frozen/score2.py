# Test 2 (9 Dec 2026): does the table frozen on 28 Nov 2026 (built from letter 1 only) reproduce the
# decipherment of the time for letters 2 and 3?  Usage:
#   python3 score2.py <freeze dir> <agreed.txt> <ref2> <ref3> <ref3_secondary> <out.json>
# parse() and decode() below are copied unchanged from output/rudolf1608_2026-11-28/scripts/score.py
# (frozen 28 Nov, sha256 2ec07ba6...6b48), so the decode is exactly the frozen one.
import sys, re, json, random, unicodedata

def norm(w):
    w = unicodedata.normalize('NFC', w.lower())
    w = w.replace('ſ', 's').replace('ß', 'ss')
    w = unicodedata.normalize('NFD', w); w = ''.join(c for c in w if not unicodedata.combining(c))
    return w.replace('v', 'u').replace('j', 'i').replace('y', 'i')

def fold(w):
    # norm, then collapse doubled letters (tt -> t, ss -> s): the same fold for decode and reference
    w = norm(w)
    return re.sub(r'(.)\1+', r'\1', w)

fd, agreed, ref2, ref3, ref3b, outp = sys.argv[1:7]
T = json.load(open(fd + '/table_v1.json', encoding='utf-8'))['table']
codes = {}
for ln in open(fd + '/codes_letter1.tsv', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    k, v = ln.rstrip('\n').split('\t', 1); codes[k] = v.split(' (')[0]

def signs(w):
    w = unicodedata.normalize('NFC', w); out = []; i = 0
    while i < len(w):
        c = w[i]
        if i + 1 < len(w) and unicodedata.combining(w[i + 1]): c += w[i + 1]; i += 1
        out.append(c); i += 1
    return out

def parse(path, letter):
    words = []; cur = None
    for ln in open(path, encoding='utf-8'):
        m = re.match(r'== Letter (\d)', ln)
        if m: cur = int(m.group(1)); continue
        m = re.match(r'(\d\d): (.*)', ln)
        if not m or cur != letter: continue
        s = m.group(2)
        s = re.sub(r'\{del:[^}]*\}', ' ', s); s = re.sub(r'\[clear:[^\]]*\]', ' CLEAR ', s)
        s = re.sub(r'\?\(([^()]|\([^)]*\))*\)', '?', s)
        for tok in s.split():
            flag = False
            if '^(' in tok: tok = re.sub(r'\^\([^)]*\)?', '', tok); flag = True
            tok = tok.strip(',;.:„=()"\'')
            tok = tok.replace('..', '')
            if not tok or tok == 'CLEAR': continue
            if re.fullmatch(r'[\d?]+', tok): words.append(('CODE', tok, True)); continue
            sg = []; fl = []
            for c in signs(tok):
                if c == '?':
                    if fl: fl[-1] = True
                    continue
                sg.append(c); fl.append(c == '#')
            words.append(('W', sg, fl, flag))
    return words

def decode(words, tab):
    out = []
    for w in words:
        if w[0] == 'CODE': out.append(('CODE', w[1], None, None)); continue
        _, sg, fl, flag = w
        p = ''.join(tab.get(c, '?') for c in sg)
        out.append(('W', ''.join(sg), p, flag or any(fl) or '?' in p))
    return out

def refset(path):
    txt = open(path, encoding='utf-8').read()
    txt = re.sub(r'(?m)^#.*$', '', txt)
    txt = re.sub(r'[⸗\-¬]\s*\n\s*', '', txt)
    return {fold(t) for t in re.findall(r"[^\W\d_]+", txt)}

def M(dec, ref):
    # share of decoded cipher words (3+ letters, every sign has a table value) whose fold is a word of the reference
    ws = [d[2] for d in dec if d[0] == 'W' and len(d[2]) >= 3 and '?' not in d[2]]
    hit = sum(1 for p in ws if fold(p) in ref)
    return hit, len(ws)

W2, W3 = parse(agreed, 2), parse(agreed, 3)
R2, R3, R3b = refset(ref2), refset(ref3), refset(ref3b)

def combined(tab):
    h2, n2 = M(decode(W2, tab), R2); h3, n3 = M(decode(W3, tab), R3)
    return (h2 + h3) / (n2 + n3), (h2, n2), (h3, n3)

S, l2, l3 = combined(T)
h3b, n3b = M(decode(W3, T), R3b)
# Null 2: wrong text (letter 2 decode against letter 3 reference and vice versa), true table
x2 = M(decode(W2, T), R3); x3 = M(decode(W3, T), R2)
S_wrong = (x2[0] + x3[0]) / (x2[1] + x3[1])
# Null 1: 1000 shuffled tables, seed 1209
keys = sorted(T); vals = [T[k] for k in keys]
rng = random.Random(1209); sh = []
for i in range(1000):
    v = vals[:]; rng.shuffle(v); sh.append(combined(dict(zip(keys, v)))[0])
sh.sort()
res = {
    'letter2_vs_hurter': {'hits': l2[0], 'words': l2[1], 'M': round(l2[0] / l2[1], 4)},
    'letter3_vs_own_image_reading': {'hits': l3[0], 'words': l3[1], 'M': round(l3[0] / l3[1], 4)},
    'combined_M': round(S, 4),
    'secondary_letter3_vs_blind_helper_reading': {'hits': h3b, 'words': n3b, 'M': round(h3b / n3b, 4)},
    'null_wrong_text_combined': round(S_wrong, 4),
    'null_shuffle_max': round(sh[-1], 4), 'null_shuffle_99th': round(sh[989], 4), 'null_shuffle_mean': round(sum(sh) / len(sh), 4),
}
res['pass'] = S >= 0.50 and S > sh[-1] and S > S_wrong
json.dump(res, open(outp, 'w'), indent=1); print(json.dumps(res, indent=1))
