"""Lines 1-12 of Lasry's CTTS transcriptions, as one space-separated line each: refs/<doc>.txt. Clear text is dropped.
Never give these files to a model that transcribes.   python refs.py"""
from pathlib import Path
here = Path(__file__).parent; T = here.parents[2] / 'targets'
SRC = {'saintluc': ('saintluc1586/lasry2022', ['f43a']), 'esp318': ('esp318no95/lasry2021', ['f122a', 'f122b']),
       'sabran': ('sabran1633/lasry2022', ['a2'])}
(here / 'refs').mkdir(exist_ok=True)
for doc, (d, pages) in SRC.items():
    L = []
    for p in pages:
        for l in open(T / d / 'ctts/transcription' / f'{p}.txt', encoding='utf-8'):
            if not l.startswith('#') and l.strip():
                L.append([t.replace(' ', '_') for t in l.strip().split(';') if t and t != 'PLAINTEXT'])
    L = L[:12]
    (here / 'refs' / f'{doc}.txt').write_text('\n'.join(' '.join(l) for l in L) + '\n', encoding='utf-8', newline='\n')
    print(doc, len(L), 'lines', sum(map(len, L)), 'signs', len({t for l in L for t in l}), 'types')
