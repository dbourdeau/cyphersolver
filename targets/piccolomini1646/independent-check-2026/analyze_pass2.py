#!/usr/bin/env python3
# PASS 2 — fullständiga Vlnas-nyckeln (key_frozen.tsv, katalog 2358) på de frysta transkriptionerna.
# Pass 1 står orörd. Detta är ett separat, tydligt märkt andra pass.
#
# NYCKELN (key_frozen.tsv — byte-identisk med key.tsv, sha256 25978815d83559ad…):
#   1=a  3=e  5=i  7=o  9=u        (udda siffra = vokal)
#   2,4,6,8,0 = null               (jämn siffra / nolla = betydelselös)
#   a,e,i,o,u (bokstav) = null     (vokalbokstav = betydelselös)
#   w,x,y = null                   (oanvänd bokstav = betydelselös)
#   S = klass {s, i}               (bokstaven s eller siffran 5)
#   G = klass {g, q, u, v}         (bokstaven g, bokstaven q eller siffran 9)
#   f (tecknet) = långt s -> s     (SIGN_CONVENTIONS: vanligt f skrivs F i reviderade kopior
#                                   och passerar bokstavligt; vår kopia har bara 'f', så
#                                   'f' behandlas som klassen {f, s} — se rapporten)
#   ? = tecken ej utläst
# Konsonanterna b c d h k l m n p r t v z passerar bokstavligt.
#
# VÅR KOPIAS ALFABET -> NYCKELN (mekaniskt):
#   - siffror som de står (1,3,5,7,9 vokaler; 0,2,4,6,8 nuller)
#   - vokalbokstäver a e i o u (även versaler) = null; w x y = null
#   - bedömd bokstav står som bedömd: 's' = s, '5' = i (bedömd femma, nyckelns egen regel:
#     "only where the shape is read as a five; else class S"), 'g' = g, 'q' = q, '9' = u
#     ("when the shape is clearly a nine; else class G")
#   - hakparentes [s/5]/[5/s] = klassen S {s, i}; övriga [x/y] = kopians egna formalternativ
#   - 'f' = klassen {f, s} (kopian skiljer inte F från långt s)
#   - [...], [blot], [?] = oläsligt -> ÖPPEN
#
# BELAGDHET v2 (samma test för verklig text och kontroll):
#   lexikon = Pass 1:s två listor (alderotti1431 lex_italian.txt, amherst1759 wordlist.txt)
#             + ruggieri1543 audit_lexicon_cinquecento.txt (110 308 korpusbelagda böjda
#               cinquecentoformer — bl.a. feci och conio, som Pass 1:s lemmalexikon missade)
#             + Pass 1:s GAZ- och FUNC-listor
#   plus stamskikt: ett ord är också belagt om dess stam (efter avdrag av en erkänd
#   italiensk böjningsändelse) finns som stam hos något lexikonord.
import re, json, random, itertools, hashlib, unicodedata
from pathlib import Path
from difflib import SequenceMatcher

BASE = Path('/home/hatch/workspace/research_notes/piccolomini1646')
REPO = Path('/home/hatch/workspace/cyphersolver-4559/repo/targets/piccolomini1646')

# ---------- 0. frysverifiering ----------
EXPECT = {'transcription_24874_FROZEN.txt': 'f830b341fbeeb44bb5c55a5b3af8cedc5c8e7d6150886110b2e414a990a1e347',
          'transcription_24876_FROZEN.txt': 'b519698a311ea1e6625bd7dc43589fca8fe74b13e71c5dbf00c50e37d9b57e7a'}
for fn, h in EXPECT.items():
    actual = hashlib.sha256((BASE/fn).read_bytes()).hexdigest()
    assert actual == h, f'HASHAVVIKELSE {fn}: {actual}'
print('Frysta transkriptioner verifierade mot sha256.')

