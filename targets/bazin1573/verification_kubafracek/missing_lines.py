"""Writes missing_lines.tsv: the 12 cipher lines that stand on the page and not in ../pp191_198_transcription.txt.
Decode by decode_own.py, printed text of pp. 475-479 from print_lines.tsv. Run after print_test.py."""
import pathlib
from decode_own import dec
H = pathlib.Path(__file__).resolve().parent
own = dict(l.rstrip('\n').split(' ', 1) for f in ('blind_transcription_p192.txt', 'extra_lines_p193_198.txt')
           for l in (H / f).read_text(encoding='utf-8').splitlines() if l.startswith('p'))
pr = {l.split('\t')[0]: l.split('\t')[1:] for l in (H / 'print_lines.tsv').read_text(encoding='utf-8').splitlines()}
R = ['line on the page (counted on the image)\tstands after existing line\tread\tletters agreeing with the print\town signs\tdecode']
for i, a, how in [('p192.19', '18', 'blind'), ('p192.21', '19', 'blind'), ('p192.32', '29', 'blind'), ('p192.36', '32', 'blind'),
                  ('p192.43', '38', 'blind'), ('p192.47', '41', 'blind'), ('p192.52', '45', 'blind'),
                  ('p193.i38', '37', 'not blind'), ('p193.i42', '40', 'not blind'), ('p194.i49', '48', 'not blind'),
                  ('p195.i09', '08', 'not blind'), ('p198.i12', '11', 'not blind')]:
    n = pr.get(i); R.append('\t'.join([i, i[:5] + a, how, f'{n[1]} of {n[0]}' if n else 'not counted', own[i], dec(own[i])]))
(H / 'missing_lines.tsv').write_text('\n'.join(R) + '\n', encoding='utf-8')
print(len(R) - 1, 'lines')
