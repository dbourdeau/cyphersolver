"""Control for schlesien1530: does the key's output read as German because of the key, or would any key do?
Score = cipher words (2+ letters) whose decode is a German word in the repository lexicon (lang/lexicons/de.json.gz,
modern German, so Early New High German spellings are often missed: the score is a floor) or in the clear words of
the same letter (text.txt). Null: the same cipher letters with the key's values shuffled among them (2000 shuffles,
seed 1530). Run from the repository root: python targets/schlesien1530/control.py"""
import gzip, json, os, random, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FOLD = str.maketrans({'ä': 'a', 'ö': 'o', 'ü': 'u', 'ß': 's', 'v': 'u', 'j': 'i', 'y': 'i'})
spec = importlib.util.spec_from_file_location('d', os.path.join(HERE, 'decode.py')); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
KEY = d.key()
LINES = d.lines()
LEX = {w.lower().translate(FOLD) for w in json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', 'de.json.gz')))}
LEX |= {v.lower().translate(FOLD) for lab, toks in LINES for k, v in toks if k == 'w'}
WORDS = [v for lab, toks in LINES for k, v in toks if k == 'c' and len(v) >= 2 and all(ch in KEY for ch in v)]


def score(k):
    return sum(''.join(k[ch] for ch in w).translate(FOLD) in LEX for w in WORDS)


real = score(KEY)
signs = sorted(KEY); vals = [KEY[s] for s in signs]; rng = random.Random(1530); null = []
for _ in range(2000):
    rng.shuffle(vals); null.append(score(dict(zip(signs, vals))))
print(f"real key: {real} of {len(WORDS)} cipher words decode to a German word")
print(f"2000 shuffled keys: mean {sum(null)/len(null):.1f}, max {max(null)}, at or above real: {sum(x >= real for x in null)}")
