"""Write validation.tsv: one cipher letter per line, tagged with its cable's shift (S<shift>:<letter>), against the
letter the shift gives (texts/<item>_decryption.txt). Only the groups the decryption file gives in lower case
(the enciphered groups) are used; clear words are left out."""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent.parent
out = ['# model: es-modern', '# source: texts/*_transcription.txt and texts/*_decryption.txt',
       '# note: token = S<shift>:<cipher letter>; one Caesar shift per cable, so 26 types per shift']
def body(p):
    L = [l for l in p.read_text(encoding='utf8').splitlines() if not l.startswith('#') and not l.startswith('--')]
    return ' '.join(L).split()
for t in sorted((HERE / 'texts').glob('*_transcription.txt')):
    item = t.name.split('_')[0]
    head = t.read_text(encoding='utf8').splitlines()[1]
    k = int(re.search(r'Shift \+(\d+)', head).group(1))
    a = body(t); b = body(HERE / 'texts' / f'{item}_decryption.txt')
    if len(a) != len(b):
        raise SystemExit(f'{item}: {len(a)} vs {len(b)} tokens')
    for c, d in zip(a, b):
        if d.islower() and d.isalpha() and len(c) == len(d):
            for x, y in zip(c, d):
                out.append(f'S{k}:{x}\t{y}')
(HERE / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf8')
print(len(out) - 3, 'letters')
