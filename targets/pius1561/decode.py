"""Apply key.tsv to transcription.txt: base sign plus vowel mark, nulls skipped, nothing corrected. Standard library only.
    python decode.py            write texts/brief_decryption.txt
    python decode.py --check    compare with it"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
B, V = {}, {}
for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    kind, s, v = r.split('\t')[:3]; (B if kind == 'base' else V)[s] = v
def one(tok):
    for i in range(len(tok), 0, -1):
        b, r = tok[:i], tok[i:]
        if b in B and (not r or r in V):
            if b == '18' and r in ('', "'"): return 'q' if not r else 'qu'
            return ('v' if b == '22' and r else B[b]) + V.get(r, '')
    raise SystemExit('unknown sign ' + tok)
n = nulls = 0; out = []
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[0] == '#': continue
    ref, ct = l.split('\t'); words = []
    for w in ct.split('|'):
        s = ''
        for k in w.split():
            if k[0] == '[': nulls += 1; continue
            if k[0] == '{':
                s += k[1:].split('}')[0]; continue
            core = k if k in B else k.rstrip(',.:;/~')
            if core: s += one(core); n += 1
        if s: words.append(s)
    out.append(ref + '\t' + ' '.join(words) + ('~' if ct.rstrip().endswith('~') else ''))
text = '# Output of the key, not corrected. ~ the word goes on in the next line.\n' + '\n'.join(out) + '\n'
f = H / 'texts/brief_decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '|', n, 'signs,', nulls, 'nulls'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
