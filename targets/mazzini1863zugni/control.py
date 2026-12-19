import re, random, collections
# Control test: real key (Berchet, Il Rimorso, stanzas 1-3, lines 1-20) vs 2,000 per-line letter shuffles
KEY_LINES = [
    "Ella è sola, dinanzi le genti;",
    "Sola, in mezzo dell'ampio convito:",
    "Nè alle dolci compagne ridenti",
    "Osa intender lo sguardo avvilito:",
    "Vede ferver tripudj e carole,",
    "Ma nessuno l'invita a danzar;",
    "Ode intorno cortesi parole,",
    "Ma ver lei neppur una volar.",
    "Un fanciullo che madre la dice",
    "S'apre il passo, le corre al ginocchio,",
    "E co' baci la lagrima elice",
    "Che a lei gonfia tremava nell'occhio.",
    "Come rosa, è fiorente il fanciullo;",
    "Ma nessuno a mirarlo rista.",
    "Per quel pargolo un vezzo, un trastullo,",
    "Per la madre un saluto non v'ha.",
    "Se un ignaro domanda al vicino",
    "Chi sia mai quella mesta pensosa",
    "Che su i ricci del biondo bambino",
    "La bellissima faccia riposa;",
]

def norm(s):
    s = s.lower().translate(str.maketrans("àèéìòùâêîôûü", "aeeiouaeiouu"))
    return re.sub(r"[^a-z]", "", s)

R = {"I":1,"II":2,"III":3,"IV":4,"V":5,"VI":6,"VII":7,"VIII":8,"IX":9,"X":10,
     "XI":11,"XII":12,"XIII":13,"XIV":14,"XV":15,"XVI":16,"XVII":17,"XVIII":18,"XIX":19,"XX":20}

# Expected Italian stems/words (after j->i normalization) for all checkable tokens
EXPECTED = {
    "11056_A1": "catoli",
    "11056_A2": "ravenna",
    "11056_A3": "friuli", # friule in unedited key (pos 6=e vs pos 17=j)
    "11056_A3b": "fri",
    "11056_A3c": "fr",
    "11056_A4": "bom",
    "11056_A5": "rav",
    "11057_B1": "quest",
    "11057_B2": "anno",
    "11057_B3": "fr",
    "11057_B4": "boll",
    "11057_B5": "centr",
    "11057_B6": "sud",
    "11057_B8": "nucleo",
    "11057_B9": "com",
    "11057_B10": "ven",
    "11057_B11": "forte",
    "11057_B12": "danaro",
    "11057_B13": "fatto",
    "11057_B14": "morte",
    "11057_B15": "diperego",
    "11057_B16": "sentenza",
    "11057_B17": "var",
    "11057_B18": "sav",
    "11052_C1": "comit",
    "11052_C2": "occ",
    "11052_C3": "ulto",
    "11052_C4": "ven",
    "11052_C5": "friuli",
    "11052_C6": "agire",
    "11053_D1": "cali",
    "11053_D2": "bro",
    "11053_D3": "compra",
    "11053_D4": "il",
    "11053_D5": "via",
    "11054_E1": "ma",
    "11054_E2": "zzamo",
    "11054_E3": "parma",
    "11055_F1": "bolle",
    "11055_F2": "tari",
    "11055_F3": "b",
    "11055_F4": "asso",
    "11055_F5": "fire",
    "11055_F6": "nz",
    "11051_G1": "sei", # sli in unedited key (pos 2=l vs pos 5=e)
    "11051_G2": "mesi",
    "11051_G3": "polon",
    "11051_G4": "mezzi",
    "11051_G5": "mil",
    "11051_G6": "mil",
    "11051_G7": "per",
    "11051_G8": "reali",
    "11051_G9": "venezia",
    "11051_G10": "mil",
}

def parse_toks():
    out = []
    cur = None
    for l in open("texts/tokens_all.txt", encoding="utf-8"):
        if "|" not in l or l.startswith("#"):
            continue
        tid, tok = l.strip().split("|")
        # reset cur only if token starts with Roman, else carry over (for B15)
        coords = []
        for p in tok.split("."):
            if p in R:
                cur = R[p]
            else:
                coords.append((cur, int(p)))
        out.append((tid, coords))
    return out

def decode(lines, coords):
    return "".join(lines[r-1][p-1] if p <= len(lines[r-1]) else "?" for r, p in coords).replace("j", "i")

toks = parse_toks()
real_lines = [norm(x) for x in KEY_LINES]
real_hits = sum(1 for tid, c in toks if tid in EXPECTED and decode(real_lines, c) == EXPECTED[tid])
total_check = sum(1 for tid, _ in toks if tid in EXPECTED)
print(f"Real key exact matches: {real_hits}/{total_check} (11056_A3 'friule' and 11051_G1 'sli' differ by 1 letter each; 11051_G4 gives 'omezzi' from the printed Arabic 2.)")

rng = random.Random(20261218)
max_shuf = 0
ge_real = 0
for _ in range(2000):
    shuf = []
    for l in real_lines:
        a = list(l)
        rng.shuffle(a)
        shuf.append("".join(a))
    h = sum(1 for tid, c in toks if tid in EXPECTED and decode(shuf, c) == EXPECTED[tid])
    if h > max_shuf:
        max_shuf = h
    if h >= real_hits:
        ge_real += 1
print(f"2,000 per-line shuffles: max={max_shuf}/{total_check}, >= real: {ge_real}/2000")
