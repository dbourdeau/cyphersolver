"""Mechanical replay for carranza1914dec (catalogue #12997)."""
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
    "P286_R01": "el gral iturbe no ha podido avanzar sobre sonora por falta de elementos",
    "P286_R02": "y puede contar con ellos fue a",
    "P286_R03": "regresando",
    "P286_R04": "no siendole posible",
    "P286_R05": "de estacion don",
    "P287_R01": "a macario gaxiola",
    "P287_R02": "sobre sinaloa",
    "P287_R03": "a gral iturbe un contingente de dos mil hombres",
    "P287_R04": "y tomar guaymas y avanzar al norte",
    "P287_R05": "enviar",
    "P287_R06": "contingente",
    "P287_R07": "y con las que tengo en el istmo",
    "P287_R08": "complet[a]r",
    "P288_R01": "topia durango",
    "P288_R02": "cuando comienzan las operaciones sobre torreon y poder avanzar a durango",
    "P288_R03": "hasta santiago papasquiaro pero llego refuerzo al enemigo y que se vi[o] obligado a retirarse",
    "P288_R04": "que cuenta con dos mil hombres",
    "P288_R05": "muy",
    "P288_R06": "en guadalajara",
    "P289_R01": "que el gral novoa",
    "P289_R02": "en cotija",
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


# Telegrams added on 2 January 2027: transcription_<id>.txt (clear words in [ ]) against reading_<id>.md.
ADDED = {"129-p029": ["key.tsv", "key_added.tsv"]}


def _added():
    import re
    mech, read = [], {}
    for t, keys in ADDED.items():
        k = {}
        for name in keys:
            for l in (HERE / name).read_text(encoding="utf-8").splitlines():
                c = l.split("\t")
                if len(c) > 1 and re.fullmatch(r"\d+|[a-z]", c[0].strip()):
                    k[c[0].strip()] = c[1].strip().lower()
        text = "\n".join(l for l in (HERE / f"transcription_{t}.txt").read_text(encoding="utf-8").splitlines()
                         if not l.startswith("#"))
        runs = [r for r in re.split(r"\[[^\]]*\]", text) if r.split()]
        mech.append((t, [[(g, k.get(g)) for g in r.split()] for r in runs]))
        s = (HERE / f"reading_{t}.md").read_text(encoding="utf-8").split("\n\n", 2)[2]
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
