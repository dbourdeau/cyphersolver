"""Looks up every number of transcription.txt in key.tsv; writes decryption.txt with --write.
Test: the 57 places the contributor froze come from images 24-27; the share of image 28 they cover is printed."""
import re, sys, pathlib
sys.stdout.reconfigure(encoding='utf8')
H = pathlib.Path(__file__).parent
key = {l.split('\t')[0]: l.split('\t')[1] for l in (H/'key.tsv').read_text(encoding='utf8').splitlines()[1:]}
T = re.sub(r'\(struck:[^)]*\)', '', (H/'transcription.txt').read_text(encoding='utf8'))
n = miss = 0; seen = {'28': set(), 'rest': set()}; p28 = []; out = []
for part in T.split('\n## ')[1:]:
    head, body = part.split('\n', 1); img = re.search(r'image (\d+)', head)[1]; s = ''
    for x in body.split():
        if re.fullmatch(r'\d+/\d+', x):
            n += 1; miss += x not in key; s += key.get(x, '?')
            seen['28' if img == '28' else 'rest'].add(x)
            if img == '28': p28.append(x)
        elif x[0] == '·': continue
        elif x in '|«».': s += ' '
        else: s += f' {x} '
    out.append(f'## {head}\n' + ' '.join(s.split()))
known = sum(x in seen['rest'] and x in key for x in p28)
print(f'{n} numbers, {miss} without a letter, {len(key)} key places; image 28: {known} of {len(p28)} numbers have a letter from images 24-27')
if '--write' in sys.argv:
    (H/'decryption.txt').write_text('# Unedited output of key.tsv; ? = a place with no letter; [ ] = in clear on the page\n\n' + '\n\n'.join(out) + '\n', encoding='utf8', newline='\n')