# ---------- 1. lexikon + belagdhet v2.1 ----------
# Tier A (kurerade italienska listor): alderotti1431 lex_italian.txt + GAZ + FUNC (som Pass 1).
# Tier B (böjda former): ruggieri1543 audit_lexicon_cinquecento.txt — 110 308 korpusbelagda
#   cinquecentoformer. Listan innehåller även korpusskräp (engelska ord, förkortningar,
#   fragment), så direkt medlemskap räcker INTE: ordet måste dessutom bekräftas av en stam
#   (>=3 tecken, med vokal) som delas med något ord i den samlade stammängden.
#   Det är så feci (stam fec, av fece) och conio (stam coni, av coniare) blir belagda.
# Amhersts wordlist (Pass 1) är UTESLUTEN: den är en engelsk ordlista för ett annat mål
#   (Amherst 1759) och gav falska belägg för engelska ord (t.ex. 'spot').
# Stamregeln gäller även icke-listade former: böjning av ett listat lemma via erkänd ändelse.
# Vakter: ett belagt ord måste innehålla en vokal; enbokstavsord räknas bara om de är
#   a, e, o, à, è (riktiga enbokstavsord på italienska).
lex = set()
for line in open('/home/hatch/workspace/cyphersolver-4559/repo/targets/alderotti1431/verification/test/freeze/lex_italian.txt', encoding='utf-8', errors='replace'):
    w = line.strip().lower()
    if w and not w.startswith('#'): lex.add(w)
lexB = set()
for line in open('/home/hatch/workspace/cyphersolver-4559/repo/targets/ruggieri1543/audit_lexicon_cinquecento.txt', encoding='utf-8', errors='replace'):
    w = line.strip().lower()
    if w and not w.startswith('#'): lexB.add(w)
GAZ = {'michele','sala','sebastiano','roma','vienna','vienno','baviera','bauiera',
       'piccolomini','ottavio','marco','don','primo','pane','stato','questo','quello',
       'colleggiamo','incaminarsi','avertano','concluder','notificatione','mortificatione',
       'pregiudichi','marchese','benche','oportuno','opportuno','seguit','fati','bona',
       'auiso','aviso','leven','levata','passo','venuto','dello','della','delle','degli',
       'sij','hora','nouo','novo','di3'}
FUNC = {'a','e','o','à','è','il','lo','la','li','le','di','de','del','dello','della','al','alla',
        'che','chi','si','ci','vi','ne','se','non','in','con','per','su','sul','ha','ho','mi','ti',
        'io','tu','lui','lei','noi','voi','loro','un','una','uno','da','dal','dalla','et','ed',
        'più','qua','qui','sin','ben','bene','poco','tanto','tanta','assai','mentre','quando',
        'questo','questa','quello','quella','questi','suo','suoi','sua','sue','mio','mia','loro',
        'esser','essere','fatto','fatti','fati','hora','ora','nouo','anch','anco','re','s','l','d',
        'die','sij','stao','pan','vien','vienno'}
WORDSET = lex | GAZ | FUNC   # tier A
ALLWORDS = WORDSET | lexB

SUFFIXES = ['arono','avano','avate','avamo','erei','erai','erebbe','ando','endo',
            'ato','uto','ito','ata','uta','ita','ati','uti','iti','ate','ute','ite',
            'avo','ava','avi','ano','ono','assi','asti','asse','ai','ò','à','a','e','i','o','u']
STEMS = set()
for w in ALLWORDS:
    if not w.isalpha(): continue
    for s in SUFFIXES:
        if w.endswith(s) and len(w) - len(s) >= 2:
            STEMS.add(w[:-len(s)])

VOWELS = set('aeiouàèéìòù')
def _stem_ok(stem):
    return len(stem) >= 3 and any(c in VOWELS for c in stem)

# stam -> källord (för att kräva att stammen delas av ett ANNAT ord än kandidaten själv)
STEM_SRC = {}
for w in ALLWORDS:
    if not w.isalpha(): continue
    for s in SUFFIXES:
        if w.endswith(s) and len(w) - len(s) >= 2:
            STEM_SRC.setdefault(w[:-len(s)], set()).add(w)
STEMS = set(STEM_SRC)

def _variants(w):
    cands = {w, w.replace('j','i')}
    base = list(cands)
    for c in base:
        if c.startswith('h'): cands.add(c[1:])
        else: cands.add('h'+c)
    base = list(cands)
    for c in base:
        cands.add(c.replace('v','u')); cands.add(c.replace('u','v'))
    out = set()
    for c in cands:
        out.add(c)
        if c.startswith('h'): out.add(c[1:])
    return out

