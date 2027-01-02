"""Adapter for docs/_replay.py: key.tsv applied to transcriptions/t*.txt, against texts/t*_reading.md.

The cipher runs on without word division, so words are counted over the reading. A word restored by sense
({ } in the reading) counts as a marked emendation."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
U15 = {11: 'una', 14: 'un'}   # the texts in which 15, used once, has its second value u (see NOTES.md, Key)
SOURCES = {'key': 'key.tsv', 'transcription': 'transcriptions/t1-t16.txt', 'reading': 'texts/t1-t16_reading.md'}


def mechanical():
    key = {str(int(l.split('\t')[0])): l.split('\t')[1]
           for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:] if l.strip()}
    out = []
    for i in range(1, 17):
        text = '\n'.join(l for l in (H / f'transcriptions/t{i}.txt').read_text(encoding='utf8').splitlines()
                         if not l.startswith('#'))
        text = re.sub(r'\[(G\. Cos[ií]o|E\.? Rasc[oó]n|I\. Salamanca)\.?\]\s*$', '', text)     # the signature, which the reading leaves out
        word = []
        for part in re.split(r'(\[[^\]]*\])', text):
            if part.startswith('['):
                word.append((None, part[1:-1]))
            else:
                for g in part.split():
                    v = key.get(str(int(g)))
                    if g == '15' and i in U15:
                        v = 'u'
                    word.append((g, None if v in (None, '', '?') else v))
        out.append((f't{i}', [word]))
    return out


def reading():
    out = {}
    for i in range(1, 17):
        t = (H / f'texts/t{i}_reading.md').read_text(encoding='utf8').split('\n\n', 2)[2]
        if i == 16:     # the clear part is not copied in the transcription: only the cipher words are compared
            t = ' '.join(a or '{%s}' % b for a, b in re.findall('⟦([^⟧]*)⟧|\\{([^}]*)\\}', t))
        t = re.sub(r'\[(\w+)\]', r'\1', t)        # clear words completed by the editor (t8)
        out[f't{i}'] = t.replace('[…]', '').replace('⟨', '[').replace('⟩', ']').replace('⟦', '').replace('⟧', '').replace('{', '[').replace('}', ']')
    return out
