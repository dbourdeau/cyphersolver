"""Shared reader for the glossed Pisa letters of 1495-96 (DECODE R1924): parse a transcription, decode every cipher word
with its key, compare it with the recipient's clerk's gloss and count words.

Transcription format: one manuscript line per row, "Lnn " (or Rnn, Vnn) then the line. Clear text in {}, the clerk's
gloss in [] after the group it glosses, groups separated by " / " or " · " (a gloss also closes its group), "?" after a
doubtful sign, code words as <...>, <code:...> or @... (one unit each). The parser follows the one written by the cold
checker of these files (countcheck/recount.py in the working folder).

A cipher word counts as READ (the strict count, as the repository counts letters with a period decipherment) only when
the key gives the whole word: every sign has a value and none is doubtful on the image, and
  - the key output agrees with the clerk's gloss (status AGREE), or
  - it differs from a legible gloss only in spelling (status KEYDIFF, accepted in judgements.tsv, e.g. salute / saluti), or
  - there is no legible gloss and judgements.tsv accepts the output as the word (status KEYONLY).
Everything else is a hole: a word where the key leaves a sign without a value (status GLOSS when the clerk's gloss gives
it, OPEN when not), a KEYDIFF that is not a spelling variant, unglossed code words, and key outputs that judgements.tsv
rejects. A value ending in '?' in a key file is no value.
A second figure, 'read with the clerk's gloss', also counts GLOSS and every KEYDIFF word (the gloss is the period
decipherment); it is reported beside the strict count, never in its place.
Spelling is compared after folding: case, u/v, i/j/y, h dropped, z=s, x=s, doubled letters single.
"""
import re, csv, os, collections

def read_key(path):
    k = {}
    for r in csv.reader(open(path, encoding='utf-8'), delimiter='\t'):
        if not r or r[0] in ('sign',) or (r[0].startswith('#') and r[0] != '#'):
            continue
        v = r[1].strip() if len(r) > 1 else ''
        if v and v != '?' and not v.endswith('?'):
            k[r[0]] = v
    return k

def fold(s):
    s = re.sub(r'[^a-z]', '', s.lower())
    for a, b in (('j', 'i'), ('v', 'u'), ('y', 'i'), ('h', ''), ('z', 's'), ('x', 's')):
        s = s.replace(a, b)
    return re.sub(r'(.)\1+', r'\1', s)

def clean_gloss(g):
    if g is None: return ''
    return re.sub(r'\([^()]*\)', ' ', g).replace('ſ', 's').replace(':', ' ').strip()

def legible(g):
    return bool(re.fullmatch(r"[A-Za-z' ]*[A-Za-z][A-Za-z' ]*", clean_gloss(g)))

CODE = r'<code:[^>]*>|<[^<>]*>|@\S+'
SKIP = ('.', ':', ';', ',', '//', '⌐', '-', '|', '/', '...', '..', '…')

def parse_groups(rest):
    rest = re.sub(r'<del>.*?</del>', ' ', rest)
    rest = re.sub(r'~~.*?~~', ' ', rest)
    rest = re.sub(r'\{[^{}]*\}', ' | ', rest)
    glosses = []
    def gsub(m):
        glosses.append(m.group(1)); return ' ⟦%d⟧ | ' % (len(glosses) - 1)
    rest = re.sub(r'\[([^\]]*)\]', gsub, rest)
    rest = re.sub(r'\([^()]*\)', ' ', rest)
    rest = re.sub(r'\([^()]*\)', ' ', rest)
    codes = []
    def csub(m):
        codes.append(m.group(0)); return ' ⟨%d⟩ ' % (len(codes) - 1)
    rest = re.sub(CODE, csub, rest)
    out = []
    for part in re.split(r'\s/\s|·|\|', ' ' + rest + ' '):
        gl, units = None, []
        for t in part.split():
            m = re.fullmatch(r'⟦(\d+)⟧', t)
            if m: gl = glosses[int(m.group(1))]; continue
            m = re.fullmatch(r'⟨(\d+)⟩', t)
            if m: units.append(('C', codes[int(m.group(1))])); continue
            if t in SKIP: continue
            units.append(('S', t))
        if units: out.append([units, gl])
        elif gl is not None and out and out[-1][1] is None: out[-1][1] = gl
    return out

