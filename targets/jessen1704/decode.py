"""Apply key_jessen1704.tsv to transcription_4936.txt, group by group, with nothing edited.
Writes decryption_4936.txt. Unvalued groups print as [code]; clear text as <word>."""
import re, pathlib
here = pathlib.Path(__file__).parent
key = {}
for l in (here / 'key_jessen1704.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or l.startswith('code\t') or not l.strip():
        continue
    c, v, lat, src = l.split('\t')
    key[c] = lat or v
SIGNS = {'alpha', '+', 'x', 't', 'ff', 'W'}
out = ['# Decryption of #4936: key_jessen1704.tsv applied to transcription_4936.txt by decode.py, unedited.',
       '# Syllables separated by spaces; name codes in their Latin form; [n] = group with no value; <w> = clear text.']
for l in (here / 'transcription_4936.txt').read_text(encoding='utf-8').splitlines():
    if not l.startswith('P'):
        continue
    lab, rest = l.split(':', 1)
    o = []
    for t in rest.split():
        tt = t.rstrip(',.;')
        if tt in key:
            o.append(key[tt].replace(' ', ''))
        elif re.fullmatch(r'\d+(\[bar\])?', tt) or tt in SIGNS:
            o.append('[' + tt + ']')
        else:
            o.append('<' + t + '>')
    out.append(lab + ': ' + ' '.join(o))
(here / 'decryption_4936.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
