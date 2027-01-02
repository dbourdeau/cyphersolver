"""Blind folders for arms A, C, D.  python arm_folders.py PROJECTS_DIR
_arms/<letter><n>: q = A (plain page), k = C (corrected lines 1-6), m = D (own uncorrected lines 1-6); n = document 1-5."""
import json, shutil, subprocess, sys
from pathlib import Path


def renumber(pr, src, out):
    """CTTS reorders the boxes when it saves: give the numbers that the corrected sheets show."""
    now = {}
    for f in (pr / 'ctts/positions').glob('*.txt'):
        for i, l in enumerate((l for l in open(f, encoding='utf-8') if l.strip()), 1):
            now[f.stem[-13:-10], str(tuple(round(float(v)) for v in l.split()[:4]))] = i
    rows = [l.rstrip('\n').split('\t') for l in open(src, encoding='utf-8')]
    for r in rows[1:]: r[1] = str(now.get((r[0], r[5]), 'removed'))
    out.write_text('\n'.join('\t'.join(r) for r in rows) + '\n', encoding='utf-8')


P = Path(sys.argv[1]); H = Path(__file__).parent; D = ['saintluc', 'esp318', 'sabran', 'mercoeur', 'visconti']
for n, doc in enumerate(D, 1):
    pr = P / f'pilot_{doc}'; B = json.load(open(pr / 'boxes.json', encoding='utf-8')); inv = json.load(open(pr / 'labels_first.json', encoding='utf-8'))['inventory']
    for L in 'qkm':
        o = P / '_arms' / f'{L}{n}'; shutil.rmtree(o, ignore_errors=True); (o / 'images').mkdir(parents=True)
        for f in sorted((pr / 'images').glob('*.png')):
            if L == 'q' or f.stem[-1] in '34': shutil.copy(f, o / 'images')
        if L == 'q': shutil.copy(H / 'PLAIN_PASS.md', o / 'TASK.md'); continue
        shutil.copy(H / 'SECOND_PASS.md', o / 'TASK.md'); (o / 'overlay').mkdir(); e = o / 'examples'; ct = 'ctts' if L == 'k' else 'ctts_first'
        for f in (pr / 'overlay').glob('*b0[34].png'): shutil.copy(f, o / 'overlay')
        json.dump({k: v for k, v in B.items() if '_b03' in k or '_b04' in k}, open(o / 'boxes.json', 'w'), indent=1)
        subprocess.run([sys.executable, H / 'review_sheet.py', pr, e, ct], check=True)
        subprocess.run([sys.executable, H / 'project_lines.py', pr, e / 'lines1-6.txt', '--bands', '1,2', '--ctts', ct], check=True)
        used = {t.lstrip('?') for l in open(e / 'lines1-6.txt', encoding='utf-8') for t in l.split()} - {'_'}
        iv = {t: inv.get(t, inv.get('?' + t, 'a six' if t == '6' else '')) for t in sorted(used)}
        json.dump(iv, open(e / 'inventory.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print(o.name, 'undescribed', [t for t in iv if not iv[t]])
        if L == 'k': renumber(pr, H / 'corrected' / f'{doc}_changes.tsv', e / 'changes.tsv')
