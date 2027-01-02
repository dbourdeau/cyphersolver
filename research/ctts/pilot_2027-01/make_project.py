"""Blind first pass -> CTTS project.  python make_project.py PROJECTS_DIR DOC dN

Copies _blind/dN/labels_first.json into labels/<doc>_first.json and pilot_<doc>/, carries out its split / part / missed
flags (apply_flags.py) and writes pilot_<doc>/ctts/ (to_ctts.py), keeping an untouched copy in pilot_<doc>/ctts_first/.
Refuses to overwrite a project that differs from that copy: a person has worked in it.
"""
import filecmp, json, shutil, subprocess, sys
from pathlib import Path


def once(lab, boxes):
    """A sign cut across two boxes, one of which also holds another sign, is named in both: name it once."""
    ns = [str(b['n']) for b in boxes]; line = {str(b['n']): b['line'] for b in boxes}; n = 0
    for a, b in zip(ns, ns[1:]):
        x, y = lab[a], lab[b]
        if line[a] != line[b] or '!split' not in x + y or '!part' not in x + y:
            continue
        cx = [c for c in x.split() if c[0] != '!']; cy = [c for c in y.split() if c[0] != '!']
        if cx[-1].lstrip('?') != cy[0].lstrip('?'):
            continue
        if len(cy) > 1:
            cy = cy[1:]; lab[b] = ' '.join(cy) + (' !split' if len(cy) > 1 else '') + (' !part' if '!part' in y else '')
        else:
            cx = cx[:-1]; lab[a] = ' '.join(cx) + (' !split' if len(cx) > 1 else '') + (' !part' if '!part' in x else '')
        n += 1
    for k in ns:                       # apply_flags.py reads !part first, so a split box must not carry both
        if '!split' in lab[k]:
            lab[k] = lab[k].replace('!part', '').strip()
    return n


if __name__ == '__main__':
    P, doc, d = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    here = Path(__file__).parent; pr = P / f'pilot_{doc}'; src = P / '_blind' / d / 'labels_first.json'
    a, b = pr / 'ctts/positions', pr / 'ctts_first/positions'
    if a.exists() and any(not filecmp.cmp(f, b / f.name, False) for f in a.glob('*.txt')):
        sys.exit(f'{a} has been edited; not overwritten')
    L = json.load(open(src, encoding='utf-8')); B = json.load(open(pr / 'boxes.json', encoding='utf-8'))
    lost = [(k, x['n']) for k in B for x in B[k] if str(x['n']) not in L.get(k, {})]
    if lost:
        sys.exit(f'{len(lost)} boxes without a label: {lost[:5]}')
    (here / 'labels').mkdir(exist_ok=True)
    shutil.copy(src, here / 'labels' / f'{doc}_first.json'); shutil.copy(src, pr / 'labels_first.json')
    print(doc, 'signs named twice, now once:', sum(once(L[k], B[k]) for k in B))
    json.dump(L, open(pr / 'labels_once.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    for c in (['apply_flags.py', str(pr), str(pr / 'labels_once.json')],
              ['to_ctts.py', str(pr), str(pr / 'labels_applied.json'), '--boxes', 'boxes_applied.json']):
        subprocess.run([sys.executable, str(here.parent / c[0])] + c[1:], check=True)
    shutil.rmtree(pr / 'ctts_first', ignore_errors=True); shutil.copytree(pr / 'ctts', pr / 'ctts_first')