def code_key(tok):
    m = re.fullmatch(r'<code:([^>]*)>', tok)
    if m: return '@' + m.group(1)
    m = re.fullmatch(r'<([^<>]*)>', tok)
    if m: return '@' + m.group(1)
    return tok

def decode(units, key):
    parts, allv = [], True
    for typ, tok in units:
        if typ == 'C':
            v = key.get(code_key(tok))
            if v: parts.append('<' + v + '>')
            else: parts.append('[' + tok + ']'); allv = False
            continue
        base = tok[:-1] if tok.endswith('?') and len(tok) > 1 else tok
        v = key.get(base)
        if v is None or tok.endswith('?') or tok == '?':
            parts.append('.'); allv = False
        else:
            parts.append(v)
    return parts, allv

def wild_match(parts, gloss):
    pat = ''
    for p in parts:
        if p == '.': pat += '[a-z]{0,2}'
        elif p.startswith('['): return False
        else: pat += re.escape(fold(p.strip('<>')))
    return re.fullmatch(pat, fold(gloss)) is not None

def lines(path, labpat=r'^([LRV]\d+)\s'):
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#'): continue
        m = re.match(labpat, ln)
        if m:
            rest = ln[m.end():]
            rest = rest.split('   # ')[0]      # an inline note after three spaces and # (the sign # itself stands alone)
            yield m.group(1), rest

def words(page, path, keys, switch=None):
    """keys: key dict, or (key1, key2) with switch=(line, n_groups): the first n groups of that line and all lines before
    it use key1, the rest key2."""
    rows, seen_switch = [], False
    for lab, rest in lines(path):
        for gi, (units, gl) in enumerate(parse_groups(rest)):
            if switch:
                if lab == switch[0] and gi >= switch[1]: seen_switch = True
                key = keys[1] if seen_switch else keys[0]
            else:
                key = keys
            parts, allv = decode(units, key)
            dec = ''.join(parts)
            g = clean_gloss(gl)
            if legible(gl):
                if allv: st = 'AGREE' if fold(dec.replace('<', '').replace('>', '')) == fold(g) else 'KEYDIFF'
                else: st = 'GLOSS'
            else:
                st = 'KEYONLY' if allv else 'OPEN'
            rows.append(dict(page=page, line=lab, group=gi + 1, signs=' '.join(t for _, t in units), decoded=dec,
                             gloss=gl or '', status=st, units=len(units)))
    return rows

WHY = {'AGREE': 'key and gloss agree', 'GLOSS': "the key leaves a sign without a value; the clerk's gloss gives the word",
       'OPEN': 'hole'}

def judge(rows, jpath):
    """Decisions in judgements.tsv apply to KEYONLY and KEYDIFF words only (is the key output the word?)."""
    J = {}
    if os.path.exists(jpath):
        for r in csv.DictReader(open(jpath, encoding='utf-8'), delimiter='\t'):
            J[(r['page'], r['line'], r['group'])] = (int(r['read']), r['why'])
    used, missing = set(), []
    for r in rows:
        k = (r['page'], r['line'], str(r['group']))
        if r['status'] in ('KEYONLY', 'KEYDIFF'):
            if k in J:
                r['read'] = J[k][0]; r['why'] = J[k][1]; used.add(k)
            else:
                r['read'] = 0; r['why'] = 'no decision'; missing.append(k)
        else:
            r['read'] = int(r['status'] == 'AGREE'); r['why'] = WHY[r['status']]
        r['read_with_gloss'] = int(r['read'] == 1 or r['status'] in ('GLOSS', 'KEYDIFF'))
    return missing, set(J) - used
def write_words(rows, path):
    with open(path, 'w', encoding='utf-8') as f:
        f.write('page\tline\tgroup\tsigns\tunits\tdecoded\tgloss\tstatus\tread\tread_with_gloss\twhy\n')
        for r in rows:
            f.write('\t'.join(str(r[k]) for k in ('page', 'line', 'group', 'signs', 'units', 'decoded', 'gloss', 'status', 'read', 'read_with_gloss', 'why')) + '\n')

def write_decryption(rows, path, header):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(header)
        cur = None
        for r in rows:
            lab = r['page'] + ' ' + r['line']
            if lab != cur:
                if cur: f.write('\n')
                f.write(lab + ':'); cur = lab
            f.write(' ' + r['decoded'])
        f.write('\n')
