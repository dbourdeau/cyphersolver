#!/usr/bin/env python3
"""measure_pisany.py - ONE held-out measurement of Nevers key no. 46 on Pisany's letter (Verona, 13 Jan 1593,
second expedition, BnF fr. 3983 f. 13r-v), against the office's interlinear decipherment of the same figures.

    python3 -I tools/measure_pisany.py gel/key46.txt gel/CT-f13.txt gel/REF-f13.txt 1593

CT conventions = decode46.py (dbourdeau/cyphersolver targets/nevers1593): two-digit group; '_' barred (series B);
':' two dots (series D); 'o+' Monsieur; '?' illegible glyph; '#' starts a comment; '[x]' clear text inside the cipher
(dropped from the measure). Fixed before any decoding (PREREG.md):
  * an unmarked SINGLE digit (1 .. 9, 0) is a null (key no. 45 convention, Gondi 22 Sept 1593); N series = null;
  * an unmarked two-digit group: alphabet value if it has one, else P-series word, else null if N, else miss;
  * '_' -> B word, ':' -> D name; a missing value or '?' gives nothing (counts as a miss).
Normalisation (both sides): lower case, accents removed, j->i, v->u, y->i, keep a-z only.
Score S = difflib ratio 2M/(|dec|+|ref|) (SequenceMatcher, autojunk off) = character agreement.
Controls: 200 keys, seed given; inside each series (A, B, D, P) the values are permuted among that series' figures.
PASS iff S >= 0.85 AND S >= best control + 0.30 AND >= 250 cipher groups (else NOT MEASURABLE).
Word agreement (share of reference words of >= 3 letters found in the decoded stream, in order) reported, not decisive.
"""
import difflib, random, re, sys, unicodedata, json, hashlib


def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        line = line.split('#')[0].rstrip('\n')
        if not line.strip():
            continue
        parts = line.split('\t')
        if len(parts) < 3:
            continue
        ser, fig, val = parts[0].strip(), parts[1].strip(), parts[2].strip()
        key.setdefault((ser, fig), val)
    return key


def norm(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    s = s.replace('j', 'i').replace('v', 'u').replace('y', 'i')
    return re.sub(r'[^a-z]', '', s)


def tokens(path):
    out = []
    for line in open(path, encoding='utf-8'):
        line = line.split('#')[0]
        line = re.sub(r'\[[^\]]*\]', ' ', line)
        out += line.split()
    return out


def decode(toks, key):
    res = []
    for t in toks:
        if t == 'o+':
            res.append('monsieur'); continue
        m = re.fullmatch(r'(\d+)([_:]?)', t)
        if not m:
            continue  # '?' or unreadable
        fig, mark = str(int(m.group(1))), m.group(2)
        if mark == '_':
            res.append(key.get(('B', fig), '')); continue
        if mark == ':':
            res.append(key.get(('D', fig), '')); continue
        if len(m.group(1)) == 1:
            continue  # unmarked single digit = null
        if ('A', fig) in key:
            res.append(key[('A', fig)])
        elif ('P', fig) in key:
            res.append(key[('P', fig)])
    return norm(''.join(res))


def score(dec, ref):
    sm = difflib.SequenceMatcher(None, dec, ref, autojunk=False)
    m = sum(b.size for b in sm.get_matching_blocks())
    return 2 * m / (len(dec) + len(ref)) if dec or ref else 0.0


def word_agreement(dec, ref_words):
    pos, hit = 0, 0
    for w in ref_words:
        i = dec.find(w, pos)
        if i != -1:
            hit += 1; pos = i + len(w)
    return hit / len(ref_words) if ref_words else 0.0


def shuffled(key, rng):
    k2 = dict(key)
    for ser in ('A', 'B', 'D', 'P'):
        figs = sorted([f for (s, f) in key if s == ser], key=lambda x: int(x) if x.isdigit() else 0)
        vals = [key[(ser, f)] for f in figs]
        rng.shuffle(vals)
        for f, v in zip(figs, vals):
            k2[(ser, f)] = v
    return k2


def main():
    keyp, ctp, refp, seed = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    key = load_key(keyp)
    toks = tokens(ctp)
    n_groups = sum(1 for t in toks if re.fullmatch(r'\d+[_:]?|o\+', t))
    raw_ref = open(refp, encoding='utf-8').read()
    raw_ref = '\n'.join(l.split('#')[0] for l in raw_ref.splitlines())
    raw_ref = re.sub(r'‹[^›]*›', ' ', raw_ref)
    ref = norm(raw_ref)
    ref_words = [norm(w) for w in raw_ref.split() if len(norm(w)) >= 3]
    dec = decode(toks, key)
    s = score(dec, ref)
    rng = random.Random(seed)
    ctrl = [score(decode(toks, shuffled(key, rng)), ref) for _ in range(200)]
    best = max(ctrl)
    if n_groups < 250:
        verdict = 'NOT MEASURABLE (fewer than 250 groups)'
    else:
        verdict = 'PASS' if (s >= 0.85 and s >= best + 0.30) else 'FAIL'
    out = {
        'files': {p: hashlib.sha256(open(p, 'rb').read()).hexdigest() for p in (keyp, ctp, refp)},
        'groups': n_groups, 'len_dec': len(dec), 'len_ref': len(ref),
        'S_char_agreement': round(s, 4), 'controls_n': len(ctrl), 'control_max': round(best, 4),
        'control_mean': round(sum(ctrl) / len(ctrl), 4), 'margin': round(s - best, 4),
        'word_agreement_reported_not_decisive': round(word_agreement(dec, ref_words), 4),
        'threshold': 'S >= 0.85 and S >= best control + 0.30, >= 250 groups', 'verdict': verdict,
        'decoded': dec,
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
