"""Write the unedited decryptions with the frozen rule (scripts/decode.py, identical to verification/decode.py).
Prideaux, 8 June 1759 (pages 409-410): each passage counted from its first sign (phase 0), as frozen in test 1.
Amherst, 29 June 1759 (pages 457-458): the phase of each line from phases_amherst_1759-06-29.tsv (chosen per line
by English-word coverage, the frozen variant V3 of test 2; one line, 458/4, changes phase inside the line).
Run: python -I targets/amherst1759/scripts/mk_decryption.py"""
import sys
from pathlib import Path
T = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(T / 'scripts'))
from decode import A, DEC

def groups_of(line):
    return [g for g in ([s for s in part.split() if s in A] for part in line.split('/')) if g]

def write(path, lines):
    with open(path, 'w', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')

out = ['# Prideaux to Amherst, Little Falls, 8 June 1759 (TNA WO 34/46B pp. 253-254; LAC reel C-12845 images 409-410).',
       '# Unedited output of scripts/decode.py, phase 0 from the first sign of each passage; settled transcription.',
       '# Line labels: page image and cipher line; text continuous within each passage.']
for pg, name in (('p0409', 'passage 1'), ('p0410', 'passage 2')):
    k = 0
    for n, line in enumerate((T / 'transcriptions' / f'settled_{pg}.txt').read_text().splitlines(), 1):
        s = [x for x in line.split() if x in A]
        out.append(f'{pg} l{n} ({name}): ' + ''.join(DEC[((k + i) % 5, x)] for i, x in enumerate(s)))
        k += len(s)
write(T / 'decryption_prideaux_1759-06-08.txt', out)

ph = {}
for row in (T / 'phases_amherst_1759-06-29.tsv').read_text().splitlines()[1:]:
    c = row.split('\t')
    ph[(c[0], int(c[1]))] = (int(c[2]), int(c[3]) if c[3] else None, int(c[4]) if c[4] else None)
out = ['# Amherst to [Prideaux], Camp at Lake George, 29 June 1759 (TNA WO 34/46B pp. 309-310; LAC reel C-12845 images 457-458).',
       '# Unedited output of scripts/decode.py; word groups as the copyist wrote them; phase per line from phases_amherst_1759-06-29.tsv.']
for pg in ('p0457', 'p0458'):
    for n, line in enumerate((T / 'transcriptions' / f'settled_{pg}.txt').read_text().splitlines(), 1):
        gs = groups_of(line)
        if not gs: continue
        p1, p2, at = ph[(pg, n)]
        k = 0; words = []
        for g in gs:
            w = ''
            for x in g:
                w += DEC[((k + p1) % 5, x)] if at is None or k < at else DEC[((k - at + p2) % 5, x)]
                k += 1
            words.append(w)
        lab = f'phase {p1}' if at is None else f'phase {p1}, {p2} from sign {at}'
        out.append(f'{pg} l{n} ({lab}): ' + ' '.join(words))
write(T / 'decryption_amherst_1759-06-29.txt', out)
