"""Apply the key to notices.txt. Writes decode.txt (key output, both directions), reading.txt and results/compare.txt.
Alphabet: 25 letters, no w. Shift s = month of writing minus one. Every letter of a reading must be the printed letter
moved s places back or s places on; a word with any other letter, a missing letter or an extra one is a hole."""
import re, unicodedata, pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
R = pathlib.Path(__file__).resolve().parent.parent
A = 'abcdefghijklmnopqrstuvxyz'
mv = lambda t, k: ''.join(A[(A.index(c)+k) % 25] if c in A else c for c in t)
plain = lambda t: re.sub('[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('œ', 'oe')) if not unicodedata.combining(c)))
letters = lambda t: re.sub(r'[^a-z(\[\]?]', '', t.lower())
def load():
    N = []
    for l in (R/'notices.txt').read_text(encoding='utf-8').splitlines():
        if l[:1] == '@': N.append(dict(zip(('id', 'ark', 'view', 'cat', 'head', 's'), l[1:].split('|'))))
        elif l[:2] == 'C ': N[-1]['C'] = l[2:]
        elif l[:2] == 'W ': N[-1]['W'] = l[2:].split()
    return N
def word(c, p, s):
    """-> ok?, letters moved back only, letters moved on only"""
    c = c.replace('~', ''); p = plain(p)
    b, f = mv(c, -s), mv(c, s)
    if len(b) != len(p) or '[' in c: return False, 0, 0
    ok = all(x in (y, z) for x, y, z in zip(p, b, f))
    return ok, sum(x == y != z for x, y, z in zip(p, b, f)), sum(x == z != y for x, y, z in zip(p, b, f))
def run():
    out = []; dec = ['Output of the key as it comes: every letter moved back, then every letter moved on. Written by scripts/decode.py.']; rd = []; rows = []
    for n in load():
        s = int(n['s']); W = h = B = F = 0; line = []; cmp = []
        seen = ''.join(letters(w.split('=')[0]) for w in n['W'] if '=' in w and w[0] != '#')
        want = letters(re.sub(r'\b(II|L\.|P\.|R\.|Jal)(?=\W|$)|\(1\)', ' ', n['C']))
        want = want[:-3] if want.endswith('[?]') and not seen.endswith('[?]') else want
        assert seen == want, (n['id'], seen, want)
        for w in n['W']:
            if '=' not in w or w[0] == '#': line.append(w.lstrip('#').replace('_', ' ')); continue
            c, p = w.split('='); ok, b, f = word(c, p, s); p = p.replace('_', ' '); W += 1; h += not ok; B += b; F += f
            m = re.match(r"(.*?)([.,\-]*)$", p); line.append(p if ok else f'[{m[1]}]{m[2]}')
            cmp.append(f"  {c:14}{mv(c.replace('~',''), -s):14}{mv(c.replace('~',''), s):14}{p if ok else '['+m[1]+']'}{'' if ok else '   hole'}")
        t = re.sub(r" (?=[,.])|(?<=') |(?<=-) ", '', ' '.join(line)); rd.append(f"{n['id']}\t{t}")
        st = 'read' if h <= .05*W else 'read, floor' if W < 40 and h <= 2 else 'read in part'
        rows.append((n, W, h, B, F, st)); out += [f"\n{n['id']} {n['ark']} f{n['view']} \"{n['head']}\" shift {s}: {W} words, {h} holes, {B} letters back, {F} on: {st}"] + cmp
        dec.append(f"\n{n['id']} \"{n['head']}\" shift {s}\n{n['C']}\n{mv(n['C'].lower(), -s)}\n{mv(n['C'].lower(), s)}")
    return out, dec, rd, rows
if __name__ == '__main__':
    out, dec, rd, rows = run(); W = sum(r[1] for r in rows); h = sum(r[2] for r in rows)
    tab = [f"{r[0]['id']:12}{r[0]['cat']:7}{r[0]['head']:14}{int(r[0]['s']):3}{r[1]:4} words{r[2]:3} holes{r[3]:4} back{r[4]:4} on  {r[5]}" for r in rows] + [f'all: {W} words, {h} holes, {W-h} from the key ({(W-h)/W:.1%}); {len(rows)} notices']
    print('\n'.join(tab))
    wr = lambda f, l: (R/f).write_text('\n'.join(l).strip()+'\n', encoding='utf-8', newline='\n')
    wr('decode.txt', dec); wr('reading.txt', rd); wr('results/compare.txt', tab+out)
