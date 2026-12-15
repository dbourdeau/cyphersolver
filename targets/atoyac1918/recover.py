"""Fit one rotation and three unrestricted extra signs to the Gatica message."""
from pathlib import Path
import sys
import numpy as np

from replay import lines, table

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm

alphabet = 'abcdefghijklmnopqrstuvwxyz'
scores = lm.load('es-modern', order=4, spaces=False).lp.reshape((26,) * 4)
base, a, b, c = np.ogrid[:26, :26, :26, :26]
extras = {'34': a, '38': b, '48': c}
groups = sum(lines('gatica'), [])
symbols = set(groups) - {'10?'}
ix = {g: extras.get(g, (int(g) - 1 - base) % 26) for g in symbols}
fit = np.zeros((26,) * 4)
for window in zip(groups, groups[1:], groups[2:], groups[3:]):
    if '10?' not in window:
        fit += scores[tuple(ix[g] for g in window)]
assert np.count_nonzero(fit == fit.max()) == 1
shift, *vowels = map(int, np.unravel_index(fit.argmax(), fit.shape))
extra = dict(zip(extras, vowels))
key = {g: alphabet[extra.get(g, (int(g) - 1 - shift) % 26)] for g in symbols}
print(f'{fit.size} keys, one maximum, A = {shift+1},', {g: key[g] for g in extra})
assert key == table()
reply = sum(lines('rodriguez'), [])
print(len(reply), 'groups,', len(set(reply) - symbols), 'new signs')
print(''.join(key[g] for g in reply))
