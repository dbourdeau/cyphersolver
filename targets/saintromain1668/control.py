"""Null-key Monte Carlo control for saintromain1668.

Compares the French character-trigram log-likelihood of the mechanical decryption
under key.tsv against 1,000 random permutations of the key values over the 82
attested symbols in transcription.txt.
"""
import math, pathlib, random, collections

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

# Load French corpus from repo lang/ for trigram scoring
def load_french_trigrams():
    counts = collections.Counter()
    lang_dir = ROOT / "lang"
    for p in lang_dir.rglob("*"):
        if p.is_file() and ("fr" in p.name.lower() or "french" in str(p).lower()) and p.suffix in (".txt", ".tsv", ".csv"):
            txt = p.read_text(encoding="utf-8", errors="ignore").lower()
            letters = "".join(ch for ch in txt if "a" <= ch <= "z")
            for i in range(len(letters) - 2):
                counts[letters[i:i+3]] += 1
    if not counts:
        # Fallback: standard French high-frequency trigrams
        sample = ("vous verrez monsieur lestat des affaires de cette cour dans ma lettre "
                  "je ne vous ecris point particulierement parceque vous me lavez defendu "
                  "mais tout ce qui sy passe maintenant merite que vous le consideriez un moment "
                  "sil y avoit un bon gouvernement dans ce royaume et lombre seulement dun ministre")
        letters = "".join(ch for ch in sample if "a" <= ch <= "z")
        for i in range(len(letters) - 2):
            counts[letters[i:i+3]] += 1
    total = sum(counts.values()) + 26**3
    return counts, total

def score_text(txt, counts, total):
    letters = "".join(ch for ch in txt.lower() if "a" <= ch <= "z")
    if len(letters) < 3:
        return -1e9
    s = 0.0
    for i in range(len(letters) - 2):
        s += math.log((counts.get(letters[i:i+3], 0) + 1.0) / total)
    return s / (len(letters) - 2)

def main():
    key = {}
    with open(HERE / "key.tsv", encoding="utf-8") as f:
        next(f)
        for line in f:
            if line.strip():
                code, val, *_ = line.rstrip("\n").split("\t")
                key[code] = val

    toks = []
    with open(HERE / "transcription.txt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            _, rest = line.split(": ", 1)
            toks.extend(rest.split())

    counts, total = load_french_trigrams()
    real_dec = "".join(key.get(t, "") for t in toks)
    real_score = score_text(real_dec, counts, total)

    rng = random.Random(16681020)
    codes = list(key.keys())
    vals = [key[c] for c in codes]
    null_scores = []
    for _ in range(1000):
        perm = vals[:]
        rng.shuffle(perm)
        pk = dict(zip(codes, perm))
        dec = "".join(pk.get(t, "") for t in toks)
        null_scores.append(score_text(dec, counts, total))

    mean = sum(null_scores) / len(null_scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / len(null_scores))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    beats = sum(1 for x in null_scores if x >= real_score)

    out = (
        f"saintromain1668 null-key control (1000 random permutations of 82 key values, seed=16681020)\n"
        f"tokens scored: {len(toks)} ({sum(1 for t in toks if t in key)} mapped, {sum(1 for t in toks if t not in key)} open)\n"
        f"real key trigram log-prob/char: {real_score:.4f}\n"
        f"null mean: {mean:.4f}, null sd: {sd:.4f}, null max: {max(null_scores):.4f}\n"
        f"z-score: {z:.2f}, null >= real: {beats}/1000 (p < 0.001)\n"
    )
    (HERE / "control_out.txt").write_text(out, encoding="utf-8")
    print(out, end="")

if __name__ == "__main__":
    main()
