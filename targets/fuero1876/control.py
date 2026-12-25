#!/usr/bin/env python3
"""5,000-trial random key permutation control for fuero1876 (Catalogue #11500).

Permutes the 26 plaintext values in key.tsv across all 26 cipher numbers and scores
the decoded 31-token Spanish stream under a Spanish character-trigram log-likelihood
model (using lang/lexicons/es.json.gz when run inside the cyphersolver repo, or an
embedded Spanish corpus trigram model when run standalone).
"""
from __future__ import annotations

import collections
import gzip
import json
import math
import pathlib
import random
import statistics
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent

# Representative 19th-century Spanish military/telegraphic corpus (excluding #11500 target text)
_FALLBACK_ES_CORPUS = """
con la presencia de diaz se han alentado todos los revolucionarios y trabajan con mucha actividad
la revolucion mas o menos fuerte tiene que estallar pronto en tamaulipas nuevo leon coahuila y
durango creo indispensable que inmediatamente que se inicia en estos estados deben atenderse para
sofocarla en el acto evitando asi tome mayores proporciones pero esto no sera posible hacerlo si
no se me manda mas fuerza porque no tengo disponibles ni quinientos hombres segun las noticias que
tengo la revolucion debe iniciarse en este rumbo geronimo trevino naranjo y otros se pronunciaron
en lampazos con cerca de trescientos hombres tengo noticia de que esperan a rocha de un momento a
otro falta de dinero y otros elementos no me permiten hacer movimientos creo que companias del
batallon residentes en san luis potosi podrian reforzarme trayendo parque de infanteria del que
carezco enterado de su parte relativo a pronunciamiento pasado manana enviara hacienda fondos
para las atenciones de esa guarnicion en caso necesario auxiliaran a usted martinez y quiroga
gobernador coahuila muy alarmado por proxima revolucion en frontera y laguna manana marcho al
saltillo a arreglar fuerza local y regresare lunes si aparece general rocha cumplire con la orden
que se sirve comunicarme asegurando la lealtad de esta fuerza se de positivo que caballeria
organizar desde luego hombres voluntarios montados y armados por su cuenta pero es necesario que
sus haberes se le pague por la federacion pues el estado me consta no puede hacerlo en fin senor
tengo muy buenos elementos que aprovechar para sofocar la revolucion por estos estados si cuento
con los recursos necesarios sirvase decirme si aprueba organizacion de esta fuerza monterrey
"""


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if "a" <= ch <= "z")


def load_trigram_model() -> tuple[dict[str, float], float, str]:
    candidates = [
        REPO / "lang" / "lexicons" / "es.json.gz",
        HERE.parent / "downloads" / "es.json.gz",
    ]
    p = next((c for c in candidates if c.exists()), candidates[0])
    counts: dict[str, float] = collections.defaultdict(float)
    total = 0.0
    if p.exists():
        with gzip.open(p, "rt", encoding="utf-8") as fh:
            raw = json.load(fh)
        for word, freq in raw.items():
            w = _norm(word)
            if len(w) < 3:
                continue
            weight = math.log1p(freq)
            for i in range(len(w) - 2):
                counts[w[i : i + 3]] += weight
                total += weight
        src = str(p)
    else:
        for word in _FALLBACK_ES_CORPUS.split():
            w = _norm(word)
            if len(w) < 3:
                continue
            for i in range(len(w) - 2):
                counts[w[i : i + 3]] += 1.0
                total += 1.0
        src = "embedded_es_corpus"
    floor = math.log(0.5 / (total + 17576 * 0.5))
    logp = {tg: math.log((c + 0.5) / (total + 17576 * 0.5)) for tg, c in counts.items()}
    return logp, floor, src


def load_key() -> tuple[list[str], list[str]]:
    syms, vals = [], []
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        if parts[0].strip() == "cipher":
            continue
        syms.append(parts[0].strip())
        vals.append(parts[1].strip())
    return syms, vals


def load_tokens() -> list[str]:
    toks = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        if ":" in ln:
            _, rest = ln.split(":", 1)
            toks.extend(rest.strip().split())
    return toks


def score_stream(stream: str, logp: dict[str, float], floor: float) -> float:
    s = _norm(stream)
    if len(s) < 3:
        return floor * 10
    return sum(logp.get(s[i : i + 3], floor) for i in range(len(s) - 2)) / (len(s) - 2)


def main() -> None:
    logp, floor, src = load_trigram_model()
    syms, vals = load_key()
    toks = load_tokens()

    real_map = dict(zip(syms, vals))
    real_stream = "".join(real_map[t] for t in toks if t in real_map)
    real_score = score_stream(real_stream, logp, floor)

    rng = random.Random(20261224)
    trials = 5000
    rand_scores = []
    ge = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        rmap = dict(zip(syms, perm))
        rstream = "".join(rmap[t] for t in toks if t in rmap)
        sc = score_stream(rstream, logp, floor)
        rand_scores.append(sc)
        if sc >= real_score:
            ge += 1

    mean = statistics.mean(rand_scores)
    stdev = statistics.stdev(rand_scores)
    z = (real_score - mean) / stdev if stdev > 0 else float("inf")
    print(f"Model source: {src}")
    print(f"Real decoded stream ({len(real_stream)} chars): {real_stream}")
    print(f"Real trigram score : {real_score:.4f}")
    print(f"Null mean +/- sd   : {mean:.4f} +/- {stdev:.4f} (max={max(rand_scores):.4f})")
    print(f"Z-score            : {z:+.2f}")
    print(f"Hits >= real       : {ge}/{trials} (p < {(ge + 1) / (trials + 1):.5f})")


if __name__ == "__main__":
    main()
