"""Key replay adapter for cipher A (docs/_replay.py): key.txt applied to full/transcription_full.txt, word by word.

The division into words is that of full/words.txt, as full/count.py writes it to full/word_table.tsv (every word with its
numbers; count.py stops if a word does not match the numbers). The reading compared is full/reading_as_written.txt, which
keeps the writer's spelling and puts every word that is not the key's own output in [ ]. reading.md is that text modernised.
"""
import csv, os, re
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.txt', 'transcription': 'full/transcription_full.txt', 'reading': 'full/reading_as_written.txt'}
LETTER = {'0265': '1', '0266': '1', '0267': '1', '0268': '2', '0269': '2', '0271': '3', '0272': '3', '0273': '3'}


def key():
    k = {}
    for l in open(os.path.join(H, 'key.txt'), encoding='utf-8'):
        l = l.strip()
        if not l or l[0] == '#':
            continue
        if l[0] == '=':
            n, v = l[1:].split()
            k[n] = v
        elif l.startswith('~null'):
            k.update({n: '' for n in re.findall(r'\d+', l)})
        else:
            v, n = l.split(None, 1)
            k.update({x: v.lstrip('+')[0] for x in re.findall(r'\d+', n)})
    return k


def mechanical():
    K, out = key(), {}
    for r in list(csv.reader(open(os.path.join(H, 'full', 'word_table.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]:
        units = [t.rstrip('\'"~') for t in r[2].split('.')]
        out.setdefault('letter ' + LETTER[r[0][:4]], []).append([(u, K.get(u)) for u in units])
    return list(out.items())


def reading():
    out, label = {}, None
    for l in open(os.path.join(H, 'full', 'reading_as_written.txt'), encoding='utf-8'):
        if l.startswith('# Letter '):
            label = 'letter ' + l.split()[2]
        elif l.startswith('m'):
            out[label] = out.get(label, '') + ' ' + re.sub(r'\[\d+\]', '[..]', l.split(' ', 1)[1].strip())
    return out
