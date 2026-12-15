#!/usr/bin/env python3
"""Held-out test of the vowel-consonant swap key for the Tittling postcard (catalogue 7263) on the three BLIND transcriptions.
Family F: each of a,e,i,o,u is swapped with one distinct consonant (reciprocal); every other letter stands for itself (2,441,880 keys).
Split (as in the earlier sweep): upper half = body words before the word that starts 'W...'; lower half = the rest (closing initials dropped).
Both directions are run: fit the best key of F (German 4-gram score) on one half, freeze it, decode the other half.
S = decoded test-half words (>= 2 letters) found in a German word list taken from the same corpus.
Controls per direction: 1000 random keys of F on the test half; 20 refits on letter-shuffled training halves; planted German text with 8% letter noise.
usage: python3 heldout_fit.py <folder with the five corpus texts>   (writes heldout_result_rerun.json next to this file;
the frozen output of the original run is heldout_result.json)
Corpus (Project Gutenberg, UTF-8, sha256 in NOTES.md): pg1998_zarathustra.txt, pg5323_effi_briest.txt,
pg5324_irrungen.txt, pg5325_treibel.txt, pg5326_stechlin.txt."""
import itertools, json, os, random, re, unicodedata, hashlib, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
VOW = 'aeiou'; CONS = [c for c in 'abcdefghijklmnopqrstuvwxyz' if c not in VOW]
def fold(s):
    s = s.lower().replace('ß', 'ss')
    s = unicodedata.normalize('NFD', s)
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')
def corpus():
    t = ''
    d = sys.argv[1]
    for f in sorted(os.listdir(d)):
        if f.endswith('.txt'): t += open(os.path.join(d, f), encoding='utf-8', errors='replace').read() + '\n'
    return fold(t)
TXT = corpus()
WORDS = set(w for w in re.findall(r'[a-z]+', TXT) if len(w) >= 2)
A = np.frombuffer(re.sub(r'[^a-z]', '', TXT).encode(), dtype=np.uint8).astype(np.int64) - 97
c4 = np.bincount(A[:-3] * 17576 + A[1:-2] * 676 + A[2:-1] * 26 + A[3:], minlength=26 ** 4).astype(np.float64) + 0.05
c3 = c4.reshape(17576, 26).sum(1, keepdims=True)
Q = np.log(c4.reshape(17576, 26) / c3).ravel()
def clean_tokens(lines):
    toks = []
    for ln in lines:
        for w in ln.split():
            w = re.sub(r'\[([^\]|]*)\|[^\]]*\]', r'\1', w)      # [x|y] -> x
            w = re.sub(r'[^A-Za-z]', '', w)
            if w: toks.append(w.lower())
    return toks
def load_witness(path):
    L = [l.rstrip('\n') for l in open(path, encoding='utf-8') if not l.startswith('#')]
    return L
def split_body(lines):
    """lines: salutation initials, body lines, closing initials.  Returns (fit tokens, reserve tokens)."""
    body = lines[1:]                      # drop 'A e g C'
    toks = []
    for ln in body: toks += ln.split()
    # closing initials: single capital letters at the very end
    while toks and re.fullmatch(r'[A-Z&]\.?', toks[-1]): toks.pop()
    k = next(i for i, w in enumerate(toks) if w.startswith('W'))
    return clean_tokens([' '.join(toks[:k])]), clean_tokens([' '.join(toks[k:])])
def witnesses():
    out = {}
    for tag, f in (('A_gemini', 'witness_A.txt'), ('B_gpt', 'witness_B.txt')):
        out[tag] = split_body(load_witness(os.path.join(HERE, f)))
    fit, res = [], []
    for ln in open(os.path.join(HERE, 'inventory.tsv'), encoding='utf-8'):
        k, v = ln.rstrip('\n').split('\t')
        (fit if k == 'fit' else res).extend(v.split())
    if res and res[-1] == 'drit': pass
    out['C_astra_inventory'] = (fit, res)
    return out
KEYS = None
def all_keys():
    global KEYS
    if KEYS is None:
        ks = []
        for cs in itertools.permutations(range(len(CONS)), 5):
            ks.append(cs)
        KEYS = np.array(ks, dtype=np.int8)
    return KEYS
def tables(keys):
    """keys: (K,5) consonant indices -> (K,26) substitution tables (cipher letter -> plain letter)."""
    K = len(keys); T = np.tile(np.arange(26, dtype=np.int64), (K, 1))
    ci = np.array([ord(c) - 97 for c in CONS])
    for j, v in enumerate(VOW):
        vi = ord(v) - 97; c = ci[keys[:, j]]
        T[np.arange(K), vi] = c; T[np.arange(K), c] = vi
    return T
def score_tables(T, text):
    x = np.array([ord(c) - 97 for c in text], dtype=np.int64)
    out = np.empty(len(T))
    for s in range(0, len(T), 20000):
        d = T[s:s + 20000][:, x]
        idx = d[:, :-3] * 17576 + d[:, 1:-2] * 676 + d[:, 2:-1] * 26 + d[:, 3:]
        out[s:s + 20000] = Q[idx].sum(1)
    return out / max(1, len(x) - 3)
