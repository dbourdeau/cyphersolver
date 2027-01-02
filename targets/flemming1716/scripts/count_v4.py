"""Words that key v4, or key v5 with --v5, adds to the count of reading/<doc>.md (key v3): a hole that is only a code the later key names, or a word whose
only mark is [k] standing for a group 48. Nothing else changes: w and v are one letter in the count. Run from targets/flemming1716/."""
import csv, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / 'scripts'))
import decode as D
V4 = D.load_key(HERE / 'key' / 'key_v4.tsv')
V5 = D.load_key(HERE / 'key' / 'key_v5.tsv')
V3 = D.load_key(HERE / 'key' / 'key_v3.tsv')
NEW = {n for n in dict.keys(V4) if n not in V3}
NEW5 = {n for n in dict.keys(V5) if n not in V3 or V5[n] != V3[n]}   # 137: V.E. in key v3, Manteuffel in key v5


def added(path, v5=False):
    key, new = (V5, NEW5) if v5 else (V4, NEW)
    doc = path.stem
    src = HERE / 'transcription' / (doc + '_settled.tsv')
    if not src.exists():
        src = next(HERE.glob('*/transcription/%s_settled.tsv' % doc))
    runs48 = {r['run_no'] for r in csv.DictReader(open(src, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if re.search(r'(?<![\d|{])48(?![\d|}])', r['numbers'])}
    out = []
    for line in path.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(\d+(?:\+\d+)*)\.\s', line)
        if not m:
            continue
        for w in ' '.join(re.findall(r'⟦([^⟧]*)⟧', line)).split():
            c = re.fullmatch(r"(?:[dl]')?\[(\d+)\]", w)
            if c and int(c.group(1)) in new:
                out.append((m.group(1), w, key[int(c.group(1))][1]))
            elif w.count('[') == 1 and '[k]' in w and set(m.group(1).split('+')) & runs48:
                out.append((m.group(1), w, w.replace('[k]', 'k')))
    return out


if __name__ == '__main__':
    n = 0
    for p in sorted((HERE / 'reading').glob('*.md')) + sorted((HERE / 'manteuffel-aug1716b' / 'reading').glob('*.md')):
        for a in added(p, '--v5' in sys.argv):
            n += 1
            print(p.stem, *a, sep='\t')
    print('words added:', n)
