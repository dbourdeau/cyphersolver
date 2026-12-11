"""Controls for the Cabrera-Amador key on 5782: does the key read this telegram, which it was not built from?

The key was published from the typed telegram 5765 f. 79 (akmathes, PR #1893), so every sign of 5782 is held out from
it. The two image-only witnesses of 5782 (witnesses/) were transcribed from the scans before any key was applied, so
their decodes test the key without any editing.

Score: mean log10 probability per letter 4-gram under a Spanish model built from the OCR text of the 1918 Libro Rojo
(Candido Aguilar, comp., Labor internacional de la Revolucion Constitucionalista de Mexico; INEHRM reprint, Internet
Archive item aguilar-candido-comp.-labor-internacional-de-la-revolucion-constitucionalista-de, full text), accents and
everything but a-z removed. The telegram is not in that text (PRIOR_ART.md). The text is fetched from the Internet
Archive into data/ (git-ignored) and checked against the SHA-256 in sources.tsv, or read from a path given.
Controls: (1) random reciprocal keys, (2) the key on letter-shuffled ciphertext, (3) planted: Libro Rojo passages of
the same length enciphered with the key and corrupted at the witnesses' difference from the reread transcription.

    python3 targets/cabrera1916/controls.py [libro_rojo_ia.txt]   -> controls.json (a few seconds)
"""
import csv, hashlib, json, math, random, re, sys, unicodedata, urllib.request
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay
KEY = replay.KEY
PAIRS = sorted({"".join(sorted(p)) for p in KEY.items()})


def corpus_text():
    with (HERE / "sources.tsv").open(encoding="utf-8", newline="") as f:
        src = next(r for r in csv.DictReader(f, delimiter="\t") if r["name"] == "libro_rojo_ia.txt")
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "data" / src["name"]
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        req = urllib.request.Request(src["url"], headers={"User-Agent": "Mozilla/5.0 (cyphersolver replay)"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != src["sha256"]:
        raise SystemExit(f"{path}: SHA-256 differs from sources.tsv")
    return raw.decode("utf-8", errors="replace")

random.seed(57820508)
AZ = "abcdefghijklmnopqrstuvwxyz"

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))

corpus = norm(corpus_text())
N = 4
cnt = Counter(corpus[i:i + N] for i in range(len(corpus) - N + 1))
tot = sum(cnt.values()); FLOOR = math.log10(0.01 / tot)
LP = {g: math.log10(c / tot) for g, c in cnt.items()}
def score(p):
    if len(p) < N: return float("nan")
    return sum(LP.get(p[i:i + N], FLOOR) for i in range(len(p) - N + 1)) / (len(p) - N + 1)

def dec(c, key=KEY):
    return "".join(key[ch] for ch in c)

def witness(doc, name):
    out = []
    for l in (HERE / "witnesses" / name).read_text(encoding="utf-8").replace("\r", "").splitlines():
        if l.startswith("#"): continue
        l = re.sub(r"\{[^}]*\}", " ", l)                 # clear words
        l = re.sub(r"\[([^|\]]*)\|[^\]]*\]", r"\1", l)   # [x|y] -> x
        out.append(re.sub(r"[^a-z]", "", l.lower()))
    return "".join(out)

def rand_recip():
    L = list(AZ); random.shuffle(L)
    k = {}
    for i in range(0, 26, 2):
        k[L[i]] = L[i + 1]; k[L[i + 1]] = L[i]
    return k

def controls(c, n=2000):
    s_true = score(dec(c))
    rk = sorted(score(dec(c, rand_recip())) for _ in range(n))
    sh = []
    for _ in range(n):
        L = list(c); random.shuffle(L); sh.append(score(dec("".join(L))))
    sh.sort()
    mu = sum(rk) / n; sd = (sum((x - mu) ** 2 for x in rk) / n) ** 0.5
    mu2 = sum(sh) / n; sd2 = (sum((x - mu2) ** 2 for x in sh) / n) ** 0.5
    return dict(letters=len(c), score_true_key=round(s_true, 4),
                random_reciprocal_keys=dict(n=n, mean=round(mu, 4), sd=round(sd, 4), best=round(rk[-1], 4),
                                            z_true=round((s_true - mu) / sd, 1), n_ge_true=sum(x >= s_true for x in rk)),
                shuffled_ciphertext=dict(n=n, mean=round(mu2, 4), sd=round(sd2, 4), best=round(sh[-1], 4),
                                         z_true=round((s_true - mu2) / sd2, 1), n_ge_true=sum(x >= s_true for x in sh)))

res = {"model": dict(corpus="Libro Rojo (1918), Internet Archive full text", letters=len(corpus), ngram=N),
       "key": {"pairs": PAIRS, "source": "key.tsv: the 24 letters of PR #1893 (akmathes) and j/k added here"}}

A, B = witness("5782", "witness_A.txt"), witness("5782", "witness_B.txt")
res["5782_witness_A_image_only"] = controls(A)
res["5782_witness_B_image_only"] = controls(B)

# the reread transcription (transcription.txt): sheet letters only (illegible dropped), and with the needed letters
toks = [s for run in replay.runs() for s in run]
sheet = "".join(t[0] for t in toks if t[0] not in ("", "?"))
need = "".join(t[1] for t in toks)
res["5782_reread_sheet_letters"] = controls(sheet, 500)
res["5782_reread_with_repairs"] = dict(letters=len(need), score_true_key=round(score(dec(need)), 4))

# natural level: Libro Rojo passages of the same length
nat = sorted(score(corpus[i:i + len(need)]) for i in random.sample(range(0, len(corpus) - len(need)), 2000))
res["libro_rojo_passages_same_length"] = dict(n=2000, p05=round(nat[100], 4), median=round(nat[1000], 4), p95=round(nat[1900], 4))

# planted control: encipher Libro Rojo passages, corrupt at the witnesses' error rate against the reread, decode
def err_rate(w):
    # crude: 1 - (longest-common-subsequence-free estimate) -> use difflib ratio against the reread sheet letters
    import difflib
    return 1 - difflib.SequenceMatcher(None, w, sheet, autojunk=False).ratio()
eA, eB = err_rate(A), err_rate(B)
res["witness_vs_reread_difference"] = dict(A=round(eA, 4), B=round(eB, 4))
def planted(rate, n=500):
    out = []
    for _ in range(n):
        i = random.randrange(0, len(corpus) - len(need))
        c = dec(corpus[i:i + len(need)])           # reciprocal key: encipher = decipher
        c = "".join(random.choice(AZ) if random.random() < rate else ch for ch in c)
        out.append(score(dec(c)))
    out.sort()
    return dict(n=n, corruption=round(rate, 4), p05=round(out[n // 20], 4), median=round(out[n // 2], 4), p95=round(out[-n // 20], 4))
res["planted_libro_passages_corrupted_like_A"] = planted(eA)
res["planted_libro_passages_corrupted_like_B"] = planted(eB)

(HERE / "controls.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
print(json.dumps(res, indent=1))
