"""Apply key.tsv to words.tsv and write, for each manuscript, <ms>_cipher.txt (the cipher words), <ms>_decrypt.txt (key output, nothing supplied) and,
for Latin 7299A, <ms>_reading.txt (words with [ ] for letters not written). usage: python decode.py [--write]"""
import pathlib, sys, collections
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l.split('\t') for l in (H/f).read_text(encoding='utf8').split('\n') if l and l[0] != '#']
K = dict(rows('key.tsv')); W = [dict(zip('ms place line cipher letters reading self note'.split(), r)) for r in rows('words.tsv')]
def dec(w):
    s = {int(x) for x in w['self'].split(',') if x}
    return ''.join(c if i in s else K.get(c, c) for i, c in enumerate(w['letters'])) if w['letters'] else '?'
if __name__ == '__main__':
    G = collections.OrderedDict()
    for w in W: G.setdefault(w['ms'], collections.OrderedDict()).setdefault((w['place'], w['line']), []).append(w)
    tot = collections.Counter()
    for ms, L in G.items():
        ws = [w for x in L.values() for w in x]; n = len(ws); q = sum('?' in w['reading'] for w in ws); slip = sum('{' in w['reading'] for w in ws)
        let = sum(len(w['letters']) for w in ws); slf = sum(len([x for x in w['self'].split(',') if x]) for w in ws)
        print(f'{ms}: {n} words, {let} letters, {n-q} read, {q} not read, {slip} with a letter written wrongly, {slf} of b f k p x as themselves'); tot.update(n=n, q=q, slip=slip, let=let, slf=slf)
        if '--write' in sys.argv:
            def put(kind, head, f): (H/f'{ms}_{kind}.txt').write_text(head + ''.join(f'{p}, {l}: ' + ' '.join(f(w) for w in x) + '\n' for (p, l), x in L.items()), encoding='utf8', newline='\n')
            put('cipher', '# Cipher words, with the marks of abbreviation, by place and line (Latin 7497: number of the note). Clear words between them are left out.\n', lambda w: w['cipher'])
            put('decrypt', '# key.tsv applied to the letters of the cipher words, nothing supplied; ? = not read.\n', dec)
            if ms == 'latin7299A': put('reading', '# [ ] = letters not written (abbreviation or slip), { } = a letter written wrongly, ? = not read. Many of the words are glossed in clear by a later hand.\n', lambda w: w['reading'])
    print('all:', dict(tot))
