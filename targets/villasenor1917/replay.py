"""Mechanical replay for villasenor1917 (catalogue #12995, and #12989: the Larraga telegram, runs P006)."""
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
    "P206_R01": "fuerzas",
    "P206_R02": "cubrian",
    "P206_R03": "diez veces",
    "P206_R04": "hoy estan",
    "P206_R05": "mis ordenes",
    "P206_R06": "puntos",
    "P206_R07": "puntos",
    "P206_R08": "cubren",
    "P206_R09": "fuerzas que",
    "P206_R10": "mis ordenes",
    "P206_R11": "puntos",
    "P206_R12": "comprendidos",
    "P206_R13": "cubren",
    "P206_R14": "ochocientos cincuenta",
    "P206_R15": "operan en las fronteras de",
    "P006_R01": "que enemigo",
    "P006_R02": "mas",
    "P006_R03": "[..] avan[z]a [..] [..]",
    "P006_R04": "encuentro con",
    "P006_R05": "mis fuerzas",
    "P006_R06": "agotado escaso parque",
    "P006_R07": "que lamentar",
    "P006_R08": "enemigo ha",
    "P006_R09": "contrabando de parque y [..]",
    "P006_R10": "me informan [..]",
    "P006_R11": "reciben",
}


def load_key():
    mp = {}
    for name in ("key.tsv", "key_larraga.tsv"):
        for ln in (HERE / name).read_text(encoding="utf-8").splitlines()[1:]:
            parts = ln.split("\t")
            if len(parts) >= 2 and parts[0].strip():
                mp[parts[0].strip()] = parts[1].strip()
    return mp


def mechanical():
    mp = load_key()
    text = "\n".join((HERE / f).read_text(encoding="utf-8") for f in ("ciphertext.txt", "ciphertext_larraga.txt"))
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        rid, ct = ln.split("\t", 1)
        pairs = [(t, mp.get(t, None)) for t in ct.split()]
        yield rid.strip(), [pairs]


def reading():
    return dict(READINGS)


# Telegrams added on 2 January 2027: transcription_<id>.txt (clear words in [ ]) against reading_<id>.md.
ADDED = {"224-p177": ["key.tsv", "key_larraga.tsv", "key_added.tsv"]}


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
