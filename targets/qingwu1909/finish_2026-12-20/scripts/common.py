"""Shared loaders for the qingwu1909 finish work of 20 Dec 2026 (finish_2026-12-20/). Reads the target's own files."""
import csv, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, '..'))          # finish_2026-12-20/
T = os.path.abspath(os.path.join(BASE, '..'))             # targets/qingwu1909/
# Unihan radical/stroke files (Unihan.zip, see ../NOTES.md) are only used to label radicals in structure/pool.tsv;
# set UNIHAN_DIR to an unpacked Unihan folder to fill those columns.  Nothing else depends on them.
UNI = os.environ.get('UNIHAN_DIR', '')

def _rows(path):
    with open(path, encoding='utf8') as f:
        lines = [l for l in f if not l.startswith('#') and l.strip()]
    return list(csv.DictReader(lines, delimiter='\t'))

def key_main():
    """key.tsv -> {code: (char, layer)}"""
    out = {}
    for r in _rows(os.path.join(T, 'key.tsv')):
        out[r['code']] = (r['character'], r['layer'])
    return out

def k1_frozen():
    out = {}
    rows = _rows(os.path.join(T, 'frozen', 'K1_wu_key.tsv'))
    for r in rows:                      # grade C first, so that an A/B row for the same code wins (as in write_readings2.py)
        if r['grade'] not in ('A', 'B'): out[r['code']] = (r['char'], r['grade'])
    for r in rows:
        if r['grade'] in ('A', 'B'): out[r['code']] = (r['char'], r['grade'])
    return out

def k4():
    return {r['code']: r['char'] for r in _rows(os.path.join(T, 'item10_k4', 'freeze', 'K4.tsv'))}

def yao():
    return {r['code']: r for r in _rows(os.path.join(T, 'yao_2026-12-14', 'wu_2190_key.tsv'))}

_CTC = None
def ctc():
    """char -> standard telegraph code (Taiwan table first, then mainland), and code -> char"""
    global _CTC
    if _CTC is None:
        d = json.load(open(os.path.join(T, 'data', 'ctc_unihan.json'), encoding='utf8'))
        inv = {}; fwd = {}
        for tab in ('tw', 'ml'):
            for c, chs in sorted(d[tab].items()):
                fwd.setdefault(c, chs[0])
                for ch in chs:
                    inv.setdefault(ch, c)
        _CTC = (inv, fwd)
    return _CTC

_RS = None
def rs():
    """char -> (radical, residual strokes) from kRSUnicode (first value)"""
    global _RS
    if _RS is None:
        _RS = {}
        for fn in ('Unihan_IRGSources.txt', 'Unihan_RadicalStrokeCounts.txt'):
            p = os.path.join(UNI, fn)
            if not os.path.exists(p):
                continue
            for line in open(p, encoding='utf8'):
                if '\tkRSUnicode\t' in line:
                    cp, _, v = line.rstrip('\n').split('\t')
                    c = chr(int(cp[2:], 16))
                    r, s = v.split()[0].split('.')
                    _RS[c] = (int(r.rstrip("'")), int(s))
    return _RS

def settled(cat):
    """body groups (after the 午 marker, and 密 if present) of a telegram, from data/settled_<cat>.tsv"""
    rows = _rows(os.path.join(T, 'data', 'settled_%s.tsv' % cat))
    return rows
