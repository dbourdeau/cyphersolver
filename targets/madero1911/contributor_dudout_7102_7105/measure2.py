"""maderistas-1911 — measure2 (PREREG + AVENANT-1 : tableaux digraphiques, suites).
python3 measure.py select  <lexique es.json.gz> <cle_dir> <transcription>...   -> SELECTION table (stdout)
python3 measure.py measure <lexique es.json.gz> <cle_dir> SELECTION.tsv <transcription>...
Clé = TSV 'chiffre<TAB>clair' (signes multi-lettres permis côté chiffre, ex. ch, ll ; décodage glouton du plus long).
Nom de candidate = <fichier>:fwd (chiffre->clair) ou <fichier>:rev (clair->chiffre inversé).
"""
import sys, os, re, gzip, json, random, unicodedata

NOMS = ('madero gustavo francisco vazquez gomez gonzalez garza federico adolfo hernandez braulio orozco pascual villa '
        'navarro juarez ciudad chihuahua ojinaga presidio marfa paso antonio sonora coahuila douglas agua prieta '
        'washington mexico taft diaz porfirio limantour reyes bernardo blanco luque olivas elias pineda sanchez '
        'villarreal maytorena bonilla huerta barra esquivel braniff cabrera urueta zubaran olliphant mccarty '
        'carranza venustiano casas grandes bauche guerrero escudero alanis').split()
SHORT = {'a', 'y', 'o', 'e'}


def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z')


def load_lex(p):
    d = json.load(gzip.open(p, 'rt', encoding='utf-8'))
    if isinstance(d, dict) and 'words' in d and isinstance(d['words'], (dict, list)):
        d = d['words']
    lex = set()
    for w, c in (d.items() if isinstance(d, dict) else ((x, 2) for x in d)):
        try:
            ok = int(c) >= 2
        except Exception:
            ok = True
        w = norm(w)
        if ok and len(w) >= 2:
            lex.add(w)
    return lex | SHORT | set(NOMS)


def load_trans(paths):
    docs = []
    for p in paths:
        for line in open(p, encoding='utf-8'):
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            cote, txt = line.split('\t', 1)
            txt = re.sub(r'\[[^\]]*\]', ' | ', txt)
            words, run = [], 0
            for w in txt.split():
                if w == '|':
                    run += 1
                elif re.fullmatch(r'[A-Z]+', w):
                    words.append((w.lower(), run))
            docs.append((cote, words))
    return docs


def split(words):
    tot = sum(len(w) for w, r in words)
    acc, T = 0, []
    for i, w in enumerate(words):
        if acc * 2 >= tot:
            return T, words[i:]
        T.append(w)
        acc += len(w[0])
    return T, []


def load_keys(d):
    keys = {}
    for f in sorted(os.listdir(d)):
        if f.endswith('.tab.json'):
            t = json.load(open(os.path.join(d, f), encoding='utf-8'))
            for order in ('RC', 'CR'):
                m = {}
                for ri, grp in enumerate(t['rows']):
                    for rl in grp:
                        for ci, cl in enumerate(t['cols']):
                            v = t['body'][ri][ci]
                            if v:
                                m[(rl + cl) if order == 'RC' else (cl + rl)] = v.lower()
                keys[f + ':' + order] = ('tab', m)
            continue
        if not f.endswith('.tsv'):
            continue
        m = {}
        for line in open(os.path.join(d, f), encoding='utf-8'):
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            c, p = line.split('\t')[:2]
            m[c.strip().lower()] = p.strip().lower()
        keys[f + ':fwd'] = ('sub', m)
        inv = {}
        for c, p in m.items():
            inv.setdefault(p, c)
        keys[f + ':rev'] = ('sub', inv)
    return keys


def dec_word(w, m):
    ks = sorted(m, key=len, reverse=True)
    out, i = '', 0
    while i < len(w):
        for k in ks:
            if k and w.startswith(k, i):
                out += m[k]
                i += len(k)
                break
        else:
            out += '?'
            i += 1
    return out


def coverage(s, lex, maxw=20):
    n = len(s)
    best = [0] * (n + 1)
    for i in range(1, n + 1):
        best[i] = best[i - 1]
        for L in range(1, min(maxw, i) + 1):
            w = s[i - L:i]
            if '?' not in w and w in lex:
                best[i] = max(best[i], best[i - L] + L)
    return best[n]


def dec_tab(s, m):
    out, i = '', 0
    while i < len(s):
        if s[i:i + 2] in m:
            out += m[s[i:i + 2]]
            i += 2
        else:
            out += '?'
            i += 1
    return out


def runs_of(words):
    rs = []
    for w, r in words:
        if rs and rs[-1][0] == r:
            rs[-1][1].append(w)
        else:
            rs.append((r, [w]))
    return [''.join(ws) for r, ws in rs]


def decode(words, key):
    kind, m = key
    if kind == 'tab':
        return ' '.join(dec_tab(s, m) for s in runs_of(words))
    return ' '.join(dec_word(w, m) for w, r in words)


def car(words, key, lex):
    s = decode(words, key).replace(' ', '')
    s = ''.join(c if c == '?' else norm(c) or '?' for c in s)
    return (coverage(s, lex) / len(s)) if s else 0.0, len(s)


def shuffled(key, rng):
    kind, m = key
    ks = list(m)
    vs = [m[k] for k in ks]
    rng.shuffle(vs)
    return (kind, dict(zip(ks, vs)))


def main(a):
    mode, lex, keys = a[0], load_lex(a[1]), load_keys(a[2])
    if mode == 'select':
        docs = load_trans(a[3:])
        for cote, words in docs:
            T, H = split(words)
            best = max(((car(T, m, lex)[0], k) for k, m in keys.items()), default=(0, '-'))
            sel = best[1] if best[0] >= 0.70 else '-'
            print(f'{cote}\t{sel}\t{best[0]:.3f}\t{best[1]}\tT={sum(len(w) for w, r in T)}\tH={sum(len(w) for w, r in H)}')
        return
    sel = {}
    for line in open(a[3], encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            p = line.rstrip('\n').split('\t')
            if p[1] != '-':
                sel[p[0]] = p[1]
    docs = [(c, w) for c, w in load_trans(a[4:]) if c in sel]
    Hs = [(c, split(w)[1], keys[sel[c]]) for c, w in docs]
    tot = cov = 0
    for c, H, m in Hs:
        v, n = car(H, m, lex)
        print(f'H {c}\t{sel[c]}\tn={n}\tcar={v:.3f}\t' + decode(H, m))
        tot += n
        cov += v * n
    real = cov / tot if tot else 0.0
    rng = random.Random(1462)
    ctrl = []
    for k in range(200):
        t2 = c2 = 0
        for c, H, m in Hs:
            v, n = car(H, shuffled(m, rng), lex)
            t2 += n
            c2 += v * n
        ctrl.append(c2 / t2 if t2 else 0.0)
    mx, mean = max(ctrl), sum(ctrl) / len(ctrl)
    ok = real >= 0.85 and real >= mx + 0.30
    print(f'RESULT letters_H={tot} car={real:.4f} ctrl_max={mx:.4f} ctrl_mean={mean:.4f} margin={real - mx:.4f} '
          f'{"VALIDEE" if ok and tot >= 300 else ("VALIDEE_H_COURTE" if ok else "NON_VALIDEE")}')


if __name__ == '__main__':
    main(sys.argv[1:])
