"""Settled 30 Mar cipher, v2: pivot = T1 copy B (T1 names signs more finely: #tl, t^, ...).
Comparison key: '?' dropped, '^' dropped on digits, #inf->x, #tl/#sbar->f, 0->o, z->t (T2's z = T1's 2^/t^ zone).
Output token: T1B's own token (cleaned) unless the other three readers agree on another comparison value."""
import sys, os, difflib, collections, re
sys.path.insert(0, os.path.dirname(__file__))
from load import load
def clean(t):
    t = t.replace('?', '')
    if re.fullmatch(r'~?\d+\^?', t):
        t = t.replace('^', '')
    t = t.replace('~0', '~o')
    if t == '0': t = 'o'
    return t
def cmpk(t):
    t = clean(t).replace('#inf', 'x').replace('#tl', 'f').replace('#sbar', 'f').replace('^', '')
    return t
def main():
    base = sys.argv[1]
    def seq(p):
        return [(clean(t), loc) for t, loc in load(p) if not t.startswith('{') and t not in ('.', ',', '=', '-')]
    R = {k: seq(f'{base}/helper_{k[:2]}/copy{k[2]}.tsv') for k in ('T1B', 'T2B', 'T1A', 'T2A')}
    P = R['T1B']
    votes = [dict(T1B=P[i][0]) for i in range(len(P))]
    for k in ('T2B', 'T1A', 'T2A'):
        S = R[k]
        sm = difflib.SequenceMatcher(None, [cmpk(x[0]) for x in P], [cmpk(x[0]) for x in S], autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
                for d in range(i2 - i1):
                    votes[i1 + d][k] = S[j1 + d][0]
    out = open(f'{base}/settle/consensus_v2.tsv', 'w')
    out.write('pos\tloc_T1copyB\tsettled\tT1B\tT2B\tT1A\tT2A\tflag\n')
    stats = collections.Counter()
    for i, v in enumerate(votes):
        piv = v['T1B']
        others = [cmpk(v[k]).lstrip('~') for k in ('T2B', 'T1A', 'T2A') if k in v and v[k] not in ('[lost]', '??')]
        pb = cmpk(piv).lstrip('~')
        tok = piv; flag = ''
        if piv in ('[lost]', '??') and others:
            c = collections.Counter(others).most_common(1)[0][0]
            src = [v[k] for k in ('T2B', 'T1A', 'T2A') if k in v and cmpk(v[k]).lstrip('~') == c][0]
            tok = src; flag = 'pivot_lost'
        elif len(others) == 3 and len(set(others)) == 1 and others[0] != pb:
            src = v['T2B'] if cmpk(v['T2B']).lstrip('~') == others[0] else v['T1A']
            tok = ('~' if piv.startswith('~') else '') + clean(src).lstrip('~'); flag = 'overruled'
        elif others and any(o != pb for o in others):
            flag = 'disputed'
        # strike vote
        sv = [cmpk(v[k]).startswith('~') for k in v if v[k] not in ('[lost]', '??')]
        ns, nn = sum(sv), len(sv) - sum(sv)
        st = tok.startswith('~')
        if ns > nn and not st: tok = '~' + tok; flag += ' strike+'
        if nn > ns and st: tok = tok[1:]; flag += ' strike-'
        if ns == nn and len(sv) > 1: flag += ' striketie'
        stats[flag.strip() or 'ok'] += 1
        out.write(f'{i}\t{P[i][1]}\t{tok}\t' + '\t'.join(v.get(k, '') for k in ('T1B', 'T2B', 'T1A', 'T2A')) + f'\t{flag.strip()}\n')
    print(len(P), dict(stats))
if __name__ == '__main__':
    main()
