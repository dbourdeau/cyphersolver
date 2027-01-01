"""Latin square: four readers, five documents, one version of each; no reader sees two versions of a document.
python reader_folders.py OUTDIR   (saintluc B is the second run: the first left no text to judge)
(key.json, which says what each text is, stays in this folder: reader_key.json)"""
import json, random, shutil, sys
from pathlib import Path
H = Path(__file__).parent; out = Path(sys.argv[1]); D = ['saintluc', 'esp318', 'sabran', 'mercoeur', 'visconti']; key = {}; rng = random.Random(1)
for r in range(4):
    p = out / f'v{r+1}'; p.mkdir(parents=True, exist_ok=True); shutil.copy(H / 'READER.md', p / 'TASK.md')
    it = [(d, 'ABCD'[(i + r) % 4]) for i, d in enumerate(D)]; rng.shuffle(it); key[f'v{r+1}'] = it
    (p / 'texts.txt').write_text('\n\n'.join(f'== {n}\n' + '\n'.join(json.load(open(H / 'decipher' / f'{d}_{a}{"2" if (d, a) == ("saintluc", "B") else ""}.json', encoding='utf-8'))['plaintext'])
        for n, (d, a) in enumerate(it, 1)) + '\n', encoding='utf-8')
(H / 'reader_key.json').write_text(json.dumps(key, indent=1), encoding='utf-8', newline='\n'); print(key)
