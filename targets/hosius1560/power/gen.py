"""Power test: encipher real Latin passages of Hosius's 1560 letters (Nuntiaturberichte II,1, archive.org OCR;
not the cipher letter) into about 157 figures under each hypothesis the work/ solvers model.
Writes inputs/<hyp>_<passage>.txt (solver input, same format as transcription.txt) and inputs/<hyp>_<passage>.json
(plaintext, key, figure count). Usage: python gen.py"""
import os, re, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
DJVU = os.path.join(HERE, 'djvu.txt')  # OCR text of archive.org nuntiaturberich00kommgoog, not in the repository
ALPHA = 'abcdefghilmnopqrstuxz'
# start lines (1-based) in djvu.txt; letters of Hosius to Pius IV / Borromeo, May-June 1560, not no. 4b (the cipher letter)
PASSAGES = {
    'P1': 5912,   # 2 May 1560 (no. 4a): Post pedum oscula beatorum ...
    'P2': 5934,   # same letter: Wasserburgo plus quam uno die ...
    'P3': 6379,   # 13 May 1560: heri mecum coenavit ...
    'P4': 7158,   # 1 June 1560: Quater iam alloquendi ...
    'P5': 7168,   # same letter: quo die primum in hanc civitatem appuleram ...
    'P6': 7524,   # 5 June 1560 to Borromeo: Literae meae, de quibus meminit ...
}

def clean(start, n):
    raw = open(DJVU, encoding='utf-8').read().split('\n')[start - 1:start + 60]
    s = ' '.join(raw)
    s = re.sub(r'-\s+', '', s)                      # rejoin hyphenated words
    toks = [t for t in s.split() if re.fullmatch(r"[A-Za-z]+[.,;:!?)]*", t)]   # drop OCR'd abbreviations (S* V., M'**)
    t = ''.join(toks).lower()
    t = t.translate(str.maketrans('jvkyw', 'iuciu'))
    t = ''.join(c for c in t if c in ALPHA)
    return t[:n]

def lines_of(tokens, nlines=5):
    k = len(tokens); cuts = [round(i * k / nlines) for i in range(nlines + 1)]
    return [''.join(tokens[cuts[i]:cuts[i + 1]]) for i in range(nlines)]

def add_nulls(tokens, null, target, rng):
    tokens = tokens[:]
    while sum(len(t) for t in tokens) < target:
        tokens.insert(rng.randrange(len(tokens) + 1), null)
    return tokens

def digits_wo(null): return [d for d in '0123456789' if d != null]

FREQ = {}
def letter_freq(texts):
    from collections import Counter
    c = Counter(''.join(texts)); tot = sum(c.values())
    return {a: c[a] / tot for a in ALPHA}

def hyp_a(plain, rng, freq):
    """free two-figure homophones (no column structure), one null figure; numbers avoid the null digit."""
    null = rng.choice('0123456789'); D = digits_wo(null)
    nums = [a + b for a in D for b in D]; rng.shuffle(nums)
    nh = {a: 1 for a in ALPHA}
    for a in sorted(ALPHA, key=lambda x: -freq[x])[:10]:
        nh[a] = 3 if freq[a] > 0.08 else 2
    key = {}; i = 0
    for a in ALPHA:
        key[a] = nums[i:i + nh[a]]; i += nh[a]
    toks = [rng.choice(key[c]) for c in plain]
    return toks, {'null': null, 'key': key, 'numbers_used': i}

def column_key(rng):
    """Delfino-type design: alphabet in vowel-headed groups, each group down one units-digit column, tens digits
    consecutive from a start (skipping the null digit); the null digit occurs in no number."""
    null = rng.choice('0123456789'); D = digits_wo(null)
    groups = ['abcd', 'efgh', 'ilmn', 'opqrst', 'uxz']
    cols = rng.sample(D, len(groups))
    key = {}
    for g, u in zip(groups, cols):
        t = rng.randrange(10)
        for a in g:
            while str(t) == null: t = (t + 1) % 10
            key[a] = str(t) + u; t = (t + 1) % 10
    single = {g[0]: u for g, u in zip(groups, cols) if g[0] in 'eiou'}
    return null, key, single

def hyp_a2(plain, rng, freq):
    """column-rule key (Meister's 1560s keys), every letter two figures, one null figure."""
    null, key, single = column_key(rng)
    return [key[c] for c in plain], {'null': null, 'key': key}

def hyp_b(plain, rng, freq):
    """Delfino-type: column key plus single-figure vowels e i o u (the column digit), used 60% of the time; null."""
    null, key, single = column_key(rng)
    toks = [single[c] if c in single and rng.random() < 0.6 else key[c] for c in plain]
    return toks, {'null': null, 'key': key, 'single': single}

def hyp_c(plain, rng, freq):
    """Elio-type polyphony: each figure 1-9 stands for 2-3 letters (all 21 letters), 0 a null."""
    lets = list(ALPHA); rng.shuffle(lets)
    sizes = [2] * 6 + [3] * 3; rng.shuffle(sizes)
    assign = {}; i = 0
    for d, s in zip(range(1, 10), sizes):
        for a in lets[i:i + s]: assign[a] = str(d)
        i += s
    return [assign[c] for c in plain], {'null': '0', 'assign': assign}

# letters per passage so that the text comes to about 157 figures with some nulls
SPEC = {'a': (hyp_a, 70), 'a2': (hyp_a2, 70), 'b': (hyp_b, None), 'c': (hyp_c, 140)}

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'inputs'), exist_ok=True)
    full = {p: clean(s, 400) for p, s in PASSAGES.items()}
    freq = letter_freq(full.values())
    for h, (fn, n) in SPEC.items():
        for p in PASSAGES:
            rng = random.Random(f'{h}-{p}')
            if n is None:      # hyp b: take letters until the figures reach ~145, nulls make up the rest
                for L in range(60, 120):
                    r2 = random.Random(f'{h}-{p}')
                    toks, info = fn(full[p][:L], r2, freq)
                    if sum(len(t) for t in toks) >= 145: break
                rng = r2; plain = full[p][:L]
            else:
                plain = full[p][:n]; toks, info = fn(plain, rng, freq)
            toks = add_nulls(toks, info['null'], 157, rng)
            body = lines_of(toks)
            nfig = sum(len(l) for l in body)
            base = os.path.join(HERE, 'inputs', f'{h}_{p}')
            open(base + '.txt', 'w', encoding='utf-8').write('# synthetic power-test input\n' + '\n'.join(body) + '\n')
            json.dump(dict(info, hyp=h, passage=p, plain=plain, letters=len(plain), figures=nfig), open(base + '.json', 'w'), indent=1)
            print(h, p, len(plain), nfig, plain[:50])
