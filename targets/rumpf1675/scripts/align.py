"""Take the key from the clear copy of the time: python3 -I -B align.py ../transcription.txt
The plaintext below is known beforehand, so this is a fit, not a test. Prints key.tsv; counts go to stderr."""
import collections, re, sys
SPLIT = {'862': ['8', '62'], '1618': ['16', '18'], '7719': ['77', '19'], '7017': ['70', '17']}
PLAIN = """t a r r i v e e r d e b o o d e m e t d e s e c r e e t e <resolutie> d i e <haer_ho:_mo:>
o p <10> o c t o b [blot] r i s m y t e <la> e t e n <aff> g a e n
<den_Staet> m y n u y t e r s t b e s t d o e n o m h e m m e t s a t i s f a c t o i r
b e s c h y t t e r u g g e t e d o e n k e e r e n""".split()

def groups(path):
    out = []
    for l in open(path, encoding='utf-8'):
        if l.startswith('#'): continue
        l = re.sub(r'\{[^}]*\}', ' ', l.split(' ', 1)[1])
        for g in l.split(): out += SPLIT.get(g, [g])
    return out

if __name__ == '__main__':
    G = groups(sys.argv[1]); assert len(G) == len(PLAIN), (len(G), len(PLAIN))
    m = collections.defaultdict(collections.Counter)
    for g, p in zip(G, PLAIN):
        if g != '[blot]': m[int(g)][p] += 1
    print('code\tvalue\ttimes\tnote')
    for k in sorted(m):
        v = sorted(m[k].items(), key=lambda x: (-x[1], len(x[0]) > 1))  # on a tie the letter comes first
        note = '; '.join(f'also {b.strip("<>").replace("_", " ")} ({n}x)' for b, n in v[1:])
        if k == 77: note = 'outside the block of t (68-70); likely slip'
        print(f'{k}\t{v[0][0].strip("<>").replace("_", " ")}\t{sum(m[k].values())}\t{note or "-"}')
    n = sum(sum(c.values()) for c in m.values())
    rep = {k: c for k, c in m.items() if sum(c.values()) > 1}
    print(f'{n} groups, {len(m)} different; codes over 100: {sum(k > 100 for k in m)}; '
          f'{len(rep)} numbers occur more than once ({sum(sum(c.values()) for c in rep.values())} groups), '
          f'{sum(len(c) == 1 for c in rep.values())} of them with one value throughout', file=sys.stderr)
