import re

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

ROMANS = ["I","II","III","IV","V","VI","VII","VIII","IX","X",
          "XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX"]
R = {r: i + 1 for i, r in enumerate(ROMANS)}

def norm(s):
    s = s.lower().translate(str.maketrans("àèéìòùâêîôûü", "aeeiouaeiouu"))
    return re.sub(r"[^a-z]", "", s)

norm_lines = [norm(x) for x in KEY_LINES]

# Write key.tsv for all used coordinates
used = set()
tokens = []
cur = None
for l in open("texts/tokens_all.txt", encoding="utf-8"):
    if "|" not in l or l.startswith("#"):
        continue
    tid, tok = l.strip().split("|")
    coords = []
    for p in tok.split("."):
        if p in R:
            cur = R[p]
        else:
            pos = int(p)
            coords.append((cur, pos))
            used.add((cur, pos))
    tokens.append((tid, tok, coords))

with open("key.tsv", "w", encoding="utf-8") as kf:
    kf.write("cipher\tplain\tnote\n")
    for r, pos in sorted(used):
        ch = norm_lines[r - 1][pos - 1]
        note = f"line {r}: {KEY_LINES[r - 1]}" if pos == min(p for rr, p in used if rr == r) else ""
        kf.write(f"R.{r}.{pos}\t{ch}\t{note}\n")

with open("transcription.txt", "w", encoding="utf-8") as tf, open("decryption.txt", "w", encoding="utf-8") as df:
    for tid, tok, coords in tokens:
        dec = "".join(norm_lines[r - 1][p - 1] for r, p in coords)
        tf.write(f"{tid}\t{tok}\n")
        df.write(f"{tid}\t{tok}\t{dec}\n")

print(f"Decoded {len(tokens)} cipher groups across {len(used)} distinct key coordinates.")
