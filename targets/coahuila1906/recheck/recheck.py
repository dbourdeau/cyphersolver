"""coahuila1906: apply RULE.md (27 Dec 2026) to the 82 coded words. Run from the repository root:
    python3 -I -B targets/coahuila1906/recheck/recheck.py targets/coahuila1906 lang/lexicons
Word table: telegram | status in reading.md | word | pieces. A piece is a two-digit group, 'le (clear as sent), +la (supplied from
the translator's English or by the reader), !x (coded value contradicts), - (no group of its own)."""
import gzip, json, random, re, string, sys, collections

T, LEX = sys.argv[1], sys.argv[2]
WORDS = """
T35 P Bentley 88 80 18 99 'le 11
T35 P y -
T35 U a86 33 86
T35 P todos 19 70 10 30 +s
T35 S un 82 18
T35 S indio 83 98 10 83 30
T35 S firmarle 38 83 35 84 33 35 'le
T35 P documento 10 30 34 82 44 +en 19 70
T35 P comisionado 34 30 84 83 +si 30 18 33 90 70
T35 S americano 33 84 80 35 43 34 33 18 70
T35 P Bentley 88 80 18 19 'le 11
T35 S a 33
T35 P Roman +r 30 84 73 98
T35 P Galan 72 +al 33 18
T35 P y 11
T35 P campamento 34 33 84 89 73 84 +en 19 30
T35 S indio 83 98 10 83 30
T35 S si 85 83
T35 S americanos 33 84 80 35 83 34 33 18 30 45
T35 S indios 83 98 90 43 30 85
T36 S obre 70 48 35 40
T36 S con 34 30 98
T36 S toda 99 70 90 73
T36 S prudencia 49 75 42 90 40 98 74 43 33
T36 S evitar 40 76 43 99 73 75
T36 S e 40
T36 S imparcialidad 83 44 89 73 35 74 43 73 79 83 90 73 10
T36 S recomendaciones 75 40 74 30 84 40 98 10 73 34 43 70 98 40 85
T36 S comisionados 74 30 44 43 85 43 70 98 73 90 30 45
T36 S gobierno 72 30 48 43 40 75 98 30
T36 S americano 73 44 40 75 43 34 73 18 70
T53 S asunto 73 45 42 98 99 70
T53 P Bentley 48 40 98 99 'le 91
T53 P Bentley 48 40 98 +t 'le 91
T53 P quienes 93 42 43 +e 98 40 45
T53 P maniobraron +maniobra 75 70 98
T53 S como 74 70 44 30
T53 S ud 42 90
T53 S sabe 45 73 48 40
T82 S grupo 32 35 42 49 30
T67 P ladrones +la 10 35 30 18 +es
T67 P conocidos +conocido 85
T67 S robo 35 30 88 70
T67 P mulas 44 42 +la 85
T67 P ladrones +la 10 35 70 18 +es
T67 P principales +principal 80 85
T67 U 28 28
T67 P ocultan +ocult 33 18
T67 P mulada 84 82 +la 10 33
T67 S vega 36 40 32 33
T67 P ladrones 39 73 10 35 70 18 +es
T67 P ahi 33 81 83
T67 S uno 82 18 30
T67 P los +l 30 85
T67 P ladrones +la 10 75 30 18 +es
T67 P hasta 15 73 85 99 33
T67 S el 80 39
T67 S rio 35 43 30
T67 P haya 15 33 11 73
T67 P batirlos 88 33 99 43 35 +los
T67 P sienten +siente 18
T99 P your 11 30 42 35
T99 S council 34 30 42 98 34 43 39
T99 R advice 73 90 36 43 !39 !e
T99 P needed 98 'ee 10 40 10
T99 S before 48 40 38 30 35 40
T99 P proceeding 'pro 34 'ee 10 43 98 32
T99 P farther 'far 19 15 40 35
T99 P you 11 30 42
T99 S come 34 30 44 40
T104 S creo 34 35 40 30
T104 S abusan 73 48 42 45 73 98
T104 S tanto 19 73 98 19 30
T104 S unos 42 98 30 45
T104 S otros 30 19 35 30 45
T104 S exigente 40 17 43 32 40 98 19 40
T104 S insolente 43 98 45 30 39 40 98 19 40
T104 S producir 49 35 30 10 42 34 43 35
T104 S dificultad 10 43 38 43 34 42 39 19 13 10
T124 R quien 93 42 43 !44 98
T124 R lo 39 !39
T124 S pide 49 43 10 40
"""
ALPHA = string.ascii_lowercase + 'ñ'
K1 = {10:'d',13:'a',17:'x',18:'n',19:'t',30:'o',32:'g',33:'a',34:'c',35:'r',38:'f',39:'l',40:'e',42:'u',43:'i',44:'m',45:'s',48:'b',49:'p',
      70:'o',72:'g',73:'a',74:'c',75:'r',76:'v',79:'l',83:'i',84:'m',85:'s',89:'p',90:'d',98:'n',99:'t'}
