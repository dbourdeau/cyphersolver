"""Word-token read share for the Cod. 1134 reading files: v2_score's hole expansion, then one whitespace token = one word
(expansions such as v(er)tu stay one word, {LM} tags are dropped, hole-heavy lines are not filtered out)."""
import re, sys, pathlib
ROOT = pathlib.Path(sys.argv[1])
sys.path[:0] = [str(ROOT / 'research' / 'reading_audit'), str(ROOT / 'docs'), str(ROOT)]
import v2_score as v2
for f in sys.argv[2:]:
    b = v2.holes(v2.body_of(pathlib.Path(f).read_text(encoding='utf-8')).replace('{LM}', ''))
    b = re.sub(r'\[l\. \d+\]', ' ', b)
    toks = [t for t in b.split() if re.search(r'[^\W_]', t) or '[?]' in t]
    holes = sum('[?]' in t for t in toks)
    n = len(toks)
    print(f'{pathlib.Path(f).name}: words {n}, holes {holes}, read {n - holes}, read share {(n - holes) / n:.1%}')
