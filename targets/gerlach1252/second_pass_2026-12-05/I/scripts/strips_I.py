"""strips_I.py <page> [half]: native-resolution strips of every line of a page, 4 lines a PNG, from linemap_I.json, via stripsJ.py
(crops/crop_I_<page>_s_<k>.png; regions in crops/regions.tsv)."""
import sys, json, subprocess
W = '/home/claude/gsp/I'; P = sys.argv[1]; half = sys.argv[2] if len(sys.argv) > 2 else '88'
M = json.load(open(f'{W}/linemap_I.json')); s = [k for k, v in M.items() if v['page'] == P][0]; m = M[s]
spec = ','.join(f'{l}:{y}' for l, y in m['lines'].items())
subprocess.run(['python3', '-I', f'{W}/scripts/stripsJ.py', s, P, 's', f"{m['x0']}-{m['x1']}", spec, half])
