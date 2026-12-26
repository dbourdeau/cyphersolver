"""Write validation.tsv for docs/_validate.py: every unit of transcription.txt (the keeper's digits
and the letters he wrote as themselves) with its value from key.tsv; the key's own output, not the corrected
reading. All passages, in leaf order. The capital letters E O and E Po (not read) are left out.
python targets/sanford1822/mk_validation.py"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import replay
K = replay.key()
out = ['# model: en-modern', '# source: transcription.txt with key.tsv', '# note: uncorrected key output; plain letters carry themselves']
for d, ws in replay.docs().items():
    for w in ws:
        out += [f'{u}\t{replay.value(u, K)}' for u in w if not u.startswith('=')] if ''.join(w) not in ('E', 'O', 'Po') else []
(H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(H.name, len(out) - 3, 'pairs')
