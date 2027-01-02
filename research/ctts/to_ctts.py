"""Write a CTTS project from candidate boxes and labels, so a person can open and correct it in CTTS.

CTTS (CrypTool Transcriber & Solver, github.com/CrypToolProject/CTTS) restores a project from two plain-text files in its
working directory (util/Positions.java, util/Colors.java):
  positions/<image without extension>_positions.txt   one sign per line: "x y w h type", in image pixels
  colors.txt                                           one line per symbol type: "<colour>;<name>;<order>"
A symbol type is identified by a colour from a fixed list (Colors.colorSet(), reproduced in color_set() below); the
type number in a positions line is the index into that list, and the name in colors.txt is the transcription value.

  python to_ctts.py PROJECT_DIR LABELS_JSON [--boxes boxes_applied.json]
PROJECT_DIR holds images/ and boxes.json (from segment.py). Boxes labelled _junk are left out, _clear is kept as its own
type so it can be checked, and a box flagged !split or !part keeps its first reading with the flag in the type name
(e.g. "15 !split") so that all such boxes sit together in CTTS's symbol-type view. Writes into PROJECT_DIR/ctts/.
"""
import json
import shutil
import sys
from pathlib import Path


def color_set():
    """Colors.colorSet() of CTTS 3.7.0: JavaFX Color.toString() of each colour, in CTTS's order."""
    base = [0, 255 // 3, 255 // 2, 2 * 255 // 3, (255 + 2 * 255 // 3) // 2, 255]
    ext1 = [(255 - 2 * 255 // 3) // 2]
    ext2 = [17 * 3, 34 * 3, 51 * 3, 68 * 3, 81 * 3]
    out = []
    for barr in (base, ext1, ext2):
        for r in base:
            for g in base:
                for b in barr:
                    if r + g + b == 0:
                        continue
                    out.append('0x%02x%02x%02x%02x' % (r, g, b, 255))
    assert len(out) == len(set(out))
    return out


def type_name(label):
    label = (label or '?').strip()
    flag = ''
    for f in ('!split', '!part'):
        if f in label:
            flag = ' ' + f
            label = label.replace(f, '').strip()
    first = label.split()[0] if label.split() else '?'
    return (first + flag).replace(';', ',')


def main():
    proj = Path(sys.argv[1]); labels = json.load(open(sys.argv[2], encoding='utf-8'))
    bfile = sys.argv[sys.argv.index('--boxes') + 1] if '--boxes' in sys.argv else 'boxes.json'
    boxes = json.load(open(proj / bfile, encoding='utf-8'))
    out = proj / 'ctts'
    out.mkdir(exist_ok=True)
    for p in out.iterdir():            # clear the contents, keep the folder (a shell may be sitting in it)
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    (out / 'positions').mkdir()
    colors = color_set()
    names = []                                     # type names in order of first use
    per_image = {}
    for img, bx in boxes.items():
        lab = labels.get(img, {})
        if not isinstance(lab, dict):
            continue
        rows = []
        for b in bx:
            l = lab.get(str(b['n']), '?')
            if l.strip() == '_junk':
                continue
            t = type_name(l)
            if t not in names:
                names.append(t)
            rows.append((b['x'], b['y'], b['w'], b['h'], names.index(t)))
        per_image[img] = rows
        shutil.copy(proj / 'images' / img, out / img)
    if len(names) > len(colors):
        raise SystemExit(f'{len(names)} symbol types, CTTS has {len(colors)} colours')
    for img, rows in per_image.items():
        stem = img.rsplit('.', 1)[0]
        with open(out / 'positions' / f'{stem}_positions.txt', 'w', encoding='utf-8', newline='\n') as fh:
            for x, y, w, h, t in rows:
                fh.write('%f %f %f %f %3d\n' % (x, y, w, h, t))
    # ordering: the symbol-type list in CTTS, sorted plain numbers first, then marked, letters, flags
    order = sorted(range(len(names)), key=lambda i: (('!' in names[i]), names[i].startswith('_'), names[i]))
    rank = {i: k for k, i in enumerate(order)}
    with open(out / 'colors.txt', 'w', encoding='utf-8', newline='\n') as fh:
        for i, c in enumerate(colors):
            if i < len(names):
                fh.write(f'{c};{names[i]};{rank[i]}\n')
            else:
                fh.write(f'{c};;null\n')
    n = sum(len(r) for r in per_image.values())
    print(f'{out}: {len(per_image)} images, {n} signs, {len(names)} symbol types')


if __name__ == '__main__':
    main()
