"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
K = dict(r.split('\t')[:2] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
s = ''.join(re.sub(r'\[service.*?\]', '', l.split(':', 1)[1]) for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if re.match(r'L\d+:', l))
s = re.sub(r'\s', '', s)
groups = len(re.sub('[{}]', '', s)) // 5
s = re.sub(r'\{[\d.]*\}', '', s)
runs = [s[i:i + 100] for i in range(0, len(s), 100)]
out = [''.join(K.get(r[i:i + 2], '?') for i in range(0, len(r) - 1, 2)) for r in runs]
text = '# Output of the key, not corrected; fifty pairs to a line, not the lines of the sheets. ? = a pair with a missing figure.\n' + '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text
    print('same' if ok else 'DIFFERS', '|', groups, 'groups,', sum(map(len, out)), 'pairs,', sum(o.count('?') for o in out), 'incomplete'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
