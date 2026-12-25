#!/usr/bin/env python3
# FAS 3 — fullständiga Vlnas-nyckeln (key_frozen.tsv, sha256 25978815…) på de FRYSTA
# klasstranskriptionerna (transcription_*_CLASS_FROZEN.txt). Nyckeln oförändrad:
#   1=a 3=e 5=i 7=o 9=u ; 0,2,4,6,8 = null ; vokalbokstäver a e i o u = null ; w x y = null
#   konsonanter passerar. Klasstecken löses genom fullständig uppräkning + belagdhet v2.1
#   (attestation_v21.py — ordagrannt extraherad ur analyze_pass2.py, oförändrad).
# Klasser (ur atlasen, atlas/INDEX.md):
#   S={s,i}  FS={f,s,i}  G={g,q,u,v}  Q4={q,''}  R2={r,z,''}  B6={b,''}  O0={''}  I1={a,'',l}
# Grader som i Pass 1/2: SÄKER / TROLIG / ÖPPEN. Kontroll: samma pipeline på slumpad
# teckenström (frö 2358, som Pass 1/2).
import re, json, random, itertools, hashlib, unicodedata, sys
from pathlib import Path
from difflib import SequenceMatcher

BASE = Path('/home/hatch/workspace/research_notes/piccolomini1646')
REPO = Path('/home/hatch/workspace/cyphersolver-4559/repo/targets/piccolomini1646')
sys.path.insert(0, str(BASE))
from attestation_v21 import attested   # belagdhet v2.1, oförändrad

KEYH = hashlib.sha256((REPO/'key_frozen.tsv').read_bytes()).hexdigest()
assert KEYH == '25978815d83559ad1992a255e82d18cde2bd5a1e6c9fa2eab195c00f0a49ec94', KEYH
print('key_frozen.tsv hash verifierad:', KEYH[:12])

# ---------- 1. parsa klasstranskriptionen till teckenenheter ----------
CLASSES = {  # klasstoken -> (klassnamn, [värden])
 'S':  ('S',  ['s','i']),
 'FS': ('FS', ['f','s','i']),
 'G':  ('G',  ['g','q','u','v']),
 'Q4': ('Q4', ['q','']),
 'R2': ('R2', ['r','z','']),
 'B6': ('B6', ['b','']),
 'O0': ('O0', ['']),
 'I1': ('I1', ['a','','l']),
}
PAIRS = ['FS','Q4','R2','B6','O0','I1']

def digit_val(ch):
    return {'1':'a','3':'e','5':'i','7':'o','9':'u'}.get(ch, '')

def char_vals(ch):
    """Värden för ett enskilt bedömt tecken under nyckeln."""
    if ch.isdigit(): return [digit_val(ch)]
    c = ch.lower()
    if c in 'aeiou' or c in 'wxy': return ['']
    if c.isalpha(): return [c]
    return ['']

def parse_units(tok):
    """Token -> lista av enheter. Enhet = ('class', namn, [värden]) |
    ('char', tecken, [värden]) | ('bracket', innehåll, [värden]) | ('illeg', innehåll, None) |
    ('edge', text, [värden]). Returnerar (enheter, oläslig)."""
    units, i, illeg = [], 0, False
    while i < len(tok):
        ch = tok[i]
        if ch == '[':
            j = tok.index(']', i)
            content = tok[i+1:j]
            if content.startswith('...') or '...' in content or content in ('blot', 'swash') or content == '?':
                units.append(('illeg', content, None)); illeg = True
            elif content.startswith('edge:'):
                txt = content[5:].strip()
                vals = set()
                for alt in [txt]:
                    vals.update(decode_str(alt))
                units.append(('edge', txt, sorted(vals)))
            elif '/' in content:
                vals = set()
                for alt in content.split('/'):
                    if alt in CLASSES:   # klassnamn i hakparentes, t.ex. [3/R2]
                        vals.update(CLASSES[alt][1])
                    else:
                        vals.update(decode_str(alt))
                units.append(('bracket', content, sorted(vals)))
            else:
                vals = set(decode_str(content)) | {''}
                units.append(('bracket', content, sorted(vals)))
            i = j + 1
            continue
        two = tok[i:i+2]
        if two in PAIRS:
            name, vals = CLASSES[two]
            units.append(('class', name, vals)); i += 2; continue
        if ch in ('S','G'):
            name, vals = CLASSES[ch]
            units.append(('class', name, vals)); i += 1; continue
        units.append(('char', ch, char_vals(ch))); i += 1
    return units, illeg

