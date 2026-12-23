"""Apply key.tsv to transcription.txt and write decryption_10826.txt and decryption_10827.txt, unedited. Standard library only.
A code word with a value is given as {value}; a code word without one as [WORD]; clear words stand as on the form."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent.parent
STEMS = {'kneading': 'kneaded'}  # the only inflected form used


def rows(name):
    return [l.rstrip('\n') for l in open(HERE / name, encoding='utf-8') if l.strip() and not l.startswith('#')]


key = dict(l.split('\t')[:2] for l in rows('key.tsv')[1:])
text = (HERE / 'transcription.txt').read_text(encoding='utf-8')
for doc in ('10826', '10827'):
    code = set(' '.join(rows(f'codewords_{doc}.txt')).split())
    body = re.search(r'== %s,.*?\n(.*?)(?:\n\n|\Z)' % doc, text, re.S).group(1).strip('\n')

    def one(m):
        w = m.group(0).lower()
        if w not in code:
            return m.group(0)
        v = key.get(w) or key.get(STEMS.get(w, ''))
        return '{%s}' % v if v else '[%s]' % m.group(0)

    out = re.sub(r'[A-Z]+', one, body)
    head = (f'# Unedited output of key.tsv on transcription.txt, catalogue {doc} (scripts/decrypt.py).\n'
            '# {value} = code word with a value; [WORD] = code word with none; the rest is clear on the form.\n')
    (HERE / f'decryption_{doc}.txt').write_text(head + out + '\n', encoding='utf-8', newline='\n')
    print(doc, 'values', len(re.findall(r'\{', out)), 'open', len(re.findall(r'\[[A-Z]+\]', out)))
