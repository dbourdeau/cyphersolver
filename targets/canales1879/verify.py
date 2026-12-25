"""Looks up every group of transcription.txt in key.tsv; --write saves decryption.txt."""
import re, sys, pathlib
sys.stdout.reconfigure(encoding='utf8')
H = pathlib.Path(__file__).parent
key = {l.split('\t')[0]: l.split('\t')[1] for l in (H/'key.tsv').read_text(encoding='utf8').splitlines()[1:]}
t = (H/'transcription.txt').read_text(encoding='utf8').split('\n', 1)[1]
n = [0, 0]
def f(m):
    g = re.findall(r'\d\d', m[1]); n[0] += 1; n[1] += len(g)
    return '{' + ''.join(key.get(x, '?') for x in g) + '}'
out = re.sub(r'\{([^}]*)\}', f, t)
print(f'{n[0]} cipher words, {n[1]} groups'); print(out)
if '--write' in sys.argv: (H/'decryption.txt').write_text('# Unedited output of key.tsv; ? = no letter; clear words as on the forms\n' + out, encoding='utf8', newline='\n')
