"""Search the classical Arabic verse corpus for the lines of 1r.2 (f. 1r), letters only.

python targets/ljs51corpus/red_1r_verse.py <transcription.tsv> [--soft] [--span 2]

Each cipher line (and each run of --span consecutive lines) becomes a regular expression: a sure gloss or a trusted
sign type fixes its slot (a dotless tooth allows ب ت ث ن ي), a probable gloss also fixes it with --soft, any other
slot is any letter; slots of one trusted type must be the same letter (they are: the type fixes it). The alif-with-
three-dots marks are dropped (word spaces). The corpus (lang/corpora/ar-classical-poetry.txt, one verse a line) is
normalised and searched with spaces removed, so a match may run across a verse's words.
"""
import argparse, csv, re, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lang import lm

AR = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوية'
TEETH = 'بتثني'
TRUST = {'B': 'ا', 'C4': 'ل', 'N': 'ب', 'E': 'ر', 'D2': 'و', 'G1': 'ك'}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('tsv'); ap.add_argument('--soft', action='store_true')
    ap.add_argument('--span', type=int, default=1); ap.add_argument('--alif', action='store_true'); a = ap.parse_args()
    rows = [r for r in csv.DictReader((l for l in open(a.tsv, encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    def cls(r):
        g = r['gloss'] if r['gloss'] not in ('', '?') else None
        if r['type'] in TRUST:
            return TRUST[r['type']]
        if g and (r['conf'] == 'sure' or a.soft):
            return TEETH if g in ('ٮ', 'ں') else lm.norm(g, 'arabic')
        return None
    lines = collections.OrderedDict()
    for r in rows:
        if a.alif and r['div_before'] == '1':
            lines.setdefault(r['sign'].split('.')[0], []).append('ا')   # the mark read as alif
        lines.setdefault(r['sign'].split('.')[0], []).append(cls(r))
    print('normalising the corpus ...', flush=True)
    text = (ROOT / 'lang/corpora/ar-classical-poetry.txt').read_text(encoding='utf-8')
    verses = [re.sub('[^' + AR + ']', '', lm.norm(v, 'arabic')) for v in text.splitlines()]
    flat = '\n'.join(verses)
    keys = list(lines)
    for i in range(len(keys) - a.span + 1):
        ks = keys[i:i + a.span]
        sl = [c for k in ks for c in lines[k]]
        fixed = sum(1 for c in sl if c)
        pat = ''.join('[' + c + ']' if c else '[' + AR + ']' for c in sl)
        hits = [(m.start(), m.group()) for m in re.finditer('(?=(' + pat + '))', flat)]
        print(f'lines {"+".join(ks)}: {len(sl)} slots, {fixed} fixed, {len(hits)} hits')
        for pos, _ in hits[:6]:
            v0 = flat.rfind('\n', 0, pos) + 1; v1 = flat.find('\n', pos)
            vi = flat.count('\n', 0, pos)
            print('   ', flat[pos:pos + len(sl)], '|', text.splitlines()[vi][:120])


if __name__ == '__main__':
    main()
