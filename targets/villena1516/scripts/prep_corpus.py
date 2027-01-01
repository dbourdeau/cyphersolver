"""prep_corpus.py : cleans the texts of get_corpus.py, drops the prose of the modern editors, and brings all spellings of one word to one key.

out: CORPUS_DIR/clean/<text>.txt   one piece of about 60 words per line      CORPUS_DIR/surface.json   key -> commonest spelling (for printing)"""
import sys, os, re, json, tempfile, zipfile, unicodedata, collections, math, concurrent.futures as cf, time
CORPUS = os.environ.get('CORPUS_DIR') or os.path.join(tempfile.gettempdir(), 'villena1516_corpus')
RAW = os.path.join(CORPUS, 'raw'); OUT = os.path.join(CORPUS, 'clean')
CORE = ['correspondenciad00gm', 'cartasdelcardena00jime', 'cartasdelossecre00jime', 'documentosescogi00alba', 'memoriasparalah00villgoog',
        'memorialhistri35realuoft', 'memorialhistri36realuoft', 'memorialhistri37realuoft', 'memorialhistri38realuoft', 'memorialhistri39realuoft']
NEAR = ['gri_cartasyrelac00cort', '25-bernaldez', 'crnicasdelgran00rodruoft']
IMPACT = {'BVC': ['90', '184', '56', '103', '1011', '164', '7556', '6837', '5414', '5412'], 'GT': ['Teresa', 'Guzman']}

def deacc(w):
    w = w.replace('ç', 'z').replace('ñ', 'n').replace('ſ', 's').replace('ﬁ', 'fi').replace('ﬂ', 'fl')
    w = unicodedata.normalize('NFKD', w)
    return ''.join(c for c in w if not unicodedata.combining(c))

FIX = {'e': 'y', 'i': 'y', 'et': 'y', 'hi': 'y', 'u': 'o', 'v': 'o', 'q': 'que', 'qe': 'que', 'aora': 'agora', 'ahora': 'agora',
       'ansi': 'asi', 'ansy': 'asi', 'asy': 'asi', 'assi': 'asi', 'mesmo': 'mismo', 'mesma': 'misma', 'mesmos': 'mismos', 'mesmas': 'mismas',
       'muncho': 'mucho', 'muncha': 'mucha', 'munchos': 'muchos', 'munchas': 'muchas', 'nro': 'nuestro', 'nra': 'nuestra', 'nros': 'nuestros',
       'nras': 'nuestras', 'vro': 'vuestro', 'vra': 'vuestra', 'vros': 'vuestros', 'vras': 'vuestras', 'ntro': 'nuestro', 'ntra': 'nuestra',
       'dho': 'dicho', 'dha': 'dicha', 'dhos': 'dichos', 'dhas': 'dichas', 'mrd': 'merced', 'mrdes': 'mercedes', 'porq': 'porque', 'aunq': 'aunque',
       'sr': 'senor', 'sra': 'senora', 'srs': 'senores', 'grand': 'gran', 'segund': 'segun', 'ningund': 'ningun', 'algund': 'algun',
       'plazer': 'placer', 'so': 'so', 'sy': 'si', 'my': 'mi', 'ny': 'ni', 'muy': 'muy', 'mui': 'muy', 'yo': 'yo', 'io': 'yo', 'non': 'no',
       'nin': 'ni', 'priesa': 'prisa', 'agosto': 'agosto', 'della': 'de|ella', 'dello': 'de|ello', 'dellos': 'de|ellos', 'dellas': 'de|ellas',
       'desto': 'de|esto', 'desta': 'de|esta', 'deste': 'de|este', 'destos': 'de|estos', 'destas': 'de|estas', 'desa': 'de|esa', 'deso': 'de|eso',
       'dese': 'de|ese', 'dell': 'del', 'dél': 'de|el', 'ques': 'que|es', 'quel': 'que|el', 'quella': 'que|ella', 'questa': 'que|esta',
       'questo': 'que|esto', 'queste': 'que|este', 'quen': 'que|en', 'quellos': 'que|ellos', 'quello': 'que|ello', 'daquel': 'de|aquel',
       'daquella': 'de|aquella', 'daqui': 'de|aqui', 'dalli': 'de|alli', 'dotro': 'de|otro', 'dotra': 'de|otra', 'antel': 'ante|el',
       'sobrello': 'sobre|ello', 'sobresto': 'sobre|esto', 'entrellos': 'entre|ellos', 'enel': 'en|el', 'enla': 'en|la', 'dela': 'de|la', 'delo': 'de|lo',
       'delos': 'de|los', 'delas': 'de|las', 'ala': 'a|la', 'alo': 'a|lo', 'alos': 'a|los', 'alas': 'a|las', 'enlo': 'en|lo', 'losque': 'los|que', 'loque': 'lo|que',
       'nose': 'no|se', 'sino': 'sino', 'conel': 'con|el', 'conla': 'con|la', 'amy': 'a|mi', 'asu': 'a|su', 'desu': 'de|su', 'ensu': 'en|su'}

