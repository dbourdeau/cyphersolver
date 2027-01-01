"""Mechanical replay for lopezmanzano1916 (catalogue #13044, Clave 43)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}

READINGS = {
    "R01": "jefes reaccionarios que ultimam[e]nte se han rendido",
    "R02": "los hern[a]ndez de zacualpan actualmente con el gral le[c]huga car[v]allo melo u otros de tenango de doria rendido con el gral azuara",
    "R03": "marquez de puebla",
    "R04": "secreta con las partidas enemigas que operan en esta region",
    "R05": "pertrechos y volverse a levantarse a encabezar una nueva insurreccion en esta zona ultimamente h[e] [t]enido conocimiento de que po[r] lucero [y] por conducto de los citados indiv[i]duos se han introducido al enemigo parque y pertrechos de guerra de lo anterior por diversos conductos he tenido noticias",
}


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip()] = parts[1].strip()
    return mp


def mechanical():
    mp = load_key()
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        rid, ct = ln.split("\t", 1)
        pairs = [(t, mp.get(t, None)) for t in ct.split()]
        yield rid.strip(), [pairs]


def reading():
    return dict(READINGS)

# Telegrams added on 1 January 2027: transcription_<id>.txt (clear words in [ ]) against reading_<id>.md.
ADDED = {"75-p116": ["key_clave43.tsv", "key_clave43_p116.tsv"]}


def _added():
    import re
    mech, read = [], {}
    for t, keys in ADDED.items():
        k = {}
        for name in keys:
            for l in (HERE / name).read_text(encoding="utf-8").splitlines():
                c = l.split("\t")
                if len(c) > 1 and c[0].strip().isdigit():
                    k[c[0].strip()] = c[1].strip().lower()
        text = "\n".join(l for l in (HERE / f"transcription_{t}.txt").read_text(encoding="utf-8").splitlines()
                         if not l.startswith("#"))
        text = text.replace("11 76 08 36", "11* 76 08 36")      # Jara: here 11 is j, as in the table
        k["11*"] = "j"
        mech.append((t, [[(g, k.get(g)) for g in r.split()] for r in re.split(r"\[[^\]]*\]", text) if r.split()]))
        s = (HERE / f"reading_{t}.md").read_text(encoding="utf-8").split("\n\n", 2)[2]
        s = s.replace("que⟧ {en}", "⟧ {que en}")        # 05, v in the table, stands where "en" is wanted
        read[t] = " ".join(a or "[%s]" % b.strip("[]{}⟨⟩") for a, b in
                           re.findall("⟦([^⟧]*)⟧|([{⟨][^}⟩]*[}⟩]|\\[\\.\\.\\])", s))
    return mech, read


_mechanical, _reading = mechanical, reading


def mechanical():
    return list(_mechanical()) + _added()[0]


def reading():
    return {**_reading(), **_added()[1]}


if __name__ == "__main__":
    n_tot, n_map = 0, 0
    for _, runs in mechanical():
        for pairs in runs:
            for _, p in pairs:
                n_tot += 1
                if p is not None:
                    n_map += 1
    print(f"Replayed {n_tot} cipher numbers ({n_map} mapped, {n_tot - n_map} unmapped).")
