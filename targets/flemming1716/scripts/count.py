"""Count cipher words and holes in each reading, and the groups in each settled transcription.

Usage: python scripts/count.py        (run from targets/flemming1716/)

Words: the words inside the cipher marks of reading/<doc>.md. A hole is a word that carries a square-bracket mark
(supplied or corrected letter, guessed word, unread stretch, code with no value). The repository's own measure,
research/reading_audit/v10_relabel.py, is printed beside it when the checkout has it.
"""
import csv, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parent.parent


def own_count(text):
    body = text.split('## Reading', 1)[1].split('\n## ', 1)[0]
    words = holes = 0
    for seg in re.findall(r'⟦([^⟧]*)⟧', body):
        seg = re.sub(r'\[([^\]]*)\]', lambda m: '[' + m.group(1).replace(' ', '_') + ']', seg)
        for w in seg.split():
            if not re.search(r'[^\W_]|\[', w):
                continue
            words += 1
            holes += '[' in w
    return words, holes


def groups(path):
    n = d = 0
    with open(path, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            for t in re.findall(r'\{[^}]*\}|\S+', r['numbers']):
                n += 1
                d += t.startswith('{')
    return n, d


try:
    sys.path.insert(0, str(ROOT / 'research' / 'reading_audit'))
    import v10_relabel as v10
except Exception:
    v10 = None

if __name__ == '__main__':
    print('doc\tgroups\tdoubtful\tcipher_words\tholes\tread_share\trepo_measure')
    for p in sorted((HERE / 'reading').glob('*.md')):
        doc = p.stem
        src = HERE / 'transcription' / (doc + '_settled.tsv')
        g, d = groups(src if src.exists() else next(HERE.glob('*/transcription/' + doc + '_settled.tsv')))
        text = p.read_text(encoding='utf-8')
        w, h = own_count(text)
        repo = ''
        if v10:
            try:
                m = v10.measure_text(text, v10.declaration(text))
                repo = '%d words, %d holes, share %s (%s)' % (m['words'], m['holes'], m['share'], m['split'])
            except Exception as e:
                repo = 'error: %s' % e
        print('%s\t%d\t%d\t%d\t%d\t%.3f\t%s' % (doc, g, d, w, h, 1 - h / w, repo))