def key(w):
    """Orthographic skeleton: spellings of one word fall together."""
    w = w.lower()
    if w in FIX: return FIX[w]
    w = deacc(w)
    if w in FIX: return FIX[w]
    if w in ('a', 'o', 'y', 'ha', 'he', 'ay', 'hay', 'han', 'has', 'an', 'as', 'no', 'vs', 'ya'): return {'hay': 'ay'}.get(w, w)
    w = w.replace('ph', 'f').replace('th', 't')
    w = re.sub(r'^f(?=a[zcsbl]|ech|iz|ij|all|ermo|abl|ast|ier|ambr|ilo|olg|erid|ues|oras|ondo|urt|uy|uir|uio)', 'h', w)
    w = re.sub(r'(?<!c)h', '', w)
    w = re.sub(r'qu(?=[ao])', 'cu', w)
    w = re.sub(r'x(?=[^aeiou])', 's', w)
    w = re.sub(r'g(?=[ei])', 'j', w).replace('x', 'j').replace('y', 'i').replace('j', 'i')
    w = re.sub(r'c(?=[ei])', 'z', w).replace('sz', 'z')
    w = w.replace('b', 'u').replace('v', 'u')
    w = w.replace('ll', 'L'); w = re.sub(r'(.)\1+', r'\1', w).replace('L', 'll')
    w = re.sub(r'm(?=[pu])', 'n', w) if re.search(r'm[pu]', w) and not re.search(r'mu', w) else w.replace('mp', 'np')
    w = w.replace('nct', 'nt').replace('ct', 't').replace('pt', 't').replace('gn', 'n')
    return w

# honorifics written as abbreviations or in full -> one token (kept split as well, see build_lm)
HON = [(r'\bv(?:uestra|ra|tra|\.)?\s*\.?\s*(?:muy\s+)?(?:illustre\s+|yllustre\s+|ilustre\s+)?(?:s\s*\.|s\.?\s*[ªa]\b|sen?\s*\.?\s*[ªa]\b|señor[ií]a|sennor[ií]a|senoria|señorja)', ' VSENORIA '),
       (r'\bv(?:uestra|ra|tra|\.)?\s*\.?\s*(?:al\s*\.|a\s*\.|alteza|alt\s*\.)', ' VALTEZA '),
       (r'\bv(?:uestra|ra|tra|\.)?\s*\.?\s*(?:s\s*\.?\s*c\s*\.?\s*c\s*\.?\s*)?(?:mag\w*\s*\.?\s*[td]?|m\s*\.?\s*[td]\b|m[ae][gj]estad)', ' VMAGESTAD '),
       (r'\bv(?:uestra|ra|tra|\.)?\s*\.?\s*(?:m\s*\.|mrd|m\s*\.?d\b|merced|merzed)', ' VMERCED '),
       (r'\bs(?:u|\.)\s*(?:al\s*\.|a\s*\.|alteza|alt\s*\.)', ' SALTEZA '), (r'\bsus\s+(?:altezas|al\s*\.)', ' SALTEZAS '),
       (r'\bs(?:u|\.)\s*(?:mag\w*\s*\.?\s*[td]?|m\s*\.?\s*[td]\b|m\s*\.|m[ae][gj]estad)', ' SMAGESTAD '),
       (r'\bs(?:u|\.)\s*(?:s\s*\.|señor[ií]a|sennor[ií]a)', ' SSENORIA ')]
