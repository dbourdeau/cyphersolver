"""The letter of 2 Jan 1675 survives in two copies (Mss/2409 no. 144, and no. 156, the duplicate). This counts its text once.
Each copy is judged on its own by judge.py (a word counts only if the key gives it from the groups of that copy). The halves of a
word broken at a line end are joined (the word is read if both halves are). The two word lists are then lined up in order, and a
word counts as read if it is read in at least one copy. A stretch the two lists do not share is counted as it stands.
Usage (from the target folder): python3 -I scripts/combine_copies.py KEY.tsv [--list]"""
import sys, re, difflib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import judge as J
def words(key, doc):
    groups, joins = J.load_groups(f'transcription/{doc}_cipher_settled.tsv')
    lines, its, owner, G = [], [], [], []
    for l in open(f'reading/{doc}_reading_keyv9.md', encoding='utf-8'):
        m = re.match(r'\*\*(\d+)([LR]) l(\d+)\*\*\s*(.*)', l)
        if not m: continue
        gk = (m.group(1).lstrip('0') + m.group(2), int(m.group(3))); li = J.items(m.group(4))
        if not li: continue
        a = len(G); G += groups.get(gk, []); lines.append((gk, a, len(G)))
        for x, it in enumerate(li):
            t = m.group(4)
            its.append(it); owner.append(len(lines) - 1)
    V = [J.val_of(key, t) for t in G]; lo, hi = [], []
    for k, r in enumerate(owner):
        gk, a, b = lines[r]; first = k == 0 or owner[k-1] != r; last = k == len(owner)-1 or owner[k+1] != r
        lo.append(lines[r-1][1] if first and r and (lines[r-1][0], gk) in joins else a)
        hi.append(lines[r+1][2] if last and r+1 < len(lines) and (gk, lines[r+1][0]) in joins else b)
    res, _ = J.judge_stream(G, V, its, lo, hi)
    out, open_ = [], False
    for (kind, w), h, r in zip(its, res, owner):
        if kind == 'paren': continue
        t = '?' if kind == 'unread' else J.nz(w, w.endswith('-'))
        if open_ and (kind != 'plain' or w.startswith('-') or not out[-1][3]): 
            out[-1] = [out[-1][0] + t, out[-1][1] and bool(h), out[-1][2], False]
        else: out.append([t, bool(h) and kind != 'unread', lines[r][0], False])
        open_ = w.endswith('-') if kind != 'unread' else False
    return out
def main():
    key = J.load_key(sys.argv[1]); A, B = words(key, '2409n144'), words(key, '2409n156')
    s = n = 0; holes = []
    def add(ok, *info):
        nonlocal s, n
        n += 1; s += ok
        if not ok: holes.append(info)
    for op, i, j, k, l in difflib.SequenceMatcher(None, [x[0] for x in A], [x[0] for x in B], autojunk=False).get_opcodes():
        a, b = A[i:j], B[k:l]
        if op == 'equal':
            for x, y in zip(a, b): add(x[1] or y[1], x[2], x[0], y[2])
        elif op == 'replace' and len(a) == len(b):
            for x, y in zip(a, b): add(x[1] or y[1], x[2], x[0] + ' / ' + y[0], y[2])
        else:
            if '--list' in sys.argv: print('not lined up:', [x[0] for x in a], '|', [y[0] for y in b])
            for x in max(a, b, key=len): add(x[1], x[2], x[0])
    for nm, W in (('no. 144', A), ('no. 156', B)): print(f'{nm}: whole words {sum(x[1] for x in W)} of {len(W)} ({sum(x[1] for x in W)/len(W):.3f})')
    print(f'the text, read in at least one copy: {s} of {n} ({s/n:.3f})')
    if '--list' in sys.argv:
        for h in holes: print('hole', *h)
if __name__ == '__main__': main()