def attested(w):
    """Belagdhet v2.1: tier A (kurerat italienskt) med Pass 1:s stavningsvarianter;
    tier B/stamregeln på den omodifierade formen: stammen (>=3 tecken, med vokal) ska
    delas av minst ett annat ord i den samlade listmängden, och ordet ska antingen
    finnas i cinquecento-listan eller vara minst 4 tecken (böjning av listat lemma).
    Samma test för verklig text och kontroll."""
    w = w.lower().strip('.,;:!?\'’')
    if not w or not w.isalpha(): return False
    for v in _variants(w):
        if len(v) == 1:
            if v in ('a','e','o','à','è'): return True
            continue
        if not any(c in VOWELS for c in v): continue
        if v in WORDSET: return True
    v = w
    if len(v) >= 2 and any(c in VOWELS for c in v):
        for s in SUFFIXES:
            if v.endswith(s):
                stem = v[:-len(s)]
                if _stem_ok(stem) and any(src != v for src in STEM_SRC.get(stem, ())):
                    if v in lexB or len(v) >= 4:
                        return True
    return False

for probe, expect in [('feci',True), ('conio',True), ('higri',False), ('sldogere',False),
                      ('gouerno',True), ('mingcame',False), ('fec',False),
                      ('dells',False), ('spot',False), ('bl',False), ('gn',False),
                      ('huo',True), ('sec',False), ('ile',False), ('pev',True), ('eii',False)]:
    got = attested(probe)
    print(f'  belagdhet({probe}) = {got} (förväntat {expect})')
    assert got == expect, f'belagdhetstest fallerade för {probe}'

# ---------- 2. tokenisering + expansion med valspårning ----------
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

BR = re.compile(r'\[([^\]]*)\]')
def class_id(content):
    c = content.replace(' ', '')
    if c in ('s/5','5/s'): return 'S'
    return c  # övriga hakklasser namnges med sitt innehåll

def expand_tracked(token):
    """Returnerar (varianter, oläslig). variant = (råsträng, val) där val är lista av
    (klass, valt_alternativ) för varje hakgrupp. Första varianten = basvarianten
    (första alternativet i varje grupp), som i Pass 1."""
    parts, groups, last, illeg = [], [], 0, False
    for m in BR.finditer(token):
        parts.append(token[last:m.start()])
        content = m.group(1)
        if content.startswith('...') or content == 'blot' or content == '?' or '...' in content:
            illeg = True
            groups.append([('�', (class_id(content), '�'))])
        elif content.startswith('edge:'):
            groups.append([(content[5:].strip(), ('edge', content[5:].strip()))])
        elif '/' in content:
            groups.append([(alt, (class_id(content), alt)) for alt in content.split('/')])
        else:
            groups.append([(content, (class_id(content), content)),
                            ('', (class_id(content), '∅'))])
        last = m.end()
    parts.append(token[last:])
    if not groups:
        return [(token, [])], False
    variants = []
    for combo in itertools.product(*groups):
        s = parts[0]; choices = []
        for i, (txt, ch) in enumerate(combo):
            s += txt + parts[i+1]; choices.append(ch)
        variants.append((s, choices))
    return variants, illeg

# ---------- 3. nyckeln ----------
def sign_out(ch):
    """Returnerar lista av möjliga utsträngar för ett tecken."""
    if '0' <= ch <= '9':
        return [{'1':'a','3':'e','5':'i','7':'o','9':'u'}.get(ch, '')]
    c = ch.lower()
    if c in 'aeiou': return ['']            # vokalbokstav = null
    if c in 'wxy': return ['']              # oanvänd bokstav = null
    if c == 'f': return ['f','s']           # kopians f = klassen {f (vanligt f), s (långt s)}
    if c.isalpha(): return [c]              # konsonant passerar (även bedömd g, q, s)
    return ['']                             # interpunktion m.m. faller bort

def readings_of(raw):
    """Alla distinkta avkodningar av en rå variantsträng, med f-val spårade.
    Returnerar dict avkodning -> lista av f-val ('f'/'s' per f-tecken)."""
    outs = {'': []}
    for ch in raw:
        vals = sign_out(ch)
        new = {}
        for prefix, fchoices in outs.items():
            for v in vals:
                key = prefix + v
                fc = fchoices + ([v] if ch.lower() == 'f' and ch.isalpha() else [])
                if key not in new: new[key] = fc
        outs = new
    return outs

