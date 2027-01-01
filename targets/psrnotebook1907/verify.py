"""Looks up every number of the transcriptions in the key pages; writes the decryptions with --write.
transcription.txt: the heading of each notebook page names its key page, key-<page>.tsv (Jacob Houtrouw, printed pages read off the scan).
transcription-p<page>.txt with key-p<page>.tsv: Joao Costa's ten pages (pages set out from the digital text; his p4 is printed page 8)."""
import re, sys, pathlib
sys.stdout.reconfigure(encoding='utf8')
H = pathlib.Path(__file__).parent
NUM = r'(?:\d+|\?\?)/(?:\d+|\?\?)\??'
read = lambda n: (H/n).read_text(encoding='utf8')
load = lambda n: {l.split('\t')[0]: l.split('\t')[1] for l in read(n).splitlines() if l[:1].isdigit()}


def book():
    n = miss = 0; out = []; per = {}
    for part in read('transcription.txt').split('\n## ')[1:]:
        head, body = part.split('\n', 1); page = re.search(r'key page (\d+)', head)[1]; key = load(f'key-{page}.tsv'); t = ''
        body = re.sub(r'\((?:blot|unfinished)[^)]*\)', ' ?/? ', body)       # one letter, not to be read
        body = re.sub(r'\((?:struck|\?)[^)]*\)|\(\d+/\d+\?\)', '', body)
        for x in re.findall(r'\[[^\]]*\]|\S+', body):
            m = re.match(r'(\d+|\?+)/(\d+|\?+)', x)
            if x[0] == '·': continue
            if m:
                c = key.get(m[0], '?' if '?' in m[0] else '-'); t += c
                n += 1; miss += c in '?-'; per[page] = per.get(page, 0) + 1
            elif x in '|«».,()': t += ' '
            else: t += f' {x} '
        out.append(f'## {head}\n' + ' '.join(t.split()))
    print(f'transcription.txt: {n} numbers, {miss} without a letter;', ', '.join(f'p. {p} {k}' for p, k in per.items()))
    return '# Unedited output of the key pages; - = no such place on the page, ? = under a blot; [ ] = in clear on the page\n\n' + '\n\n'.join(out) + '\n'


def costa(s):
    key = load(f'key{s}.tsv')
    T = re.sub(r'\(blot over[^)]*\)', '??/??', read(f'transcription{s}.txt'))
    T = re.sub(r'\((?:struck|blot|unfinished)[^)]*\)|\(\d+/\d+\?\)|<[^>]*>', '', T)
    n = miss = 0; out = []
    for part in T.split('\n## ')[1:]:
        head, body = part.split('\n', 1); t = ''
        for x in re.findall(r'\[[^\]]*\]|\S+', body):
            if re.fullmatch(NUM, x):
                x = x.rstrip('?') if not x.endswith('/??') else x
                n += 1; miss += x not in key; t += key.get(x, '?')
            elif x[0] == '·': continue
            elif x in '|«».,()': t += ' '
            else: t += f' {x} '
        out.append(f'## {head}\n' + ' '.join(t.split()))
    print(f'transcription{s}.txt: {n} numbers, {miss} without a letter, {len(key)} key places')
    return ('# Unedited output of key%s.tsv; ? = a place with no letter; [ ] = in clear on the page\n\n' % s) + '\n\n'.join(out) + '\n'


for s, text in [('', book())] + [(s, costa(s)) for s in ('-p4', '-p19', '-p24', '-p40', '-p94', '-p186')]:
    if '--write' in sys.argv: (H/f'decryption{s}.txt').write_text(text, encoding='utf8', newline='\n')
    else: print('  decryption', 'the same' if read(f'decryption{s}.txt') == text else 'DIFFERS')
