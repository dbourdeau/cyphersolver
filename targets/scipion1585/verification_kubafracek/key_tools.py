"""Build the key from George Lasry's runs, decipher our blind transcription, test on held-out text.

Usage (from the repository root, PYTHONUTF8=1):
  python targets/scipion1585/verification_kubafracek/key_tools.py build   -> key_from_lasry_runs.tsv
  python targets/scipion1585/verification_kubafracek/key_tools.py decipher -> decipherment_fr4696.txt
  python targets/scipion1585/verification_kubafracek/key_tools.py test    -> prints held-out scores and controls
Deterministic: the shuffle control uses a fixed seed.
"""
import collections, random, re, sys
from pathlib import Path

D = Path(__file__).resolve().parent
TRANS = D / 'blind_transcription_fr4696.txt'
NOMEN = {  # nomenclature entries taken from Lasry's key image (lasry/report/images/key_1.png), written in our token form
    '[47-]': 'Re di Spagna', '[32]': 'Papa', '[31-]': 'Nuntio', '[30-]': 'come', '[28-]': 'che', '[44.]': 'amicitia',
}
NORM = {'v': 'u'}  # u and v are one letter


def lines():
    out = {}
    for raw in TRANS.read_text(encoding='utf-8').splitlines():
        if not raw or raw[0] in '#@':
            continue
        lid, rest = raw.split(' ', 1)
        rest = re.sub(r'\{[^}]*\}', ' ', rest)
        out[lid] = [t.rstrip('?') if len(t) > 1 and not t.startswith('[') else t for t in rest.split()]
    return out


def read_align(name):
    rows = []
    for raw in (D / name).read_text(encoding='utf-8').splitlines():
        if not raw or raw.startswith('#'):
            continue
        lid, c, p = raw.split('\t')
        c, p = c.split(), p.split()
        assert len(c) == len(p), (lid, c, p)
        rows.append((lid, c, p))
    return rows


def check_spans(rows, L):
    for lid, c, p in rows:
        toks = L[lid]
        if not any(toks[i:i + len(c)] == c for i in range(len(toks) - len(c) + 1)):
            raise SystemExit(f'span not found in {lid}: {" ".join(c)}')


def n(x):
    return NORM.get(x, x)


def build():
    L = lines(); rows = read_align('lasry_runs_alignment.tsv'); check_spans(rows, L)
    votes = collections.defaultdict(collections.Counter)
    for lid, c, p in rows:
        for t, u in zip(c, p):
            if u != '?':
                votes[t][n(u)] += 1
    out = ['token\tvalue\tvotes\tagainst\tnote']
    for t in sorted(votes):
        (v, k), = votes[t].most_common(1)
        against = sum(votes[t].values()) - k
        note = '; '.join(f'{x}:{y}' for x, y in votes[t].items() if x != v)
        out.append(f'{t}\t{v}\t{k}\t{against}\t{note}')
    for t, v in NOMEN.items():
        out.append(f'{t}\t{v}\t0\t0\tnomenclature, from Lasry key image')
    (D / 'key_from_lasry_runs.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print(f'{len(votes)} signs valued from {sum(len(c) for _, c, _ in rows)} run tokens')


def key():
    k = {}
    for raw in (D / 'key_from_lasry_runs.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        t, v = raw.split('\t')[:2]
        k[t] = v
    return k


def decipher():
    K = key(); L = lines(); out = []; tot = hit = 0
    for lid, toks in L.items():
        s = []
        for t in toks:
            tot += 1
            if t in K:
                hit += 1; v = K[t]
                s.append(f'[{v}]' if len(v) > 2 and t.startswith('[') else v)
            else:
                s.append('?' if not t.startswith('[') else '{' + t[1:-1] + '}')
        out.append(f'{lid}\t{"".join(s)}')
    hdr = (f'# Deterministic decipherment of blind_transcription_fr4696.txt with key_from_lasry_runs.tsv (cipher tokens only,\n'
           f'# clear text left out). ? = sign with no value in the key; {{n}} = code group with no value. {hit}/{tot} tokens valued.\n')
    (D / 'decipherment_fr4696.txt').write_text(hdr + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print(f'{hit}/{tot} cipher tokens have a value')


def score(K, rows):
    ok = tot = cov = 0
    for lid, c, p in rows:
        for t, u in zip(c, p):
            if u == '?':
                continue
            tot += 1
            if t in K:
                cov += 1
                ok += n(K[t]) == n(u)
    return ok, cov, tot


def test():
    K = {t: v for t, v in key().items() if not t.startswith('[')}
    L = lines()
    for name in ('gloss_alignment_5r.tsv',):
        rows = read_align(name); check_spans(rows, L)
        ok, cov, tot = score(K, rows)
        print(f'held out, f. 5r against the period gloss: {ok}/{cov} valued signs agree ({ok/cov:.1%}); {cov}/{tot} gloss letters covered')
        rng = random.Random(1585); vals = list(K.values()); best = 0; ge = 0; N = 10000; acc = []
        for _ in range(N):
            rng.shuffle(vals); S = dict(zip(K.keys(), vals))
            o, _, _ = score(S, rows); acc.append(o); best = max(best, o); ge += o >= ok
        acc.sort()
        print(f'  matched shuffled keys (same signs, values permuted, n={N}): median {acc[N//2]}/{cov}, max {best}/{cov}, '
              f'shuffles >= real: {ge}')
    # cross-check inside Lasry's runs: build from 62r only, test on 62v, and the other way
    rows = read_align('lasry_runs_alignment.tsv')
    for a, b in (('62r', '62v'), ('62v', '62r')):
        votes = collections.defaultdict(collections.Counter)
        for lid, c, p in rows:
            if lid.startswith(a):
                for t, u in zip(c, p):
                    if u != '?':
                        votes[t][n(u)] += 1
        Ka = {t: v.most_common(1)[0][0] for t, v in votes.items()}
        ok, cov, tot = score(Ka, [r for r in rows if r[0].startswith(b)])
        print(f'key from {a} runs only, tested on {b} runs: {ok}/{cov} agree ({ok/cov:.1%}), {cov}/{tot} covered')


if __name__ == '__main__':
    {'build': build, 'decipher': decipher, 'test': test}[sys.argv[1]]()
