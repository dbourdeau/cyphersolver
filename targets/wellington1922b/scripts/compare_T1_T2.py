import sys, difflib
sys.path.insert(0, sys.argv[1])
from signs import load, signs
t1, t2 = load(sys.argv[2]), load(sys.argv[3])
for L in ('L3', 'L4', 'L5'):
    for ink in ('red', 'nonred'):
        def seq(rows):
            out = []
            for r in rows:
                if not r[0].startswith(L): continue
                isred = 'red' in r[5].lower() and not (L == 'L4')
                if (ink == 'red') != isred: continue
                for s in signs(r[4]): out.append((s, r[0]))
            return out
        a, b = seq(t1), seq(t2)
        sm = difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], autojunk=False)
        same = sum(m.size for m in sm.get_matching_blocks())
        print(f'{L} {ink}: T1 {len(a)} signs, T2 {len(b)} signs, matched {same}')
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != 'equal':
                ctx = ' '.join(x[0] for x in a[max(0,i1-3):i1])
                print(f'  {op}: T1 {[x[0] for x in a[i1:i2]]} ({a[i1][1] if i1<len(a) else a[-1][1]}) | T2 {[x[0] for x in b[j1:j2]]} ({b[j1][1] if j1<len(b) else b[-1][1]})  after: {ctx}')
