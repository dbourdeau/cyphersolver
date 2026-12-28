"""Descriptive language-model check of the table decode (escalation pass, first round, 27 Dec 2026).

Not a held-out test and not pre-registered: it scores the unedited decryption (dudout/decryption.txt) after the
reading was made. Nomenclator tokens (<...>), nulls (.) and unresolved values are removed; runs shorter than four
letters are left out. Control: the same runs with their letters shuffled (50 draws, seed 1672).
Run from the repository root: python targets/delmonte1672/tools/lm_check.py it-modern
"""
import os, random, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, ROOT)
from lang import lm

model = sys.argv[1] if len(sys.argv) > 1 else 'it-modern'
runs = []
for line in open(os.path.join(ROOT, 'targets/delmonte1672/dudout/decryption.txt'), encoding='utf-8'):
    m = re.search(r'\] = (.*?) \|', line)
    s = re.sub(r'<[^>]*>|·|‹[^›]*›', '', m.group(1))
    if len(s) >= 4:
        runs.append(s)
mod = lm.load(model, spaces=False)
def mean(rs):
    return sum(mod.per_char(lm.norm(r, 'early')) * len(r) for r in rs) / sum(len(r) for r in rs)
real = mean(runs)
rnd = random.Random(1672)
ctl = [mean([''.join(rnd.sample(r, len(r))) for r in runs]) for _ in range(50)]
print(f'model {model}; runs {len(runs)}; letters {sum(map(len, runs))}; decode {real:.3f}/char; '
      f'shuffled best {max(ctl):.3f}, mean {sum(ctl)/len(ctl):.3f}')
