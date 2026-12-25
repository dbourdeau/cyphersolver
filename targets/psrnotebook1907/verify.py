"""Looks up every number of the transcriptions in their key pages; writes the decryptions with --write.
Images 24-28: key.tsv (key page A). The other pages: key-<page>.tsv, transcription-<page>.txt, decryption-<page>.txt."""
import re, sys, pathlib
sys.stdout.reconfigure(encoding='utf8')
H = pathlib.Path(__file__).parent
NUM = r'(?:\d+|\?\?)/(?:\d+|\?\?)\??'
read = lambda n: (H/n).read_text(encoding='utf8')
load = lambda n: {l.split('\t')[0]: l.split('\t')[1] for l in read(n).splitlines()[1:]}

def run(s):
    key = load(f'key{s}.tsv')
    T = re.sub(r'\(blot over[^)]*\)', '??/??', read(f'transcription{s}.txt'))
    T = re.sub(r'\((?:struck|blot|unfinished)[^)]*\)|\(\d+/\d+\?\)|<[^>]*>', '', T)
    n = miss = 0; seen = {}; out = []
    for part in T.split('\n## ')[1:]:
        head, body = part.split('\n', 1); img = re.search(r'image (\d+)', head)[1]; t = ''
        for x in re.findall(r'\[[^\]]*\]|\S+', body):
            if re.fullmatch(NUM, x):
                x = x.rstrip('?') if not x.endswith('/??') else x
                n += 1; miss += x not in key; t += key.get(x, '?'); seen.setdefault(img, []).append(x)
            elif x[0] == '·': continue
            elif x in '|«».,()': t += ' '
            else: t += f' {x} '
        out.append(f'## {head}\n' + ' '.join(t.split()))
    return key, n, miss, seen, ('# Unedited output of key%s.tsv; ? = a place with no letter; [ ] = in clear on the page\n\n' % s) + '\n\n'.join(out) + '\n'

for s in ('', '-t', '-318', '-k', '-x1', '-x', '-p4', '-p19', '-p24', '-p40', '-p94', '-p186'):
    key, n, miss, seen, text = run(s)
    print(f'transcription{s}.txt: {n} numbers, {miss} without a letter, {len(key)} key places')
    if not s:
        rest = {x for i in seen if i != '28' for x in seen[i]}
        print(f"  image 28: {sum(x in rest and x in key for x in seen['28'])} of {len(seen['28'])} numbers have a letter from images 24-27")
    if '--write' in sys.argv:
        (H/f'decryption{s}.txt').write_text(text, encoding='utf8', newline='\n')
    else:
        print('  decryption', 'the same' if read(f'decryption{s}.txt') == text else 'DIFFERS')
