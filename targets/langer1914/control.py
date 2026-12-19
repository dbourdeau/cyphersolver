"""Control: does a random key do as well as key.tsv? Keep the word boundaries of reading.md, give the 20 signs a random
permutation of the same 20 letters, and count words that are common West Slavic function words (fixed list below,
grammar words only, not taken from this card's content words). 2000 random keys. Run: python control.py"""
import random
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

COMMON = set("""a aj ale alebo ako ak by bol boli bola co do ja je jak jako ked len ma mi moc my na nie no o od on ona
po pod pre pri s sa se sme som so ste ta tak ten tie tim to tu tym u uz v vam vas vo vy z za ze zo""".split())

units = rp.mechanical()[0][1][0]
signs = [u for u, v in units]
lens = [len(w) for w in rp.reading()["card"].split()]
key = rp.key()


def words(k):
    s = "".join("#" if u == "#" else k[u] for u in signs)
    out, i = [], 0
    for n in lens:
        out.append(s[i:i + n]); i += n
    return out


def score(k):
    return sum(w in COMMON for w in words(k))


real = score(key)
rng = random.Random(5504)
letters = list(key.values())
cipher = list(key.keys())
null = []
for _ in range(2000):
    rng.shuffle(letters)
    null.append(score(dict(zip(cipher, letters))))
mean = sum(null) / len(null)
sd = (sum((x - mean) ** 2 for x in null) / len(null)) ** 0.5
print(f"key.tsv: {real} of {len(lens)} words are common function words")
print(f"2000 random keys: mean {mean:.2f}, sd {sd:.2f}, max {max(null)}; z = {(real - mean) / sd:.1f}")