def decode_str(s):
    """Alla avkodningar av en ren teckensträng (för parentesalternativ)."""
    outs = {''}
    for ch in s:
        outs = {p + v for p in outs for v in char_vals(ch)}
    return outs

def tokenise(text):
    toks, cur, depth = [], '', 0
    for ch in text:
        if ch == '[': depth += 1
        if ch == ']': depth -= 1
        if ch == ' ' and depth == 0:
            if cur: toks.append(cur); cur = ''
        else: cur += ch
    if cur: toks.append(cur)
    return toks

def enumerate_token(tok):
    """Returnerar (avkodning -> klassval, oläslig, har_ambiguitet, antal_kombinationer).
    klassval = lista av (klassnamn, valt värde) i enhetsordning."""
    units, illeg = parse_units(tok)
    if illeg: return {}, True, True, 0
    val_lists = [u[2] for u in units]
    total = 1
    for v in val_lists: total *= len(v)
    if total > 4096: return {}, False, True, total
    out = {}
    for combo in itertools.product(*val_lists):
        dec = ''.join(combo)
        choices = tuple((units[k][1], combo[k]) for k in range(len(units))
                        if units[k][0] in ('class','bracket'))
        if dec not in out: out[dec] = choices
    amb = any(u[0] in ('class','bracket') for u in units)
    return out, False, amb, total

def clean(w):
    return w.strip('.,;:!?')

# ---------- 2. avkodning av ett brev (med majoritetsregel för klasserna) ----------
def decode_letter(tokens_by_line, cipher_pred):
    """tokens_by_line: [(radnr, radtyp, [tokens])]; cipher_pred(radnr, radtyp, tokenindex)->bool.
    Returnerar per-token-poster + klassupplösningslogg."""
    posts = []   # (radnr, tokenindex, token, är_chiffer, status, visning, vald, klassval)
    pending = [] # flertydiga som väntar på majoritetsregeln
    # första genomgången
    raw = []
    for ln, typ, toks in tokens_by_line:
        for ti, tok in enumerate(toks):
            if not any(c.isalnum() for c in tok if c not in '[]'):
                raw.append((ln, ti, tok, False, 'PUNKT', tok, None, ())); continue
            is_c = cipher_pred(ln, typ, ti)
            if not is_c:
                raw.append((ln, ti, tok, False, *clear_grade(tok))); continue
            decs, illeg, amb, ncombo = enumerate_token(tok)
            if illeg:
                raw.append((ln, ti, tok, True, 'ÖPPEN', '[...]', None, ())); continue
            if ncombo > 4096:
                raw.append((ln, ti, tok, True, 'ÖPPEN', f'[för många kombinationer: {ncombo}]', None, ())); continue
            att = {d: ch for d, ch in decs.items() if clean(d) and attested(clean(d))}
            att = {clean(d): ch for d, ch in att.items()}
            if not amb:
                d0 = clean(next(iter(decs))) if decs else ''
                if d0 and attested(d0):
                    raw.append((ln, ti, tok, True, 'SÄKER', d0, d0, ()))
                else:
                    raw.append((ln, ti, tok, True, 'ÖPPEN', d0, None, ()))
            elif len(att) == 1:
                d, ch = next(iter(att.items()))
                raw.append((ln, ti, tok, True, 'TROLIG', d, d, ch))
            elif len(att) > 1:
                pending.append((len(raw), att))
                raw.append((ln, ti, tok, True, 'ÖPPEN', clean(next(iter(decs))), None, ()))
            else:
                d0 = clean(next(iter(decs))) if decs else ''
                raw.append((ln, ti, tok, True, 'ÖPPEN', d0, None, ()))
    # majoritetsregel: klassernas huvudvärden ur de entydigt lösta tokenen
    from collections import Counter
    hist = {}
    for (ln, ti, tok, is_c, status, disp, chosen, choices) in raw:
        if is_c and status == 'TROLIG':
            for (cname, val) in choices:
                hist.setdefault(cname, Counter())[val] += 1
    majority = {c: cnt.most_common(1)[0][0] for c, cnt in hist.items() if cnt}
    for idx, att in pending:
        ln, ti, tok, is_c, status, disp, chosen, choices = raw[idx]
        cand = []
        for d, ch in att.items():
            chd = dict()
            for (cname, val) in ch: chd.setdefault(cname, set()).add(val)
            if all(len(v) == 1 and (c not in majority or next(iter(v)) == majority[c])
                   for c, v in chd.items()):
                cand.append((d, ch))
        if len(cand) == 1:
            d, ch = cand[0]
            raw[idx] = (ln, ti, tok, True, 'TROLIG', d, d, ch)
    return raw, hist, majority

