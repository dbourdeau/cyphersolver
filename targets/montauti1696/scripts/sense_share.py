"""sense_share.py N... : how much of the strict count rests on choices made with the sense in view.
For each read word of the written-out division: (a) 'spacing' if the word is not read under the blind transcribers' own
spacing (strict.py, which allows either rule reading of a dot), i.e. it needs a division the reader chose; (b) 'dot' if one of
its numbers uses a dotted figure (the rules give two readings of a dot; the reader chose).
usage: python3 scripts/sense_share.py N... > words.tsv (the table; the totals go to the screen)"""
import sys, os, collections
args = [int(a) for a in sys.argv[1:]]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import divide as D, strict as S, strict2 as T
out = sys.stdout; out.write('letter\tword_no\tword\tkind\tnumbers\n')
tot = collections.Counter()
for no in args:
    files = [os.path.join(S.TRANS, f + '.txt') for f in S.LETTER_FOLIOS[no]]
    A = {(no, i): s for i, (w, s) in enumerate(S.count(no, files, S.LETTERS))}
    st, _ = T.stream(files)
    units, pub, ws, status = D.letter(no, files)
    ops, owner, J = D.LAST_OPS, D.LAST_OWNER, D.LAST_J
    dotted = collections.defaultdict(bool); nums = collections.defaultdict(list)
    for x, ((op, i0, i1, info), j) in enumerate(zip(ops, J)):
        if op not in ('m', 'dbl') or i0 >= len(owner): continue
        nj = J[x + 1] if x + 1 < len(J) else len(st)
        k = owner[i0] if op == 'm' else owner[i0 - 1]
        seg = st[j:nj]; nums[k].append(str(info))
        if any(it[0] == 'd' and it[2] for it in seg) or (nj < len(st) and st[nj][0] == 'd' and st[nj][2]): dotted[k] = True
    c = collections.Counter()
    for k, w in enumerate(ws):
        if status[k] != 'read': continue
        c['read'] += 1
        spacing = A.get((no, k)) != 'read'
        kind = 'spacing' if spacing else ('dot' if dotted[k] else '')
        if kind:
            c[kind] += 1; out.write(f'{no}\t{k}\t{w}\t{kind}\t{" ".join(nums[k])}\n')
    W = len(ws)
    print(f"{no}\twords {W}\tread {c['read']}\tspacing {c['spacing']}\tdot {c['dot']}\twithout spacing {c['read'] - c['spacing']} ({100 * (c['read'] - c['spacing']) / W:.1f}%)\twithout both {c['read'] - c['spacing'] - c['dot']} ({100 * (c['read'] - c['spacing'] - c['dot']) / W:.1f}%)", flush=True, file=sys.stderr)
    tot['W'] += W; tot['read'] += c['read']; tot['spacing'] += c['spacing']; tot['dot'] += c['dot']
print(f"ALL\twords {tot['W']}\tread {tot['read']} ({100 * tot['read'] / tot['W']:.2f}%)\twithout spacing choices {tot['read'] - tot['spacing']} ({100 * (tot['read'] - tot['spacing']) / tot['W']:.2f}%)\twithout spacing or dot choices {tot['read'] - tot['spacing'] - tot['dot']} ({100 * (tot['read'] - tot['spacing'] - tot['dot']) / tot['W']:.2f}%)", file=sys.stderr)
