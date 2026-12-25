#!/usr/bin/env python3
# Steg 2-4: mekanisk dekryptering av frysta transkriptioner, status per ord, kontrolltest.
# Nyckel (fast, ändras aldrig): 1=a 3=e 5=i 7=o 9=u. Konsonanter oförändrade.
# Jämna siffror (0,2,4,6,8) har INGET nyckelvärde -> markeras, anpassas inte.
import re, json, random, itertools, sys
from pathlib import Path

BASE = Path('/home/hatch/workspace/research_notes/piccolomini1646')
KEY = {'1':'a','3':'e','5':'i','7':'o','9':'u'}

# ---------- lexikon (generiskt italienskt, från andra targets i repot - ej Piccolomini) ----------
lex = set()
for p in ['/home/hatch/workspace/cyphersolver-4559/repo/targets/alderotti1431/verification/test/freeze/lex_italian.txt',
          '/home/hatch/workspace/cyphersolver-4559/repo/targets/amherst1759/verification/wordlist.txt']:
    for line in open(p, encoding='utf-8', errors='replace'):
        w = line.strip().lower()
        if w: lex.add(w)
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

def attested(w):
    """Belagt italienskt ord? Normalisering: gemener, u/v-ekvivalens, j->i, initialt h valfritt."""
    w = w.lower().strip('.,;:!?\'’')
    if not w or not w.isalpha(): return False
    if w in lex or w in GAZ or w in FUNC: return True
    cands = {w}
    cands.add(w.replace('j','i'))
    if w.startswith('h'): cands.add(w[1:])
    else: cands.add('h'+w)
    # u/v-varianter
    base = list(cands)
    for c in base:
        cands.add(c.replace('v','u'))
        cands.add(c.replace('u','v'))
    for c in list(cands):
        if c.startswith('h'): cands.add(c[1:])
    return any(c in lex or c in GAZ or c in FUNC for c in cands)

# ---------- tokenisering som respekterar [ ] ----------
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
def expand(token):
    """Returnerar (varianter, oläslig_flagga). Varianter = lista av råsträngar."""
    illeg = False
    parts = []
    last = 0
    groups = []
    for m in BR.finditer(token):
        parts.append(token[last:m.start()])
        content = m.group(1)
        if content.startswith('...') or content == 'blot' or content == '?' or '...' in content:
            illeg = True
            groups.append(['�'])
        elif content.startswith('edge:'):
            groups.append([content[5:].strip()])
        elif '/' in content:
            groups.append(content.split('/'))
        else:
            groups.append([content, ''])  # osäkert tecken: med eller utan
        last = m.end()
    parts.append(token[last:])
    if not groups:
        return [token], False
    variants = []
    for combo in itertools.product(*groups):
        s = parts[0]
        for i, c in enumerate(combo):
            s += c + parts[i+1]
        variants.append(s)
    return variants, illeg

def decrypt(raw):
    """Mekanisk nyckelapplicering. Returnerar (text, har_omappad_siffra)."""
    out, unmapped = '', False
    for ch in raw:
        if ch in KEY: out += KEY[ch]
        elif ch.isdigit(): out += ch; unmapped = True
        else: out += ch
    return out, unmapped

def word_status(token, is_cipher):
    """Returnerar (status, visningstext, vald_variant)."""
    if not any(c.isalnum() for c in token if c not in '[]'):
        return None  # ren interpunktion - ej ord
    variants, illeg = expand(token)
    dec = []
    for v in variants:
        d, unm = decrypt(v) if is_cipher else (v, False)
        dec.append((v, d, unm))
    clean = token.strip('.,;:!?')
    if illeg:
        d0 = dec[0][1].replace('�','[...]')
        return ('ÖPPEN', d0, None)
    att = [(v,d) for (v,d,unm) in dec if not unm and attested(d.strip('.,;:!?\''))]
    has_unmapped = any(unm for (_,_,unm) in dec)
    if not any(g for g in BR.finditer(token)):  # inga hakparenteser alls
        v, d, unm = dec[0]
        if is_cipher:
            if unm: return ('ÖPPEN', d, None)          # jämn siffra saknar nyckelvärde
            if attested(d.strip('.,;:!?\'')): return ('SÄKER', d, v)
            return ('ÖPPEN', d, None)                   # ej belagt
        else:
            return ('SÄKER', d, v)
    # hakparenteser finns
    uniq = {d for (_, d) in att}
    if len(uniq) == 1:
        return ('TROLIG', att[0][1], att[0][0])
    if len(uniq) > 1:
        return ('ÖPPEN', dec[0][1], None)
    return ('ÖPPEN', dec[0][1], None)