P = {1:9,9:1,3:7,7:3,4:8,8:4}
KEY = dict(K1)
for n, l in K1.items():
    KEY.setdefault(P[n//10]*10 + n % 10, l)
LATE = (11, 15, 81, 91, 93)
for g in LATE: KEY.pop(g, None)          # 93 pairs with 13 (a) but reads q: treated as late, like the others

flat = str.maketrans('áéíóúü', 'aeiouu')
def lexicon(name, single):
    d = json.load(gzip.open(f'{LEX}/{name}.json.gz'))
    return {w.translate(flat) for w, c in d.items() if (len(w) >= 2 and c >= 3) or w in single}
es, en = lexicon('es', 'ayoe') | {'bentley'}, lexicon('en', 'ai') | {'bentley'}

W = []
for line in WORDS.strip().splitlines():
    t, st, w, *pc = line.split()
    W.append(dict(t=t, st=st, w=w.lower(), pc=pc, lex=en if t == 'T99' else es,
                  groups=[int(p) for p in pc if p.isdigit()], defect=any(p[0] in '+!-' for p in pc)))
assert len(W) == 82 and collections.Counter(x['st'] for x in W) == {'S':43,'P':34,'R':3,'U':2}

# group totals against transcription.txt. Not in the table: the doubled or erased 70 of 'documento', the contradicted 39 of advice,
# 44 of quien and 39 of lo; T67's 'grupo' is taken from T82 (25 is a copy slip for 35).
text = {}
for line in open(f'{T}/transcription.txt', encoding='utf-8'):
    if line.startswith('#'): continue
    if re.match(r'T\d', line): cur = line.split()[0]; continue
    text[cur] = [int(x) for x in re.findall(r'\b\d\d\b', re.sub(r'<[^>]*>', ' ', line))]
for t in text:
    used = [g for x in W if x['t'] == t for g in x['groups']]
    print(f'{t:5} groups in transcription {len(text[t]):3}  in word table {len(used):3}')

def fits(x, unknown, c):
    """does the word stand in the lexicon with letter c for the unknown group? other late groups are wildcards"""
    s = ''
    for p in x['pc']:
        if p[0] == "'": s += p[1:]
        elif int(p) == unknown: s += c
        elif int(p) in KEY: s += KEY[int(p)]
        else: s += '.'
    return s in x['lex'] if '.' not in s else any(re.fullmatch(s, w) for w in x['lex'])

def loo(g, judged, pool):
    others = [x for x in pool if x is not judged and x['w'] != judged['w'] and g in x['groups'] and not x['defect']]
    if len({x['w'] for x in others}) < 2 or all(x['t'] == judged['t'] for x in others): return None, others
    return [c for c in ALPHA if all(fits(x, g, c) for x in others)], others

print('\nC1: leave-one-out on the K1 groups, sure words only')
sure = [x for x in W if x['st'] == 'S']
right = wrong = several = few = 0
for x in sure:
    for g in sorted(set(x['groups'])):
        r, o = loo(g, x, sure)
        if r is None: few += 1
        elif len(r) != 1: several += 1
        elif r[0] == KEY[g]: right += 1
        else: wrong += 1; print('  WRONG', g, r, x['w'], [y['w'] for y in o])
print(f'  single and right {right}, single and WRONG {wrong}, several letters {several}, too few words {few}')

print('\nR2: late values, each word judged without itself')
clean = [x for x in W if x['st'] in 'SP' and not x['defect'] and len(x['pc']) > 1]
rng = random.Random(2712)
BY = {id(l): collections.defaultdict(list) for l in (es, en)}
for l in (es, en):
    for q in sorted(l): BY[id(l)][len(q)].append(q)
verdict = {}
for x in W:
    for g in sorted(set(x['groups']) & set(LATE)):
        if x['st'] != 'P': continue
        r, o = loo(g, x, clean)
        chance = None
        if r and len(r) == 1:
            hit = 0
            for _ in range(10000):
                ok = None
                for y in o:
                    n = len(y['w']); i = 0
                    for p in y['pc']:
                        if p == str(g): break
                        i += len(p) - 1 if p[0] == "'" else 1
                    v = rng.choice(BY[id(y['lex'])][n])
                    s = {c for c in ALPHA if v[:i] + c + v[i+1:] in y['lex']}
                    ok = s if ok is None else ok & s
                hit += len(ok) == 1
            chance = hit / 10000
        good = bool(r) and len(r) == 1 and wrong == 0 and chance <= 0.05
        verdict[id(x), g] = good, (r[0] if good else None)
        print(f"  {x['t']:4} {x['w']:9} group {g}: other words {sorted({y['w'] + '/' + y['t'] for y in o})} -> "
              f"{'too few' if r is None else r}  chance {chance}  {'FIXED' if good else 'not fixed'}")

print('\nVerdict by word')
tot = collections.Counter(); per = collections.defaultdict(collections.Counter)
state = {}
for i, x in enumerate(W):
    why = ''
    if x['st'] in 'RU': why = 'restored or unresolved: stays a hole'
    elif not x['groups']: why = 'R4: no group of its own'
    elif x['defect']: why = 'R3: supplied ' + ' '.join(p for p in x['pc'] if p[0] in '+!')
    else:
        s = ''
        for p in x['pc']:
            if p[0] == "'": s += p[1:]; continue
            g = int(p)
            if g in KEY: s += KEY[g]
            else:
                ok, c = verdict[id(x), g]
                if not ok: why = f'R2: value of {g} not fixed by other words'; break
                s += c
        if not why and s != x['w']: why = f'decodes {s}'
    state[i] = why
for i, x in enumerate(W):                    # R5
    if not state[i] and len(x['w']) == 1:
        # neighbour in the same coded run: 'y' (T35, 11) ends the run 33 18 11 after Galan; 'a' (T35, 33) opens the run of Roman;
        # 'e' (T36, 40) opens the run of 'imparcialidad'
        nb = [i - 1] if x['w'] == 'y' else [i + 1]
        if any(state[j] for j in nb): state[i] = f"R5: one letter, neighbour {W[nb[0]]['w']} is a hole"
for i, x in enumerate(W):
    new = 'sure' if not state[i] else 'hole'
    per[x['t'].replace('T82', 'T67')][new] += 1; tot[new] += 1
    if (x['st'] == 'S') != (new == 'sure') or x['st'] == 'P':
        print(f"  {x['t']:4} {x['w']:12} was {x['st']} now {new:5} {state[i]}")
print('\nCount:', {k: dict(v) for k, v in per.items()}, '\nsure', tot['sure'], 'of', len(W), f"= {tot['sure']/len(W):.3f}")