def fit_key(tokens):
    keys = all_keys(); T = tables(keys)
    sc = score_tables(T, ''.join(tokens)); b = int(np.argmax(sc))
    return keys[b], float(sc[b])
def keystr(k): return ' '.join(f'{v}<->{CONS[int(c)]}' for v, c in zip(VOW, k))
def decode(tokens, k):
    T = tables(np.array([k]))[0]
    return [''.join(chr(97 + T[ord(c) - 97]) for c in w) for w in tokens]
def S(tokens, k): return sum(1 for w in decode(tokens, k) if len(w) >= 2 and w in WORDS)
def run_direction(tag, direction, train, test, rng):
    k, sc = fit_key(train)
    dec_train, dec_test = decode(train, k), decode(test, k)
    s_real = S(test, k); n_test = sum(1 for w in test if len(w) >= 2)
    lm_test = float(score_tables(tables(np.array([k])), ''.join(test))[0])
    idx = rng.sample(range(len(all_keys())), 1000); ck = all_keys()[idx]
    s_ctrl = [S(test, kk) for kk in ck]
    lm_ctrl = score_tables(tables(ck), ''.join(test))
    s_shuf = []
    for r in range(20):
        letters = list(''.join(train)); rng.shuffle(letters); it = iter(letters)
        sh = [''.join(next(it) for _ in w) for w in train]
        kk, _ = fit_key(sh); s_shuf.append(S(test, kk))
    rec = dict(direction=direction, train_tokens=train, test_tokens=test, key=keystr(k), train_score=sc, decoded_train=dec_train, decoded_test=dec_test,
        test_words_ge2=n_test, test_dictionary_words=s_real, test_dictionary_hits=[w for w in dec_test if len(w) >= 2 and w in WORDS],
        test_lm=lm_test, random_keys_S_max=int(max(s_ctrl)), random_keys_S_mean=float(np.mean(s_ctrl)), random_keys_ge_real=int(sum(x >= s_real for x in s_ctrl)),
        random_keys_lm_ge_real=int((lm_ctrl >= lm_test).sum()), random_keys_lm_max=float(lm_ctrl.max()),
        shuffled_train_S=s_shuf, shuffled_train_ge_real=int(sum(x >= s_real for x in s_shuf)))
    print(tag, direction, '|', keystr(k), '| test dict words', s_real, '/', n_test, '| random-key max', max(s_ctrl), 'ge', rec['random_keys_ge_real'], '| shuffled-train max', max(s_shuf), 'ge', rec['shuffled_train_ge_real'], flush=True)
    print('    train:', ' '.join(dec_train)); print('    test: ', ' '.join(dec_test), flush=True)
    return rec
def main():
    rng = random.Random(7263); out = {'family_size': int(len(all_keys())), 'word_list_size': len(WORDS), 'witnesses': {}}
    wit = witnesses()
    for tag, (upper, lower) in wit.items():
        out['witnesses'][tag] = dict(upper_to_lower=run_direction(tag, 'fit upper half, test lower half', upper, lower, rng),
                                     lower_to_upper=run_direction(tag, 'fit lower half, test upper half', lower, upper, rng))
    # planted control: independent German text, random key of the family, 8% random letter substitutions, both directions
    sents = [s for s in re.split(r'[.!?]', TXT[len(TXT) // 2:]) if 150 < len(s) < 400]
    upA, loA = wit['A_gemini']
    planted = []
    for trial in range(5):
        src = re.findall(r'[a-z]+', rng.choice(sents) + ' ' + rng.choice(sents))
        pk = all_keys()[rng.randrange(len(all_keys()))]
        Tinv = tables(np.array([pk]))[0]
        enc = [''.join(chr(97 + Tinv[ord(c) - 97]) for c in w) for w in src]
        noisy = [''.join((rng.choice('abcdefghijklmnopqrstuvwxyz') if rng.random() < 0.08 else c) for c in w) for w in enc]
        cut = len(noisy) * len(upA) // (len(upA) + len(loA))
        for name, tr, te, truth in (('upper_to_lower', noisy[:cut], noisy[cut:], src[cut:]), ('lower_to_upper', noisy[cut:], noisy[:cut], src[:cut])):
            kk, _ = fit_key(tr)
            planted.append(dict(trial=trial, direction=name, true_key=keystr(pk), fitted_key=keystr(kk), pairs_recovered=int((kk == pk).sum()),
                                test_words=len(te), test_exact=sum(x == y for x, y in zip(decode(te, kk), truth))))
            print('planted', planted[-1], flush=True)
    out['planted'] = planted
    json.dump(out, open(os.path.join(HERE, 'heldout_result_rerun.json'), 'w'), indent=1, ensure_ascii=False)
if __name__ == '__main__':
    main()
