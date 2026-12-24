#!/usr/bin/env python3
"""Count the read words of the letters by the rule already used for this target: sure words only, clear text in ⟨⟩ left out,
measured by the project's own research/reading_audit/v10_relabel.py (a word with a supplied letter or a [?mark] is a hole).
No. 73 (decoded, not read) is left out, as before.
Usage: python count_words.py                    the files on disk
       python count_words.py --rev 6c195f5a5b   the files of an earlier commit (that one gives the old figure, 721 of 831)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'research', 'reading_audit'))
import v10_relabel as v10
rev = sys.argv[sys.argv.index('--rev') + 1] if '--rev' in sys.argv else None
def load(f):
    p = 'targets/birago1572/' + f
    if rev: return subprocess.run(['git', 'show', rev + ':' + p], cwd=ROOT, capture_output=True, check=True).stdout.decode('utf-8')
    return open(os.path.join(ROOT, p), encoding='utf-8').read()
R = T = 0
print('letter\tread\tmeasured\tholes\tshare')
for t in json.loads(load('profile.json'))['outcome']['texts']:
    if not t['state'].startswith('read'): continue
    s = load(t['reading']); m = v10.measure_text(s, v10.declaration(s, t))
    holes = m['holes'] + m['doubtful']; total = m['words'] + m['holes']; R += total - holes; T += total
    print('%s\t%d\t%d\t%d\t%.3f' % (t['doc'], total - holes, total, holes, m['share']))
print('total\t%d\t%d\t%d\t%.3f' % (R, T, T - R, R / T))
