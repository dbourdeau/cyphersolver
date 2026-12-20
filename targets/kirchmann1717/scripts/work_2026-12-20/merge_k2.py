"""merge_k2.py: merge A/ and B/ of the third batch with the rule of targets/kirchmann1717/scripts/rebuild_jan1717.py."""
import sys, importlib.util
from pathlib import Path
H = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('rb', sys.argv[1]); rb = importlib.util.module_from_spec(spec); spec.loader.exec_module(rb)
rb.RAW = H
(H/'merged').mkdir(exist_ok=True)
for p in sys.argv[2:]:
    runs = rb.merge_page(p)
    with open(H/'merged'/(p+'_merged.tsv'), 'w', encoding='utf-8') as f:
        f.write('run_no\tpage\tanchor_words\tnumbers\tnotes\n')
        for i, (a, t) in enumerate(runs, 1): f.write('%d\t%s\t%s\t%s\t\n' % (i, p, a[-60:], ' '.join(t)))
    n = sum(len(t) for _, t in runs); d = sum(1 for _, t in runs for x in t if x.startswith('{'))
    print(p, n, 'groups;', d, 'doubtful')
