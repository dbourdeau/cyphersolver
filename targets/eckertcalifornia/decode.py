"""Put the meanings of key.tsv into transcription.txt and count the code words. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it and print the counts"""
import collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
KEY = {r[0].lower(): r[1:3] for r in (l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])}
out, total = [], collections.Counter()
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[:1] == '#' or not l: continue
    if l[0] == '@': head = l[1:]; continue
    n = collections.Counter()
    def put(m):
        meaning, state = KEY[m[1].lower()]; n[state] += 1
        return {'proved': f'[{meaning}]', 'likely': f'[{meaning}?]', 'open': f'<{m[1]}?>'}[state]
    text = re.sub(r'\*(\w+)\*', put, l).replace('{', '(').replace('}', ')')
    total += n; out.append(f"## {head}\ncode words: {sum(n.values())}; proved {n['proved']}, likely {n['likely']}, open {n['open']}\n{text}\n")
new = '# [X] = proved, [X?] = likely, <word?> = open, (words) = idle\n\n' + '\n'.join(out)
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(new, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == new; s = sum(total.values())
print('decryption.txt', 'same' if same else 'DIFFERS', '|', s, 'code words,', dict(total), f"| proved {total['proved'] / s:.1%}")
sys.exit(not same)
