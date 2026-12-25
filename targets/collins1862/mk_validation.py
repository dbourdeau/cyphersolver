"""Write validation.tsv for docs/_validate.py: every sign of transcription.txt with its value from key.tsv (the key's own
output). python targets/collins1862/mk_validation.py"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import replay
out = ['# model: en-modern', '# source: transcription.txt with key.tsv', '# note: uncorrected key output; plain letters carry themselves']
for d, ws in replay.mechanical():
    for wd in ws:
        out += [f'{u}\t{v}' for u, v in wd if v]
(H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(H.name, len(out) - 3, 'pairs')
