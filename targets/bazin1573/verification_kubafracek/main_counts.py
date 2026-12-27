"""Agreement with the 1867 print, older main files beside the present ones, by the same script (../print_check/align_print.py):
all pages, pp. 191-194 (corrected) and pp. 195-198 (old labels). The corrected text was made after the print was opened and nine shape
values were fitted with it, so its figure is not a test; the test is heldout_test.py. Run: python -I -B main_counts.py"""
import collections, contextlib, io, pathlib, runpy, sys
T = pathlib.Path(__file__).resolve().parent.parent
FITTED = {l.split('\t')[1] for l in (T / 'verification_kubafracek/main_labels.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.split('\t')[3] == 'yes'}
for name, arg in (('older files', []), ('main files', ['--main'])):
    sys.argv = ['align_print.py'] + arg; b = io.StringIO()
    with contextlib.redirect_stdout(b): g = runpy.run_path(str(T / 'print_check/align_print.py'))
    c = collections.Counter(); w = collections.Counter()
    for i, x in enumerate(g['let']):
        if x[1] != 'sign': continue
        ks = ['pp. 191-194' if x[0] < 'p195' else 'pp. 195-198', 'all']
        if arg and x[0] < 'p195': ks.append('pp. 191-194 without the fitted signs') if x[2] not in FITTED else None
        for k in ks: c[k] += 1; w[k] += g['good'][i]
    print(name); [print(f'  {k}: {w[k]:,} of {c[k]:,} letters = {w[k] / c[k]:.4f}') for k in sorted(c)]
    print('  ' + b.getvalue().splitlines()[1])
    if arg:
        n = collections.Counter(); [n.update(r) for _, r, *_ in g['occ']]
        print('  cover words without a value:', {k: v for k, v in sorted(n.items()) if k not in g['VALUE']})
