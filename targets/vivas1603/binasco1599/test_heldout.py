"""Prueba de la tabla cerrada en la parte apartada: la cifra del n.º 59 frente al n.º 60.

Uso: python3 -I analisis/probar_apartada.py . <key.tsv de Cyphersolver targets/vivas1603>

Escrito el 2-1-2027, antes de abrir ninguna imagen de los n.º 59 y 60 (parte_apartada.md).
1. Se lee la cifra del n.º 59 (transcripcion/cifra_59_v1.txt) con la tabla cerrada, sin cambiarla:
   (a) la tabla Cp.39 de Cyphersolver sola (se comprueba su SHA-256); (b) la misma con los códigos nuevos de transcripcion/clave_v1.tsv.
2. Se compara letra a letra con el texto del n.º 60 (transcripcion/descifrado_60_v1.txt), tras alinear con huecos libres en los extremos
   (mismo alineamiento que en Des Mottes 1679 y Champlitte 1595).
3. Control negativo: los mismos grupos barajados 1.000 veces, con semilla fija.
4. Refutada si coinciden menos de la mitad de las letras que salen, o si alguna baraja llega a lo de la copia real.
Un grupo con «?» no da letras. Se igualan v/u, j/i, y/i, ç/z y se quitan acentos. Lo que va entre [ ] en el descifrado se quita.
Escribe resultados/prueba_apartada_v1.txt.
"""
import csv, hashlib, random, re, sys, unicodedata
from pathlib import Path

R = Path(sys.argv[1]); BASE = Path(sys.argv[2])
SHA_BASE = '16b71cce7fa968271116eb1426addf722740fe5b0d15b8bf42a1512275fc25ea'
SEED = 15991117
N_BARAJAS = 1000
SIGNOS = {'7~': 'Z', '4~': 'Q', 'p~': 'p'}
SALTAR = {'/', '·', '|'}


def normaliza(t):
    t = unicodedata.normalize('NFD', t.lower().replace('ç', 'z'))
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'[^a-z]', '', t)


def lee_base():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE, 'la tabla base no es la versión fijada'
    k = {}
    for r in csv.DictReader(BASE.open(encoding='utf8'), delimiter='\t'):
        k.setdefault(r['code'], normaliza(r['value']))
    return k


def lee_nuevos():
    k = {}
    for f in (R / 'transcripcion/clave_v1.tsv').read_text(encoding='utf8').splitlines():
        if not f or f.startswith('#') or f.startswith('codigo\t'):
            continue
        c = f.split('\t')
        if '_' in c[0]:          # sin decidir: no entra en la prueba
            continue
        k[c[0]] = normaliza(c[1])
    return k


def grupos(nombre):
    gs = []
    for f in (R / 'transcripcion' / nombre).read_text(encoding='utf8').splitlines():
        if not f.strip() or f.startswith('#'):
            continue
        gs += [g for g in f.split()[1:] if g not in SALTAR]
    return gs


def valor(g, clave):
    if '?' in g:
        return None
    g = SIGNOS.get(g, g)
    g = g.replace('_', '').replace('~', '')
    g = SIGNOS.get(g, g)
    if g.endswith('.') and not g.endswith(':'):
        n = g[:-1]
        return clave.get(n + ':') or clave.get(n)
    return clave.get(g)


def descifra(gs, clave):
    sal = []
    for g in gs:
        v = valor(g, clave)
        sal += list(v) if v else ['']
    return sal


def alinea(des, ref):
    n, m = len(des), len(ref)
    MAT, FAL, HUE = 2, -1, -1
    prev = [0] * (m + 1); back = []
    for i in range(1, n + 1):
        cur = [0] * (m + 1); b = [0] * (m + 1)
        for j in range(1, m + 1):
            d = prev[j - 1] + (MAT if des[i - 1] == ref[j - 1] else FAL)
            cur[j], b[j] = max((d, 0), (prev[j] + HUE, 1), (cur[j - 1] + HUE, 2))
        back.append(b); prev = cur
    j = max(range(m + 1), key=lambda k: prev[k]); i, ig = n, 0
    while i > 0 and j > 0:
        mv = back[i - 1][j]
        if mv == 0:
            ig += des[i - 1] == ref[j - 1]; i -= 1; j -= 1
        elif mv == 1:
            i -= 1
        else:
            j -= 1
    return ig


base = lee_base(); nuevos = lee_nuevos()
ampliada = dict(base); ampliada.update({k: v for k, v in nuevos.items() if k not in base})
gs = grupos('cifra_59_v1.txt')
ref_txt = ' '.join(f.split(None, 1)[1] for f in (R / 'transcripcion/descifrado_60_v1.txt').read_text(encoding='utf8').splitlines()
                   if f.strip() and not f.startswith('#'))
ref = normaliza(re.sub(r'\[[^\]]*\]', '', ref_txt))
lin = ['Prueba de la tabla cerrada en la parte apartada: cifra del n.º 59 frente al descifrado del n.º 60', '',
       f'Grupos copiados: {len(gs)}; con «?»: {sum(1 for g in gs if "?" in g)}. Letras del descifrado: {len(ref)}.', '',
       '| Tabla | Grupos con valor | Letras que salen | Letras iguales | Proporción | Barajada: mediana | Barajada: máximo | Barajas ≥ real |',
       '|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|']
for nombre, clave in (('(a) Cp.39 de Cyphersolver', base), ('(b) (a) + códigos nuevos de 55/56', ampliada)):
    des = descifra(gs, clave); letras = sum(1 for c in des if c); ig = alinea(des, ref)
    con = sum(1 for g in gs if valor(g, clave))
    rng = random.Random(SEED); bar = []
    for _ in range(N_BARAJAS):
        b = gs[:]; rng.shuffle(b); bar.append(alinea(descifra(b, clave), ref))
    bar.sort()
    lin.append(f'| {nombre} | {con} | {letras} | {ig} | {ig/letras:.1%} | {bar[len(bar)//2]} | {bar[-1]} | {sum(1 for x in bar if x >= ig)} de {N_BARAJAS} |')
lin += ['', 'Criterio escrito antes: refutada si coinciden menos de la mitad de las letras que salen, o si alguna baraja llega a lo de la copia real.',
        '', 'Grupos sin valor con la tabla (b): ' + ' '.join(g for g in gs if not valor(g, ampliada))]
out = '\n'.join(lin) + '\n'
(R / 'resultados/prueba_apartada_v1.txt').write_text(out, encoding='utf8')
print(out)
