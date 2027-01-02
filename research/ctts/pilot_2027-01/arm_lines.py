"""Lines 7-12 of an arm that labelled boxes, by the same route as the first pass.

  python arm_lines.py PROJECT_DIR LABELS.json OUT.txt      once() -> apply_flags.py -> to_ctts.py -> project_lines()
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
from make_project import once
from project_lines import project_lines

pr, lab, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); H = Path(__file__).resolve().parent
held = lambda k: '_b03' in k or '_b04' in k
B = {k: v for k, v in json.load(open(pr / 'boxes.json', encoding='utf-8')).items() if held(k)}
L = json.load(open(lab, encoding='utf-8')); L = {k: v for k, v in L.items() if held(k) or not k.endswith('.png')}
L['missed'] = {k: v for k, v in L.get('missed', {}).items() if held(k)}
lost = [(k, x['n']) for k in B for x in B[k] if str(x['n']) not in L.get(k, {})]
if lost: sys.exit(f'{len(lost)} boxes without a label: {lost[:5]}')
with tempfile.TemporaryDirectory() as T:
    T = Path(T); (T / 'images').mkdir()
    for k in B: shutil.copy(pr / 'images' / k, T / 'images')
    json.dump(B, open(T / 'boxes.json', 'w')); n = sum(once(L[k], B[k]) for k in B)
    json.dump(L, open(T / 'once.json', 'w', encoding='utf-8'), ensure_ascii=False)
    for c in (['apply_flags.py', T, T / 'once.json'], ['to_ctts.py', T, T / 'labels_applied.json', '--boxes', 'boxes_applied.json']):
        subprocess.run([sys.executable, H.parent / c[0]] + c[1:], check=True, stdout=subprocess.DEVNULL)
    R = project_lines(T)
out.write_text('\n'.join(' '.join(l) or '_' for l in R) + '\n', encoding='utf-8', newline='\n')
print(out.name, [len(l) for l in R], 'named twice:', n)
