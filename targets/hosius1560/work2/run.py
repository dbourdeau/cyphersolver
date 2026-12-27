"""Driver: python run.py <name> <system> <view> <model> <restarts> <iters> <controls> [opt=val ...]
system: flexcol | flexmeister | poly | pairhom
view:   nom | groups | bare | bareT
opts:   null=<d> singles=0/1 zl=0/1 x0y0=0/1 seed=<n> order=<4|5> join=0/1 B=<beam>"""
import sys
import common
from common import model, runs, run_with_controls
from systems import Flex, Poly, PairHom

name, system, view, mname = sys.argv[1:5]
R_, I_, C_ = map(int, sys.argv[5:8])
o = dict(a.split('=') for a in sys.argv[8:])
common.CTRL_BLOCK = int(o.get('block', 1))
L = model(mname, int(o.get('order', 4)))
R = runs(view)
null = int(o['null']) if 'null' in o else None
if system == 'flexcol':
    S = Flex(L, 'col', null, o.get('singles', '1') == '1')
elif system == 'flexmeister':
    S = Flex(L, 'meister', null, o.get('singles', '1') == '1')
elif system == 'poly':
    S = Poly(L, o.get('zl', '0') == '1', o.get('x0y0', '0') == '1')
elif system == 'pairhom':
    if null is not None: R = [[d for d in r if d != null] for r in R]
    R = [r for r in R if r]
    S = PairHom(L)
else:
    raise SystemExit('unknown system')
run_with_controls(name, R, S, L, R_, I_, C_, int(o.get('seed', 1560)), B=int(o.get('B', 16)),
                  join=o.get('join', '0') == '1', extra=dict(system=system, view=view, opts=o))
