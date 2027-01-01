"""rule_test.py : does the first letter of a cover tell the first letter of its plain word?

values_before_rule.tsv     the 207 values that were fixed at 14:07 on 31 December 2026, before the order of the list was noticed
probable_before_rule.tsv   the 97 values that were only probable at that hour; the table of KEY.md was made without them
../key.json                the finished key (grade sure). Its rare values were chosen with the help of the order, so this line is no test
Left out of all: covers of one or two signs, endings, syllables, names of persons and lands.

Two counts. (1) For each initial of the covers the commonest initial of the plain words is taken; hits = covers that have it.
(2) RULE is the full table of KEY.md, made from the fixed values; hits = covers that fit it. In both the same values are then dealt out to the
same covers at random, 20,000 times."""
import collections, json, os, random, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
RULE = {'a': 't', 'b': 'aq', 'e': 'bu', 'f': 'c', 'g': 'd', 'h': 'e', 'j': 'f', 'l': 'gu', 'm': 'h', 'n': 'i', 'o': 'l', 'q': 'm', 'r': 'n', 's': 'o', 't': 'p', 'v': 'qa', 'x': 's', 'z': 'r'}

def initial(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower().replace('ç', 'z')) if not unicodedata.combining(c))
    return {'v': 'u', 'b': 'u', 'j': 'i', 'y': 'i'}.get(w[0], w[0])                # b = v = u and i = j = y, as the writer spells

def listed(name):
    return [tuple(l.rstrip('\n').split('\t')) for l in open(os.path.join(HERE, name), encoding='utf-8') if not l.startswith('#')][1:]

def final():
    K = json.load(open(os.path.join(HERE, '..', 'key.json'), encoding='utf-8'))['covers']; out = []
    for c, e in K.items():
        v = e['plain']
        if e['grade'] != 'sure' or len(c) < 3 or not c[0].isalpha() or not v or v[0] == '-' or len(v) < 2: continue
        if any(w[0].isupper() for w in v.split()) or v == 'vuestra señoría': continue
        out.append((c, v))
    return out

def hits(P):
    C = collections.defaultdict(collections.Counter)
    for c, i in P: C[c][i] += 1
    return sum(x.most_common(1)[0][1] for x in C.values()), C

def spread(s):
    m = sum(s) / len(s); return f'{m:.0f} ± {(sum((x - m) ** 2 for x in s) / len(s)) ** .5:.1f}, best of {len(s):,} {max(s)}'

if __name__ == '__main__':
    for name, V in (('fixed before the rule', listed('values_before_rule.tsv')), ('only probable before the rule', listed('probable_before_rule.tsv')), ('finished key', final())):
        P = [(c[0].lower(), initial(v)) for c, v in V]; h, C = hits(P); rng = random.Random(1); v = [i for _, i in P]; one = []; two = []
        for _ in range(20000):
            rng.shuffle(v); one.append(hits(zip([c for c, _ in P], v))[0]); two.append(sum(i in RULE.get(c, '') for (c, _), i in zip(P, v)))
        fit = [i in RULE.get(c, '') for c, i in P]
        print(f'{name}: {len(P)} covers; {h} have the commonest initial of their class ({h / len(P):.0%}), at random {spread(one)}; {sum(fit)} fit the full table ({sum(fit) / len(P):.0%}), at random {spread(two)}')
        if name.startswith('only'): continue
        print('   ' + '  '.join(f'{c}→' + '/'.join(f'{i}:{n}' for i, n in C[c].most_common(3)) for c in sorted(C)))
        print('   outside the table: ' + ' '.join(f'{c}={w}' for (c, w), ok in zip(V, fit) if not ok))