HON = [(re.compile(a, re.I), b) for a, b in HON]
WORD = re.compile(r'[A-ZÁÉÍÓÚÑÇ]{4,}|[^\W\d_]+|\d+', re.U)

def body(name):
    if name.startswith('IMP:'):
        _, z, n = name.split(':')
        t = zipfile.ZipFile(os.path.join(CORPUS, 'impact', f'spanish-impact-{z}-txt.zip')).read(f'spanish/impact/{z}/txt/{n}.txt').decode('utf-8', 'ignore')
        t = '\n'.join(l for l in t.splitlines() if not l.startswith('#'))
    else:
        t = open(os.path.join(RAW, name + '.txt'), encoding='utf-8', errors='ignore').read()
    t = re.sub(r'(\w)[-‐¬]\s*\n\s*(\w)', r'\1\2', t)          # words broken at the line end
    return t

def chunks(t, n=60):
    toks = re.findall(r'\S+', t); return [' '.join(toks[i:i + n]) for i in range(0, len(toks), n)]

def raww(c): return re.findall(r'[^\W\d_]+', c.lower())

def train_filter():
    per = collections.Counter(); mod = collections.Counter()
    for f in ('correspondenciad00gm', 'cartasdelossecre00jime'):
        per.update(raww(body(f)[150000:]))
    for f in ('memorialhistri41realuoft', 'memorialhistrico3234real'):
        mod.update(raww(body(f)))
    vp, vm = sum(per.values()), sum(mod.values()); d = {}
    for w in set(per) | set(mod):
        if per[w] + mod[w] >= 8: d[w] = max(-3, min(3, math.log((per[w] + .5) / vp) - math.log((mod[w] + .5) / vm)))
    return d

def convert(c, sf):
    for r, b in HON: c = r.sub(b, c)
    out = []; prev_end = True
    for m in re.finditer(r'[^\W\d_]+|\d+|[.;:?!]', c, re.U):
        w = m.group(0)
        if w in '.;:?!': prev_end = True; continue
        if w.isdigit(): out.append('<num>'); prev_end = False; continue
        if w in ('VSENORIA', 'VALTEZA', 'VMAGESTAD', 'VMERCED', 'SALTEZA', 'SALTEZAS', 'SMAGESTAD', 'SSENORIA'): out.append('@' + w); prev_end = False; continue
        if len(w) == 1 and w.lower() not in 'aeoyéáóuiq': continue
        cap = w[0].isupper() and not prev_end
        k = key(w)
        for part in k.split('|'):
            if part: out.append(('^' if cap else '') + part)
        if '|' not in k: sf[k][w.lower()] += 1
        prev_end = False
    return out

def work(a):
    name, filt = a
    t = body(name); cs = chunks(t); sf = collections.defaultdict(collections.Counter); out = []; kept = 0
    for c in cs:
        if filt is not None:
            ws = raww(c)
            if len(ws) < 25: continue
            if sum(filt.get(w, 0) for w in ws) / len(ws) < 0.10: continue
        o = convert(c, sf)
        if len(o) > 15: out.append(' '.join(o)); kept += 1
    fn = os.path.join(OUT, name.replace(':', '_')[:50] + '.txt')
    open(fn, 'w', encoding='utf-8').write('\n'.join(out))
    return name, len(cs), kept, sum(len(x.split()) for x in out), {k: v.most_common(1)[0] for k, v in sf.items()}

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); os.makedirs(OUT, exist_ok=True); t0 = time.time()
    filt = train_filter(); print('filter words', len(filt), round(time.time() - t0, 1), 's')
    jobs = [(n, filt) for n in CORE] + [(n, None) for n in NEAR] + [(f'IMP:{z}:{n}', None) for z, v in IMPACT.items() for n in v]
    surf = {}
    with cf.ProcessPoolExecutor(6) as ex:
        for name, nc, k, nw, sf in ex.map(work, jobs):
            print(f'{name:32s} chunks {nc:6d} kept {k:6d} words {nw}')
            for a, (w, n) in sf.items():
                if a not in surf or surf[a][1] < n: surf[a] = (w, n)
    json.dump({k: v[0] for k, v in surf.items()}, open(os.path.join(CORPUS, 'surface.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(round(time.time() - t0, 1), 's')
