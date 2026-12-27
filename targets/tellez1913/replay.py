"""Mechanical replay for tellez1913 (oct14.runs + oct15.runs under 99-entry outside-sourced unified_bravo_key.tsv)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "unified_bravo_key.tsv",
    "transcription": "oct14.runs",
    "reading": "reading_oct14_2026-12-25.md",
}

OCT14_READ = [
    "materiald[e]repa[?]cion",
    "lareparacion",
    "laredo",
    "deesaplaza",
    "trenreparacion",
    "co[m]pletamentedestru[i]da",
    "desviasen",
    "puentes",
]

OCT15_READ = [
    "estadestru[i]da",
    "fuerza",
    "mande",
    "relevara",
    "detenida",
    "pr[o]pi[o]para",
    "r[o][d]r[i]guezmarchala[?]dosin",
    "relevo",
    "esimposib[l]e",
    "elementos",
    "[?]dosin",
    "mani[o]br[??]",
    "fuerzae[m]pleada",
    "amagado",
    "marcha[?]",
    "au[x][i]lio",
    "fuerzas",
    "rebeldes",
    "re[?]strucion",
    "temo",
    "sinnoticias",
]


def load_key():
    mp = {}
    for ln in (HERE / "unified_bravo_key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].isdigit():
            mp[parts[0]] = parts[1].strip()
    return mp


def mechanical():
    mp = load_key()
    for prefix, fname in [("oct14", "oct14.runs"), ("oct15", "oct15.runs")]:
        lines = [ln.strip() for ln in (HERE / fname).read_text(encoding="utf-8").splitlines() if ln.strip()]
        for idx, ln in enumerate(lines, 1):
            pairs = []
            for t in ln.split():
                pairs.append((t, mp.get(t, "?")))
            yield f"{prefix}_L{idx:02d}", [pairs]


def reading():
    res = {}
    for idx, s in enumerate(OCT14_READ, 1):
        res[f"oct14_L{idx:02d}"] = s
    for idx, s in enumerate(OCT15_READ, 1):
        res[f"oct15_L{idx:02d}"] = s
    return res


if __name__ == "__main__":
    mp = load_key()
    n_tot, n_map = 0, 0
    for _, runs in mechanical():
        for pairs in runs:
            for c, p in pairs:
                n_tot += 1
                if p != "?":
                    n_map += 1
    print(f"Replayed {n_tot} groups ({n_map} mapped, {n_tot - n_map} unmapped/illegible '?').")
