"""Apply key.tsv (the five alphabets listed on f. 12v) to transcription.tsv. --write saves decrypt.txt; prints counts.
In decrypt.txt {..} is ordinary writing in the manuscript, <..> struck out, ? a sign not identified."""
import pathlib, re, sys, collections
H = pathlib.Path(__file__).resolve().parent
TOK = re.compile(r'\{.*?\}\??|\[.*?\]|\S+')
def key(): return {l.split('\t')[0]: l.split('\t')[1] for l in (H/'key.tsv').read_text(encoding='utf8').splitlines() if l and l[0] != '#'}
def lines():
    """-> [(line, [(kind, sign or text, struck)])], kind = item / sign / plain / number / point"""
    out = []
    for l in (H/'transcription.tsv').read_text(encoding='utf8').splitlines():
        if not l or l[0] == '#': continue
        ref, body = l.split('\t')[:2]; row = []; struck = False
        for t in TOK.findall(body):
            if t[0] == '§': row.append(('item', t[1:], False)); continue
            if t[0] == '<': struck = True; t = t[1:]
            end = t.endswith('>'); t = t.rstrip('>')
            if t[0] == '{': row.append(('plain', t.rstrip('?')[1:-1], struck))
            elif t[0] == '[': row.append(('number', t[1:-1], struck))
            elif t in (':', '.', '+'): row.append(('point', t, struck))
            else: row.append(('sign', t if t == '??' else t.rstrip('?'), struck))
            if end: struck = False
        out.append((ref, row))
    return out
if __name__ == '__main__':
    k = key(); out = []; n = collections.Counter()
    for ref, row in lines():
        s = ''; st = False
        for kind, t, x in row:
            if x != st: s += '<' if x else '>'; st = x
            if kind == 'item': s += ' §%s ' % t; continue
            if kind == 'sign': s += k.get(t, '?'); n['signs'] += 1; n['struck'] += x; n['valued'] += t in k; n[('kind', t)] += 1
            else: s += {'plain': '{%s}', 'number': ' [%s] ', 'point': ' %s '}[kind] % t
        out.append(ref + ' ' + (s + ('>' if st else '')).strip())
    if '--write' in sys.argv: (H/'decrypt.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
    else: print('\n'.join(out))
    print(n['signs'], 'cipher signs,', n['struck'], 'struck out,', n['valued'], 'with a value,', sum(isinstance(a, tuple) for a in n), 'kinds; ', sum(len(t) for _, r in lines() for kd, t, _ in r if kd == 'plain'), 'ordinary letters')