def clear_grade(tok):
    """Klartextord: identitetsnyckel + belagdhet v2.1 (som Pass 2). Returnerar
    (status, visning, vald, klassval)."""
    units, illeg = parse_units(tok)
    if illeg: return ('ÖPPEN', tok, None, ())
    if not any(u[0] in ('class','bracket') for u in units):
        return ('SÄKER', tok, tok, ())
    # klartext: klasser löses mot klartextens bokstavsvärden (identitet) — approximeras
    # genom att pröva klassernas medlemstecken som bokstäver
    return ('ÖPPEN', tok, None, ())

# ---------- 3. körning ----------
def load_class_file(fname):
    lines = []
    for raw in open(BASE/fname, encoding='utf-8'):
        m = re.match(r'L(\d+):\s*(.*)', raw.rstrip('\n'))
        if m: lines.append((int(m.group(1)), m.group(2)))
    return lines

# Blandade rader: vilka tokenindex som är chiffer (verifierat mot de frysta klassfilerna
# vid adjudikeringen; samma konvention som Pass 1/2).
MIXED = {('24876', 18): {0,1,2}, ('24876', 22): {0,2,3,4,5},
         ('24876', 26): {0}, ('24874', 23): {0}}
CIPHER_LINES = {'24874': set(range(4,23)), '24876': {14,15,16,17,23,24,25}}

def run_letter(letter, fname):
    parsed = load_class_file(fname)
    tokens_by_line = []
    for ln, text in parsed:
        typ = 'C' if ln in CIPHER_LINES[letter] else 'M'
        tokens_by_line.append((ln, typ, tokenise(text)))
    def pred(ln, typ, ti):
        if typ == 'C': return True
        return (letter, ln) in MIXED and ti in MIXED[(letter, ln)]
    raw, hist, majority = decode_letter(tokens_by_line, pred)
    counts = {'totalt':0,'SÄKER':0,'TROLIG':0,'ÖPPEN':0,
              'chiffer_totalt':0,'chiffer_SÄKER':0,'chiffer_TROLIG':0,'chiffer_ÖPPEN':0}
    stream = []   # (enheter som strängar) för kontrollen — bara chiffertoken utan oläslighet
    accepted = []
    resolutions = []
    for (ln, ti, tok, is_c, status, disp, chosen, choices) in raw:
        if status == 'PUNKT': continue
        counts['totalt'] += 1; counts[status] += 1
        if is_c:
            counts['chiffer_totalt'] += 1; counts['chiffer_'+status] += 1
            units, illeg = parse_units(tok)
            if not illeg:
                # strömenheter: (värden, klassnamn|None) — kontrollen använder exakt dessa
                su = []
                for u in units:
                    if u[0] == 'class': su.append((tuple(u[2]), u[1]))
                    elif u[0] == 'char': su.append((tuple(u[2]), None))
                    elif u[0] in ('bracket','edge'): su.append((tuple(u[2]), 'bracket:'+u[1]))
                    else: su.append((tuple(u[2] or ('',)), None))
                stream.append(su)
            if status in ('SÄKER','TROLIG'):
                accepted.append((ln, tok, chosen))
            if choices:
                resolutions.append((ln, tok, status, chosen, choices))
    return {'lines': parsed, 'raw': raw, 'counts': counts, 'stream': stream,
            'accepted': accepted, 'resolutions': resolutions,
            'class_hist': {k: dict(v) for k, v in hist.items()}, 'majority': majority}

