"""Règle du 平密 de 1926, réécrite depuis le seul texte de BRIEF-SECOND-CONTROLE.md.

Choix faits avant la mesure, là où le texte est muet :
- premier chiffre > 9 (n > 8100) : None ;
- n = 0000 (m = -1), ou n qui n'est pas quatre chiffres ASCII : None.
"""
TENS = "0864297531"
UNITS = "2468013579"


def encode(n):
    if len(n) != 4 or not (n.isascii() and n.isdigit()):
        return None
    m = int(n) - 1
    if m < 0:
        return None
    p, rest = divmod(m, 100)
    a, b = divmod(p, 9)
    if a + 1 > 9:
        return None
    t, u = divmod(rest, 10)
    return f"{a + 1}{b + 1}{TENS[t]}{UNITS[u]}"


if __name__ == "__main__":
    assert encode("6511") == "8382"
    out = [encode(f"{i:04d}") for i in range(10000)]
    ok = [g for g in out if g]
    print("exemple 6511 ->", encode("6511"), "| groupes", len(ok), "distincts", len(set(ok)),
          "| None", out.count(None), "| 8100 ->", encode("8100"), "| 8101 ->", encode("8101"))
