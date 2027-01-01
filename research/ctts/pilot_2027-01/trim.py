"""Keep only the first four bands (lines 1-12) of each pilot project.  python trim.py PROJECTS_DIR"""
import json, re, sys
from pathlib import Path
for p in sorted(Path(sys.argv[1]).glob('pilot_*')):
    b = json.load(open(p / 'boxes.json', encoding='utf-8'))
    b = {k: v for k, v in b.items() if int(re.search(r'_b(\d+)', k)[1]) <= 4}
    for d in ('images', 'overlay'):
        for f in (p / d).glob('*.png'):
            if f.name not in b:
                f.unlink()
    json.dump(b, open(p / 'boxes.json', 'w', encoding='utf-8'), indent=1)
    print(p.name, {k: len(v) for k, v in b.items()})
