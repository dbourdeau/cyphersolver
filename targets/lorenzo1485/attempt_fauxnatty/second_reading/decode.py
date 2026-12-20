"""Decode the sign files with key24.tsv.

A sign with no known value prints as <sign>. A value that is not on sheet 58-28 ends in *. A doubtful sign ends in ?.
With --corrected, the changes in corrections.tsv are applied first.
"""
import csv, pathlib, re, sys
D = pathlib.Path(__file__).parent
key = {r['token']: r['value'] + ('*' if r['source'] != 'sheet_58_28' else '')
       for r in csv.DictReader(open(D/'key24.tsv'), delimiter='\t') if r['value'] != '?'}
def decode(tok):
    if tok.startswith('['): return tok
    q = tok.endswith('?') and tok != '?'
    t = tok[:-1] if q else tok
    v = key.get(t, '<%s>' % t)
    return v + ('?' if q else '')
fixes = [r for r in csv.DictReader(open(D/'corrections.tsv'), delimiter='\t')] if '--corrected' in sys.argv else []
def lines(f):
    for l in open(D/f):
        l = l.rstrip('\n')
        if l and l[0] != '#':
            n, body = l.split(' ', 1)
            for r in fixes:
                if r['line'] == n:
                    old, new = ' %s ' % r['frozen'], ' %s ' % r['corrected']
                    body = ' %s ' % body
                    if body.count(old) != 1: sys.exit('%s: "%s" found %d times' % (n, r['frozen'], body.count(old)))
                    body = body.replace(old, new).strip()
            yield n, re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', body)
def main():
    n = d = clear = 0
    for f in ('signs_recto.txt', 'signs_verso.txt'):
        if not (D/f).exists(): continue
        for name, toks in lines(f):
            out = []
            for t in toks:
                if t[0] == '{': out.append(t); continue
                out.append(decode(t))
                if t[0] != '[':
                    n += 1
                    d += t.endswith('?')
                    clear += not t.endswith('?') and t in key
            print(name, '|'.join(out))
    print('signs %d, read without doubt and in the key %d, marked doubtful %d, clear but no value %d'
          % (n, clear, d, n - d - clear), file=sys.stderr)
if __name__ == '__main__': main()