# ---------- 4. kontroll (identisk pipeline, slumpad enhetsström, frö 2358) ----------
def control(letter, stream):
    flat = [u for tok in stream for u in tok]
    random.seed(2358)
    shuffled = flat[:]; random.shuffle(shuffled)
    pos, pseudo = 0, []
    for tok in stream:
        pseudo.append(shuffled[pos:pos+len(tok)]); pos += len(tok)
    def decode_units_tokens(unit_tokens):
        # identiska regler som decode_letter, men på (värden, klassnamn)-enheter
        posts, pending = [], []
        for units in unit_tokens:
            val_lists = [list(vals) for (vals, _) in units]
            total = 1
            for v in val_lists: total *= len(v)
            if total > 4096:
                posts.append(('ÖPPEN', None, ())); continue
            decs = {}
            for combo in itertools.product(*val_lists):
                dec = ''.join(combo)
                choices = tuple((units[k][1], combo[k]) for k in range(len(units))
                                if units[k][1] and not units[k][1].startswith('bracket:'))
                if dec not in decs: decs[dec] = choices
            amb = any(len(set(vals)) > 1 for (vals, _) in units)
            att = {clean(d): ch for d, ch in decs.items() if clean(d) and attested(clean(d))}
            if not amb:
                d0 = clean(next(iter(decs))) if decs else ''
                posts.append(('SÄKER' if d0 and attested(d0) else 'ÖPPEN',
                              d0 if d0 and attested(d0) else None, ()))
            elif len(att) == 1:
                d, ch = next(iter(att.items())); posts.append(('TROLIG', d, ch))
            elif len(att) > 1:
                pending.append((len(posts), att)); posts.append(('ÖPPEN', None, ()))
            else:
                posts.append(('ÖPPEN', None, ()))
        from collections import Counter
        hist = {}
        for (status, chosen, choices) in posts:
            if status == 'TROLIG':
                for (cname, val) in choices: hist.setdefault(cname, Counter())[val] += 1
        majority = {c: cnt.most_common(1)[0][0] for c, cnt in hist.items() if cnt}
        n = 0
        for idx, att in pending:
            cand = []
            for d, ch in att.items():
                chd = {}
                for (cname, val) in ch: chd.setdefault(cname, set()).add(val)
                if all(len(v) == 1 and (c not in majority or next(iter(v)) == majority[c]) for c, v in chd.items()):
                    cand.append(d)
            if len(cand) == 1: n += 1
        base = sum(1 for (s, _, _) in posts if s in ('SÄKER','TROLIG'))
        return base + n, len(posts)
    acc, tot = decode_units_tokens(pseudo)
    return {'enheter': len(flat), 'tokens': tot, 'belagda_i_kontroll': acc}

# ---------- 5. jämförelse med målets läsningar (samma funktioner som Pass 2) ----------
def norm(w):
    w = w.lower()
    w = ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')
    w = re.sub(r'[^a-z]', '', w)
    return w.replace('j','i').replace('u','v')

def resolve_braces(tok):
    def rep(m):
        c = m.group(1)
        if c.startswith('-'): return ''
        if c.startswith('+'): return c[1:]
        if '/' in c: return c.split('/')[0]
        return c
    return re.sub(r'\{([^}]*)\}', rep, tok)

def their_marked_words(letter):
    txt = (REPO/f'reading_{letter}.md').read_text(encoding='utf-8')
    marked = txt.split('<!-- marked -->')[1].split('<!-- /marked -->')[0]
    words = []
    for line in marked.strip().splitlines():
        line = re.sub(r'^L\d+\s*', '', line.strip())
        for tok in line.split():
            if tok == '[...]' or tok.startswith('[?'): continue
            tok = resolve_braces(tok)
            for part in tok.split('_'):
                w = norm(part)
                if w: words.append(w)
    return words

