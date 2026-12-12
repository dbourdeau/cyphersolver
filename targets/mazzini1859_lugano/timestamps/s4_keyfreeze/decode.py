#!/usr/bin/env python3
"""R3-019 frozen decoder + controls v1.0 (verse book cipher: Roman numeral = key line, Arabic = letter position).
Usage:
  python3 -I decode.py heldout <key.txt> <CT_heldout.txt>
  python3 -I decode.py bare <key.txt> <CT_bare.txt> <bigram_train.txt>
Letters only (accents stripped, apostrophes/spaces ignored). Out-of-range position -> '?'.
Held-out score = sum over scored words of difflib matching letters(decoded, editors' word) / sum of editors' letters.
Bare statistic = mean log10 bigram probability (add-one, 26 letters) over adjacent decoded letter pairs within words.
Controls: 5,000 key shuffles (permute the letters of the key, line lengths kept) at seeds 20261112 and 7;
          5,000 ciphertext shuffles (permute the order of (line,pos) tokens within the passage, word sizes kept).
Rank = 1 + number of shuffles scoring >= the real score.
"""
import sys, re, random, math, unicodedata, difflib, collections

ROM = {'I':1,'II':2,'III':3,'IV':4,'V':5,'VI':6,'VII':7,'VIII':8,'IX':9,'X':10,'XI':11,'XII':12,'XIII':13,'XIV':14,'XV':15}

def letters(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z')

def load_key(p):
    return [letters(l) for l in open(p, encoding='utf-8') if l.strip()]

def parse(ct):
    """ct string -> list of words; each word = list of (line,pos). Line persists across words."""
    words, line = [], None
    for w in re.split(r'—', ct):
        cur = []
        for t in re.findall(r'[IVX]+|\d+', w):
            if t in ROM: line = ROM[t]
            else: cur.append((line, int(t)))
        if cur: words.append(cur)
    return words

def dec(word, key):
    out = ''
    for ln, p in word:
        if ln is None or ln > len(key) or p > len(key[ln - 1]): out += '?'
        else: out += key[ln - 1][p - 1]
    return out

def shuffled_key(key, rng):
    flat = list(''.join(key)); rng.shuffle(flat)
    out, i = [], 0
    for k in key: out.append(''.join(flat[i:i + len(k)])); i += len(k)
    return out

def heldout_score(items, key):
    num = den = 0
    for ct, ed in items:
        d = ''.join(dec(w, key) for w in parse(ct))
        sm = difflib.SequenceMatcher(None, d, ed, autojunk=False)
        num += sum(b.size for b in sm.get_matching_blocks()); den += len(ed)
    return num, den

def bigram_model(path):
    txt = letters(open(path, encoding='utf-8', errors='replace').read()[:3_000_000])
    c = collections.Counter(zip(txt, txt[1:])); u = collections.Counter(txt)
    return lambda a, b: math.log10((c[(a, b)] + 1) / (u[a] + 26))

def bare_stat(words, key, lp):
    s = n = 0
    for w in words:
        d = dec(w, key)
        for a, b in zip(d, d[1:]):
            if a != '?' and b != '?': s += lp(a, b); n += 1
    return s / n if n else -9

def main():
    mode, key = sys.argv[1], load_key(sys.argv[2])
    print('key lines', len(key), [len(k) for k in key])
    if mode == 'heldout':
        items, show = [], []
        for l in open(sys.argv[3], encoding='utf-8'):
            if l.startswith('#') or not l.strip(): continue
            f = l.rstrip('\n').split('\t')
            d = ''.join(dec(w, key) for w in parse(f[1]))
            show.append((f[0], f[1], d, f[2], 'KEYBUILD' if len(f) > 3 else ''))
            if len(f) <= 3: items.append((f[1], f[2]))
        for s in show: print('\t'.join(s))
        num, den = heldout_score(items, key)
        print(f'HELD-OUT letters matched {num} / {den} = {num/den:.4f}')
        for seed in (20261112, 7):
            rng = random.Random(seed); ge = 0; best = 0
            for _ in range(5000):
                n2, _d = heldout_score(items, shuffled_key(key, rng)); ge += n2 >= num; best = max(best, n2)
            print(f'key shuffles seed {seed}: {ge} of 5000 >= real; best shuffle {best}/{den}; rank {ge+1}')
            rng = random.Random(seed); ge = 0; best = 0
            for _ in range(5000):
                sh = []
                for ct, ed in items:
                    toks = [t for w in parse(ct) for t in w]; rng.shuffle(toks)
                    sh.append((toks, ed))
                n2 = 0
                for toks, ed in sh:
                    d = dec(toks, key); sm = difflib.SequenceMatcher(None, d, ed, autojunk=False)
                    n2 += sum(b.size for b in sm.get_matching_blocks())
                ge += n2 >= num; best = max(best, n2)
            print(f'ciphertext shuffles seed {seed}: {ge} of 5000 >= real; best shuffle {best}/{den}; rank {ge+1}')
    else:
        ct = ' '.join(l.strip() for l in open(sys.argv[3], encoding='utf-8') if not l.startswith('#'))
        words = parse(ct)
        lp = bigram_model(sys.argv[4])
        print('groups', sum(len(w) for w in words), 'words', len(words))
        for w in words: print(' '.join(f'{a}.{b}' for a, b in w), '->', dec(w, key))
        real = bare_stat(words, key, lp)
        print(f'BARE bigram statistic real {real:.4f}')
        for seed in (20261112, 7):
            rng = random.Random(seed)
            ks = [bare_stat(words, shuffled_key(key, rng), lp) for _ in range(5000)]
            rng = random.Random(seed); cs = []
            for _ in range(5000):
                toks = [t for w in words for t in w]; rng.shuffle(toks)
                it = iter(toks); sw = [[next(it) for _ in w] for w in words]
                cs.append(bare_stat(sw, key, lp))
            print(f'seed {seed}: key shuffles >= real {sum(x >= real for x in ks)} (max {max(ks):.4f}); '
                  f'ciphertext shuffles >= real {sum(x >= real for x in cs)} (max {max(cs):.4f}); ranks {1+sum(x>=real for x in ks)}, {1+sum(x>=real for x in cs)}')

if __name__ == '__main__':
    main()
