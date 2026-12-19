import urllib.request, re, math, struct, unicodedata
from pathlib import Path

base = Path(".")
# Classic Early Modern Spanish texts from Project Gutenberg:
# 1619 = La Celestina (1499!!), 2000 = Don Quijote (1605), 320 = Lazarillo de Tormes (1554), 49836 = Novelas Ejemplares
urls = [
    "https://www.gutenberg.org/cache/epub/1619/pg1619.txt",  # La Celestina (1499)
    "https://www.gutenberg.org/cache/epub/2000/pg2000.txt",  # Don Quijote (1605)
    "https://www.gutenberg.org/cache/epub/320/pg320.txt",    # Lazarillo de Tormes (1554)
]

raw = []
for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        txt = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore")
        raw.append(txt)
        print(f"Fetched {u}: {len(txt)} chars")
    except Exception as e:
        print(f"Skip {u}: {e}")

full = "\n".join(raw)
# Strip accents (á->a, é->e, ñ->n, ç->c, ü->u) and keep A-Z
nfkd = unicodedata.normalize("NFKD", full)
ascii_str = "".join(c for c in nfkd if not unicodedata.combining(c)).upper()
letters = re.sub(r"[^A-Z]", "", ascii_str)
print(f"Total clean Early Modern Spanish letters: {len(letters)}")

# Build 3-gram (17,576) and 4-gram (456,976) float tables
idx = [ord(c) - 65 for c in letters]
c3 = [0] * (26**3)
c4 = [0] * (26**4)
for i in range(len(idx) - 3):
    a, b, c, d = idx[i], idx[i+1], idx[i+2], idx[i+3]
    c3[(a*26 + b)*26 + c] += 1
    c4[((a*26 + b)*26 + c)*26 + d] += 1

t3 = sum(c3); f3 = math.log(0.01 / t3)
tri = [math.log(x / t3) if x > 0 else f3 for x in c3]
with open(base / "esp_tri.bin", "wb") as f: f.write(struct.pack(f"<{len(tri)}f", *tri))

t4 = sum(c4); f4 = math.log(0.01 / t4)
quad = [math.log(x / t4) if x > 0 else f4 for x in c4]
with open(base / "esp_quad.bin", "wb") as f: f.write(struct.pack(f"<{len(quad)}f", *quad))

print(f"Saved esp_tri.bin (floor={f3:.3f}) and esp_quad.bin (floor={f4:.3f})")