def letture_words(letter):
    txt = (REPO/'second-reading'/f'lettura-{letter}.txt').read_text(encoding='utf-8')
    txt = re.sub(r'\[[^\]]*\]', ' ', txt)
    return [w for w in (norm(t) for t in txt.split()) if w]

def compare(letter, accepted):
    ours = [norm(ch) for (ln, tok, ch) in accepted]
    entry = {'våra_accepterade': ours}
    for name, theirs in [('markerad_läsning_nov', their_marked_words(letter)),
                         ('lettura_andra_läsningen', letture_words(letter))]:
        sm = SequenceMatcher(a=theirs, b=ours, autojunk=False)
        matched = sum(b.size for b in sm.get_matching_blocks())
        mt, mo = set(), set()
        for b in sm.get_matching_blocks():
            mt.update(range(b.a, b.a+b.size)); mo.update(range(b.b, b.b+b.size))
        entry[name] = {'deras_avkodade_ord': len(theirs), 'våra_accepterade_ord': len(ours),
                       'överensstämmande_i_sekvens': matched,
                       'deras_ej_matchade': [theirs[i] for i in range(len(theirs)) if i not in mt],
                       'våra_ej_matchade': [ours[i] for i in range(len(ours)) if i not in mo]}
    return entry

def main():
    out = {'counts': {}, 'control': {}, 'accepted': {}, 'resolutions': {},
           'class_hist': {}, 'majority': {}}
    compare_all = {}
    for letter, fname in [('24874','transcription_24874_CLASS_FROZEN.txt'),
                          ('24876','transcription_24876_CLASS_FROZEN.txt')]:
        h = hashlib.sha256((BASE/fname).read_bytes()).hexdigest()
        print(f'{fname} sha256 {h}')
        r = run_letter(letter, fname)
        out['counts'][letter] = r['counts']
        out['accepted'][letter] = r['accepted']
        out['resolutions'][letter] = r['resolutions']
        out['class_hist'][letter] = r['class_hist']
        out['majority'][letter] = r['majority']
        ctrl = control(letter, r['stream'])
        ctrl['verkliga_belagda'] = r['counts']['chiffer_SÄKER'] + r['counts']['chiffer_TROLIG']
        ctrl['verkliga_chifferord'] = r['counts']['chiffer_totalt']
        out['control'][letter] = ctrl
        compare_all[letter] = compare(letter, r['accepted'])
        print(letter, json.dumps(r['counts'], ensure_ascii=False))
        print('KONTROLL', letter, json.dumps(ctrl, ensure_ascii=False))
        print('MAJORITET', letter, json.dumps(r['majority'], ensure_ascii=False))
        with open(BASE/f'decryption_class_{letter}.md','w',encoding='utf-8') as f:
            f.write(f"# Fas 3 (klassavkodning) — inv. {letter}, fullständiga Vlnas-nyckeln på fryst klasstranskription\n")
            f.write("# klasstranskription | avkodning (⟨S⟩=SÄKER ⟨T⟩=TROLIG ⟨Ö⟩=ÖPPEN)\n\n")
            by_line = {}
            for (ln, ti, tok, is_c, status, disp, chosen, choices) in r['raw']:
                by_line.setdefault(ln, []).append((tok, status, disp))
            orig = dict(r['lines'])
            for ln in sorted(orig):
                words = []
                for (tok, status, disp) in by_line.get(ln, []):
                    words.append(disp if status == 'PUNKT' else f"{disp}⟨{status[0]}⟩")
                f.write(f"L{ln} {orig[ln]}  ||  {' '.join(words)}\n")
    with open(BASE/'counts_class.json','w',encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    with open(BASE/'class_compare.json','w',encoding='utf-8') as f:
        json.dump(compare_all, f, ensure_ascii=False, indent=1)
    for letter in ['24874','24876']:
        e = compare_all[letter]['markerad_läsning_nov']
        print('JÄMFÖRELSE', letter, 'markerad:', e['överensstämmande_i_sekvens'], 'av deras', e['deras_avkodade_ord'])
    print('OK')

if __name__ == '__main__':
    main()