def clean(w):
    return w.strip('.,;:!?')

def cipher_status(token):
    """(status, visning, vald_avkodning, val) för ett chifferord i Pass 2."""
    if not any(c.isalnum() for c in token if c not in '[]'):
        return None
    variants, illeg = expand_tracked(token)
    if illeg:
        d0 = readings_of(variants[0][0])
        disp = next(iter(d0)).replace('�','[...]') if d0 else '[...]'
        return ('ÖPPEN', disp if disp else '[...]', None, [])
    att = {}   # avkodning -> val
    for raw, choices in variants:
        for dec, fch in readings_of(raw).items():
            d = clean(dec)
            if d and attested(d) and d not in att:
                att[d] = choices + ([('f-klass', v) for v in fch] if fch else [])
    has_amb = bool(BR.search(token)) or any(c.lower() == 'f' and c.isalpha() for c in token)
    if not has_amb:
        decs = readings_of(variants[0][0])
        d = clean(next(iter(decs)))
        if d and attested(d): return ('SÄKER', d, d, [])
        return ('ÖPPEN', d, None, [])
    if len(att) == 1:
        d, ch = next(iter(att.items()))
        return ('TROLIG', d, d, ch)
    if len(att) > 1:
        d0 = clean(next(iter(readings_of(variants[0][0]))))
        return ('ÖPPEN', d0, None, [])
    d0 = clean(next(iter(readings_of(variants[0][0]))))
    return ('ÖPPEN', d0, None, [])

# klartextord: Pass 1:s logik (oförändrad nyckel = identitet), men med belagdhet v2
def clear_status(token):
    if not any(c.isalnum() for c in token if c not in '[]'):
        return None
    variants, illeg = expand_tracked(token)
    if illeg: return ('ÖPPEN', variants[0][0], None, [])
    if not BR.search(token):
        return ('SÄKER', variants[0][0], variants[0][0], [])
    att = {clean(raw) for raw, _ in variants if clean(raw) and attested(clean(raw))}
    if len(att) == 1: return ('TROLIG', next(iter(att)), next(iter(att)), [])
    return ('ÖPPEN', variants[0][0], None, [])

MIXED = {('24876', 18): {0,1,2,3}, ('24876', 22): {0,2,3,4},
         ('24876', 26): {0}, ('24874', 23): {0}}

def process(fname, letter):
    lines_out, counts = [], {'totalt':0,'SÄKER':0,'TROLIG':0,'ÖPPEN':0,
                             'chiffer_totalt':0,'chiffer_SÄKER':0,'chiffer_TROLIG':0,'chiffer_ÖPPEN':0}
    stream, accepted, resolutions = [], [], []
    for raw_line in open(BASE/fname, encoding='utf-8'):
        m = re.match(r'L(\d+) \[(\w)\]: (.*)', raw_line.rstrip('\n'))
        if not m: continue
        ln, typ, text = int(m.group(1)), m.group(2), m.group(3)
        if typ == 'A':
            lines_out.append((ln, text, text, 'ARKIV')); continue
        pt_words = []
        for ti, tok in enumerate(tokenise(text)):
            is_c = (typ == 'C') or (typ == 'M' and (letter, ln) in MIXED and ti in MIXED[(letter, ln)])
            st = cipher_status(tok) if is_c else clear_status(tok)
            if st is None:
                pt_words.append(tok); continue
            status, disp, chosen, choices = st
            counts['totalt'] += 1; counts[status] += 1
            if is_c:
                counts['chiffer_totalt'] += 1; counts['chiffer_'+status] += 1
                variants, illeg = expand_tracked(tok)
                base = variants[0][0].replace('�','')
                signs = [c for c in base if c.isalnum()]
                if signs and not illeg:
                    stream.append(signs)
                    if status in ('SÄKER','TROLIG'):
                        accepted.append((ln, tok, chosen))
                if choices:
                    resolutions.append((ln, tok, status, chosen, choices))
            pt_words.append(f"{disp}⟨{status[0]}⟩")
        lines_out.append((ln, text, ' '.join(pt_words), typ))
    return lines_out, counts, stream, accepted, resolutions

