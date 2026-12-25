#!/usr/bin/env python3
"""python verification_kubafracek/check.py   (from the target folder; standard library, no network)
1 repository transcriptions = frozen blind files without the clear text; 2 agreement of the two passes;
3 the word files spell out exactly the mechanical decryption, and the counts of sure/probable/unread words;
4 cipher printed by Szilagyi 1874 decoded with the unchanged key.tsv."""
import difflib, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
R = H.parent
sys.path.insert(0, str(R / 'scripts'))
import decrypt
KEY = decrypt.load_key()
def rows(p):
    out = {}
    for l in open(p, encoding='utf-8'):
        if re.match(r'P\d', l):
            i, b = l.split(':', 1)
            out[i] = re.sub(r'\{[^}]*\}', ' ', b).split()
    return out
B = lambda n: rows(H / f'blind_transcription_{n}.txt')
blind = {**B('bil15_16'), **B('bil23'), **B('bil29')}
repo = {}
for n in ('057R_060R', '064L', '080L_080R', '087L_088L'):
    repo.update(rows(R / f'transcription_{n}.txt'))
print('1 repository = blind:', repo == blind, len(repo), 'rows', sum(map(len, repo.values())), 'signs')
for a, b in (('pass1_bil15_16', 'pass2_058L_064L'), ('pass1_080R', 'pass2_080R'), ('bil29', 'pass2_087R')):
    x, y = B(a), B(b); same = n = 0; diff = []
    for i in y:
        if i in x:
            s = lambda t: [q.rstrip('?:') for q in t]
            m = sum(k.size for k in difflib.SequenceMatcher(None, s(x[i]), s(y[i]), autojunk=False).get_matching_blocks())
            same += m; n += max(len(x[i]), len(y[i]))
            if s(x[i]) != s(y[i]): diff.append(i)
    print(f'2 {b}: {same}/{n} = {100*same/n:.2f} %, rows that differ: {diff}')
sel = {'15': lambda i: i[:3] in ('P57', 'P58', 'P59', 'P60'), '16': lambda i: i[:3] == 'P64', '23': lambda i: i[:3] == 'P80', '29': lambda i: i[:3] in ('P87', 'P88')}
for d, f in sel.items():
    s = re.sub(r'\s', '', ''.join(decrypt.decrypt_line(' '.join(t), KEY) for i, t in repo.items() if f(i)))
    w = open(H / f'words_bil{d}.txt', encoding='utf-8').read().split()
    same = s == ''.join(x.split('>')[0].rstrip('~!') for x in w)
    code = [x for x in w if x[0] == '[' and ']' == x[-1]]
    unread = [x for x in w if x[-1] == '!']; prob = [x for x in w if x[-1] == '~']; slip = [x for x in w if '>' in x]
    print(f'3 Bil. {d}: spells the decryption: {same}; {len(w)} items: {len(code)} bare codes or numerals, {len(unread)} unread, {len(prob)} probable, {len(w)-len(code)-len(unread)-len(prob)} sure (of the last two {len(slip)} corrected)')
for l in open(H / 'szilagyi_1874_cipher.tsv', encoding='utf-8'):
    if l[0] == '#': continue
    p, g, t = l.rstrip('\n').split('\t'); g = g.split()
    d = ''.join(KEY.get(x, '#') for x in g)
    e = t.replace('v', 'u')
    print(f'4 p. {p}: {sum(a == b for a, b in zip(d, e))}/{len(g)} letters   key: {d}   print: {t}')
