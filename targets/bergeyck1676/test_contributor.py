"""Prueba de la tabla de la cifra francesa de Bergeyck en una carta que no se usó para hacerla (1-7-1676). Uso: python3 -I analisis/prueba_1jul1676.py .
Medida: letras de la cifra que salen, en el mismo orden, en la copia en claro de la época. Control: 1.000 tablas con los valores barajados."""
import json, pathlib, random, re, runpy, sys, unicodedata
R = pathlib.Path(sys.argv[1]); T = runpy.run_path(str(R / "analisis/tabla_bergeyck.py"))["TABLA"]
NOM = {"[V.E.]": "ve", "[Flandre]": "flandre", "[S.M.]": "sm", "[Roy]": "roy"}
def norma(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if c.isascii() and c.isalpha()); return s.replace("j", "i").replace("y", "i").replace("v", "u")
def bloques(f):
    d, k = {}, None
    for l in (R / f).read_text(encoding="utf-8").splitlines():
        if l.startswith("#") or not l.strip(): continue
        if l.startswith("@"): k = l; d[k] = []; continue
        d[k].append(l)
    return d
def lcs(a, b):
    P = {}
    for i, c in enumerate(a): P[c] = P.get(c, 0) | 1 << i
    m = (1 << len(a)) - 1; S = m
    for c in b: u = S & P.get(c, 0); S = ((S + u) | (S - u)) & m
    return len(a) - bin(S).count("1")
C, L = bloques("transcripcion/prueba_1jul1676_cifra.txt"), bloques("transcripcion/prueba_1jul1676_claro.txt")
def lee(t, sg): return norma("".join(NOM.get(t.get(x.rstrip("?"), ""), re.sub(r"\[.*\]", "", t.get(x.rstrip("?"), ""))) for x in sg))
def mide(t): 
    n = d = 0
    for k in C:
        r = lee(t, [x for l in C[k] for x in l.split() if x != "[..]"]); n += lcs(norma(" ".join(L[k])), r); d += len(r)
    return n, d
n, d = mide(T); rng = random.Random(20281676); ks = sorted(k for k in T if T[k] and not T[k].startswith("[")); az = []
for _ in range(1000):
    v = [T[k] for k in ks]; rng.shuffle(v); a, b = mide({**T, **dict(zip(ks, v))}); az.append(a / b)
sg = [x.rstrip("?") for k in C for l in C[k] for x in l.split() if x != "[..]"]; sin = sorted({x for x in sg if x not in T})
res = {"signos": len(sg), "signos_sin_valor": sin, "letras_leidas": d, "letras_en_orden_en_el_claro": n, "proporcion": round(n / d, 3), "barajadas_media": round(sum(az) / 1000, 3), "barajadas_maxima": round(max(az), 3)}
(R / "resultados/prueba_1jul1676.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(json.dumps(res, ensure_ascii=False))
for k in C:
    for l in C[k]: print(k, "·".join(T.get(x.rstrip("?"), "{" + x + "}") for x in l.split() if x != "[..]"))