# manuella raduppdelningar för blandade rader: (fil, rad) -> mängd chiffer-tokenindex
MIXED = {
    ('24876', 18): {0,1,2,3},          # n4 36 sl2d7g3r3 snp44turti | di vienno si ha l'auiso
    ('24876', 22): {0,2,3,4},          # Di3 | assai, | 46 [a/2]85n girt... (assai = klartext)
    ('24876', 26): {0},                # 3n75higr3n7u | tutto ach è ...
    ('24874', 23): {0},                # 265l3. | per la leve[n] ...
}

def process(fname, letter):
    lines_out, counts = [], {'totalt':0,'SÄKER':0,'TROLIG':0,'ÖPPEN':0,
                             'chiffer_totalt':0,'chiffer_SÄKER':0,'chiffer_TROLIG':0,'chiffer_ÖPPEN':0}
    cipher_stream = []   # (teckenlista per token) för kontrollen
    ambiguous_log = []
    for raw in open(BASE/fname, encoding='utf-8'):
        m = re.match(r'L(\d+) \[(\w)\]: (.*)', raw.rstrip('\n'))
        if not m: continue
        ln, typ, text = int(m.group(1)), m.group(2), m.group(3)
        if typ == 'A':
            lines_out.append((ln, text, text, 'ARKIV'))
            continue
        toks = tokenise(text)
        pt_words = []
        for ti, tok in enumerate(toks):
            is_c = (typ == 'C') or (typ == 'M' and (letter, ln) in MIXED and ti in MIXED[(letter, ln)])
            st = word_status(tok, is_c)
            if st is None:
                pt_words.append(tok); continue
            status, disp, chosen = st
            counts['totalt'] += 1; counts[status] += 1
            if is_c:
                counts['chiffer_totalt'] += 1; counts['chiffer_'+status] += 1
                # kontrollström: bastecken = första alternativet, utan oläsliga tecken
                if status != 'ÖPPEN' or True:
                    variants, illeg = expand(tok)
                    base = variants[0].replace('�','')
                    signs = [c for c in base if c.isalnum()]
                    if signs and not illeg:
                        cipher_stream.append(signs)
            if BR.search(tok):
                ambiguous_log.append((letter, ln, tok, status, disp, chosen))
            pt_words.append(f"{disp}⟨{status[0]}⟩")  # S/T/Ö markör
        lines_out.append((ln, text, ' '.join(pt_words), typ))
    return lines_out, counts, cipher_stream, ambiguous_log

results = {}
for fname, letter in [('transcription_24874_FROZEN.txt','24874'), ('transcription_24876_FROZEN.txt','24876')]:
    lo, cnt, stream, amb = process(fname, letter)
    results[letter] = (lo, cnt, stream, amb)
    # skriv dekrypteringsfil
    with open(BASE/f'decryption_{letter}.md','w',encoding='utf-8') as f:
        f.write(f"# Dekryptering inv. {letter} — transkription | klartext (⟨S⟩=SÄKER ⟨T⟩=TROLIG ⟨Ö⟩=ÖPPEN)\n\n")
        for ln, tr, pt, typ in lo:
            f.write(f"L{ln} [{typ}] {tr}  ||  {pt}\n")
    print(letter, json.dumps(cnt, ensure_ascii=False))

# ---------- STEG 4: kontroll - samma tecken i slumpad ordning, frö 2358 ----------
ctrl = {}
for letter in ['24874','24876']:
    lo, cnt, stream, amb = results[letter]
    signs = [s for tok in stream for s in tok]
    random.seed(2358)
    shuffled = signs[:]
    random.shuffle(shuffled)
    # återsegmentera med samma tokenlängder
    pos, att_count, tot = 0, 0, 0
    for tok in stream:
        seg = shuffled[pos:pos+len(tok)]; pos += len(tok)
        d, unm = decrypt(''.join(seg))
        tot += 1
        if not unm and attested(d): att_count += 1
    ctrl[letter] = {'tecken': len(signs), 'tokens': tot, 'belagda_i_kontroll': att_count,
                    'verkliga_belagda (SÄKER+TROLIG)': cnt['chiffer_SÄKER']+cnt['chiffer_TROLIG'],
                    'verkliga_chifferord': cnt['chiffer_totalt']}
    print('KONTROLL', letter, json.dumps(ctrl[letter], ensure_ascii=False))

with open(BASE/'counts.json','w',encoding='utf-8') as f:
    json.dump({'counts': {k: v[1] for k,v in results.items()}, 'control': ctrl,
               'ambiguous': {k: v[3] for k,v in results.items()}}, f, ensure_ascii=False, indent=1)
print('OK')