results = {}
for fname, letter in [('transcription_24874_FROZEN.txt','24874'), ('transcription_24876_FROZEN.txt','24876')]:
    lo, cnt, stream, acc, res = process(fname, letter)
    results[letter] = (lo, cnt, stream, acc, res)
    with open(BASE/f'decryption_pass2_{letter}.md','w',encoding='utf-8') as f:
        f.write(f"# Pass 2 — inv. {letter}, fullständiga Vlnas-nyckeln (key_frozen.tsv) på fryst transkription\n")
        f.write("# transkription | avkodning (⟨S⟩=SÄKER ⟨T⟩=TROLIG ⟨Ö⟩=ÖPPEN)\n\n")
        for ln, tr, pt, typ in lo:
            f.write(f"L{ln} [{typ}] {tr}  ||  {pt}\n")
    print(letter, json.dumps(cnt, ensure_ascii=False))

# ---------- 4. kontroll (samma konstruktion som Pass 1, frö 2358) ----------
ctrl = {}
for letter in ['24874','24876']:
    lo, cnt, stream, acc, res = results[letter]
    signs = [s for tok in stream for s in tok]
    random.seed(2358)
    shuffled = signs[:]; random.shuffle(shuffled)
    pos, att_count = 0, 0
    for tok in stream:
        seg = ''.join(shuffled[pos:pos+len(tok)]); pos += len(tok)
        hit = False
        for dec in readings_of(seg):
            d = clean(dec)
            if d and attested(d): hit = True; break
        if hit: att_count += 1
    real_att = sum(1 for (ln, tok, ch) in acc)  # accepterade bland strömtokens (accepterade är per konstruktion strömtokens)
    ctrl[letter] = {'tecken': len(signs), 'tokens': len(stream),
                    'belagda_i_kontroll': att_count,
                    'verkliga_belagda (SÄKER+TROLIG)': cnt['chiffer_SÄKER']+cnt['chiffer_TROLIG'],
                    'verkliga_chifferord': cnt['chiffer_totalt']}
    print('KONTROLL', letter, json.dumps(ctrl[letter], ensure_ascii=False))

# ---------- 5. jämförelse med målets läsningar ----------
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
    txt = re.sub(r'\[[^\]]*\]', ' ', txt)   # hakparenteser = deras osäkra/gissade ord, utesluts
    return [w for w in (norm(t) for t in txt.split()) if w]

compare = {}
for letter in ['24874','24876']:
    lo, cnt, stream, acc, res = results[letter]
    ours = [norm(ch) for (ln, tok, ch) in acc]
    entry = {'våra_accepterade': ours}
    for name, theirs in [('markerad_läsning_nov', their_marked_words(letter)),
                         ('lettura_andra_läsningen', letture_words(letter))]:
        sm = SequenceMatcher(a=theirs, b=ours, autojunk=False)
        matched = sum(b.size for b in sm.get_matching_blocks())
        matched_theirs = set(); matched_ours = set()
        for b in sm.get_matching_blocks():
            matched_theirs.update(range(b.a, b.a+b.size))
            matched_ours.update(range(b.b, b.b+b.size))
        entry[name] = {'deras_avkodade_ord': len(theirs), 'våra_accepterade_ord': len(ours),
                       'överensstämmande_i_sekvens': matched,
                       'deras_ej_matchade': [theirs[i] for i in range(len(theirs)) if i not in matched_theirs],
                       'våra_ej_matchade': [ours[i] for i in range(len(ours)) if i not in matched_ours]}
    compare[letter] = entry
    print('JÄMFÖRELSE', letter, json.dumps({k: (v if k=='våra_accepterade' else {kk: vv for kk, vv in v.items() if kk in ('deras_avkodade_ord','våra_accepterade_ord','överensstämmande_i_sekvens')}) for k, v in entry.items()}, ensure_ascii=False))

with open(BASE/'counts_pass2.json','w',encoding='utf-8') as f:
    json.dump({'counts': {k: v[1] for k, v in results.items()}, 'control': ctrl,
               'accepted': {k: v[3] for k, v in results.items()},
               'resolutions': {k: v[4] for k, v in results.items()}}, f, ensure_ascii=False, indent=1)
with open(BASE/'pass2_compare.json','w',encoding='utf-8') as f:
    json.dump(compare, f, ensure_ascii=False, indent=1)
print('OK')
