# NAP-CMP-24 step 3 v1.1 (from NAP-CMP-23 dec_v1.0.py; changes: N1 first-option index, S2_04 lone-digit rule, R8093 P2 per line, blind-only pages decoded on their own line): decode the blind transcription ONCE with the frozen key of each record's figure of record; mechanical read figures on ours and blind.
# python3 -I dec_v1.1.py
# Run log (v1.1): first launch stopped at the ledger path (a version rename had hit an input name) before any key was used or any text decoded; fixed and run once. All 52 validation lines True or MATCH.
# Public outputs (no key value, no decoded text): blind_rawformat_v1.1.txt, blind_tokenised_A_v1.1.txt, read_figures_v1.1.tsv, validation_v1.1.txt
# Private outputs (decoded text, per-figure word flags): ../PRIVATE_KEY/S3_blind_decode/
from pathlib import Path
_HERE = Path(__file__).resolve().parent
import sys, os, re, json, hashlib, importlib.util, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'S1_align'))
import nap
os.chdir(HERE)
PRIV = os.path.join(HERE, '..', 'PRIVATE_KEY', 'S3_blind_decode')
for k, p in nap.KEYS.items():
    assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == nap.KEY_SHA[k], 'hash commitment fails for ' + k
def load(path, keypath, name):
    sys.argv = [path, keypath]
    sys.path.insert(0, os.path.dirname(path))
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    sys.path.pop(0); return m
TOK = load(nap.W + '/S2_03b/T1_transcription/tok.py', '', 'tokmod')
DEC = {}
def decoder(rec):
    sysn, key, raw, dec, tx, role = nap.REC[rec]
    if dec not in DEC: DEC[dec] = load(dec, nap.KEYS[key], 'dec%d' % len(DEC))
    return DEC[dec]
# vocabulary exactly as vocab_help.py
def fold(s): return s.lower().replace('v', 'u').replace('j', 'i')
V = set()
for f in ('it-nunziature.txt', 'it-renaissance.txt'):
    for w in re.findall(r"[a-zàèéìòù]+", open(str(_HERE.parents[5] / 'lang' / 'corpora' / f), encoding='utf-8', errors='ignore').read().lower()):
        V.add(fold(w.translate(str.maketrans('àèéìòù', 'aeeiou'))))
def invocab(s): return fold(s.replace('?', '')) in V

# ---------- tokeniser with figure indices (mirror of tok.py; checked against tok.tok output below) ----------
def tok_idx(lines):
    """lines: list of event lists ('d',sym,q,idx)|('c',text) -> list of token lists [(tok, [idx..])], one per line"""
    out = []; carry = None; cq = False; ci = None
    for ev in lines:
        row = []
        for s in ev:
            if s[0] == 'c':
                if carry is not None: row.append((carry + ('?' if cq else '') + '!', [ci])); carry = None
                row.append(('?' if s[1] in ('{blot}', '{illegible}') else s[1], []))
                continue
            d, q, ix = s[1], s[2], s[3]
            if carry is None:
                if d == '2': row.append(('/', [ix])); continue
                carry, cq, ci = d, q, ix; continue
            if d == '2':
                row.append(({'6': '.', '8': ':'}.get(carry, carry + '!'), [ci])); row.append(('/', [ix])); carry = None; continue
            row.append(('?' if 'x' in carry + d else carry + d + ('?' if (cq or q) else ''), [ci, ix])); carry = None
        out.append(row)
    if carry is not None: out[-1].append((carry + '!', [ci]))
    return out
def tok_string(row): return ' '.join(t for t, _ in row) + ' |'

def units_idx(rows, v11):
    """mirror of decoder parse(): -> list of ('code',t,doubt,idx) | ('sep',) | ('stop',) | ('clear',)"""
    U = []
    for row in rows:
        if row is None: U.append(('sep',)); continue
        parts = []; cur = []
        for t, ix in row:
            if t.startswith('{'):
                parts.append(cur); parts.append([('CLEAR', ix)]); cur = []
            else: cur.append((t, ix))
        parts.append(cur)
        for part in parts:
            if part and part[0][0] == 'CLEAR': U.append(('clear',)); continue
            for j, (t, ix) in enumerate(part):
                if t in ('|', '='): continue
                if v11 == '74150' and re.fullmatch(r'[74150]\??!', t.replace('!?', '?!')) and j + 1 < len(part) and part[j + 1][0] == '/': U.append(('stop',)); continue
                if v11 == 'any' and t not in ('/', '.', ':', '?', '?/') and re.fullmatch(r'\d\??!', t): U.append(('stop',)); continue  # S2_04 decode_v1.1.py LONE_AS_MARK
                if t == '/': U.append(('sep',))
                elif t in ('.', ':'): U.append(('stop',))
                elif t in ('?', '?/'):
                    U.append(('code', '??', True, ix))
                    if t == '?/': U.append(('sep',))
                else: U.append(('code', t.replace('?', ''), '?' in t, ix))
    return U
def merge_idx(units, s01):
    out = []; i = 0
    while i < len(units):
        u = units[i]
        if s01: ok = u[0] == 'code' and len(u[1]) == 2 and u[1][0] == '9' and i + 1 < len(units) and units[i + 1][0] == 'code' and len(units[i + 1][1]) == 2
        else: ok = u[0] == 'code' and len(u[1]) == 2 and u[1][0] == '9' and '!' not in u[1] and i + 1 < len(units) and units[i + 1][0] == 'code' and len(units[i + 1][1]) == 2 and '!' not in units[i + 1][1] and units[i + 1][1] != '??'
        if ok: out.append(('code', u[1] + units[i + 1][1], u[2] or units[i + 1][2], u[3] + units[i + 1][3])); i += 2
        else: out.append(u); i += 1
    return out
def words_idx(units, s01):
    out = []; w = []
    for u in merge_idx(units, s01):
        if u[0] == 'code': w.append(u)
        else:
            if w: out.append(w); w = []
    if w: out.append(w)
    return out
# BC tokeniser (common2.parse) with indices
def bc_parse_idx(seq):
    words = []; w = []; i = 0; n = len(seq)
    while i < n:
        c = seq[i][0]
        if c == '5':
            if w: words.append(w); w = []
            i += 1; continue
        if c == '6' and i + 3 < n: w.append((''.join(x[0] for x in seq[i:i + 4]), [x[1] for x in seq[i:i + 4]])); i += 4; continue
        if i + 1 >= n or seq[i + 1][0] == '5': w.append((c + '!', [seq[i][1]])); i += 1; continue
        w.append((seq[i][0] + seq[i + 1][0], [seq[i][1], seq[i + 1][1]])); i += 2
    if w: words.append(w)
    return words

# ---------- event streams with global figure indices ----------
B = nap.load_blind()
def blind_events(rec, page_order):
    """blind events per page in OUR page order, figure index = index in nap.flat_blind of that page (page, k)"""
    pages = dict(B[rec]); out = []
    order = [p for p in page_order if p in pages] + [p for p, _ in B[rec] if p not in page_order]
    for p in order:
        k = 0; lines = []
        for lineno, ev, n in pages[p]:
            L = []
            for e in ev:
                if e[0] == 'c': L.append(('c', e[1])); continue
                sym = e[1]; q = e[2]
                if e[3] is not None: sym = _first_opt(rec, p, lineno, k)
                if sym == 'a': sym = '2'
                L.append(('d', sym, q, (p, k))); k += 1
            lines.append(L)
        out.append((p, lines))
    return out
_RAWB = {}
def _first_opt(rec, p, lineno, k): return _RAWB[(rec, p, k)]
# first option of each [a|b] as written: re-read the blind line text in order
def _index_first_options():
    # N1: the parser keeps options as a set; recover the written order from the raw text with the same regex
    rec = None; page = None; k = 0
    for ln in open(nap.N1, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('RE-READ AT HIGHER ZOOM'): break
        m = re.match(r'=== (R\d{4}).*?IMG_R\d{4}_I\d+_(P\d?)\b', ln)
        if m: rec = m.group(1); page = m.group(2); k = 0; continue
        if rec is None: continue
        m = re.match(r'L(\d+) \[(\d+)\] (.*)$', ln)
        if not m: continue
        body = re.sub(r'\([^)]*\)', ' ', m.group(3))
        for part in re.split(r'(\{[^}]*\})', body):
            if part.startswith('{'): continue
            for f in nap.FIG.finditer(part):
                if f.group(1): _RAWB[(rec, page, k)] = f.group(1)
                k += 1
_index_first_options()
assert all(v is not None for v in _RAWB.values())

def ours_events(rec):
    out = []
    for p, ls in nap.parse_ours(rec):
        k = 0; lines = []
        for ev in ls:
            L = []
            for e in ev:
                if e[0] == 'c': L.append(('c', e[1])); continue
                L.append(('d', e[1], e[2], (p, k))); k += 1
            lines.append(L)
        out.append((p, lines))
    return out

def raw_line(L):
    s = ''
    for e in L:
        if e[0] == 'c': s += e[1]
        else: s += e[1] + ('?' if e[2] else '')
    return s

# ---------- run ----------
val = open('validation_v1.1.txt', 'w')
rawf = open('blind_rawformat_v1.1.txt', 'w'); tokf = open('blind_tokenised_A_v1.1.txt', 'w')
for f in (rawf, tokf):
    f.write('# NAP-CMP-24 blind figures (BLIND_N1 v1.0) written in our raw notation for one decode: [a|b] = first option + "?", d[?] = d + "?", x[?] = x.\n# Pages in OUR first transcription\'s page order; a blind-only page is written under its own header [Rnnnn-Pn-blindonly ...]. Braces kept as clear marks. No key used.\n')
priv_dec = open(os.path.join(PRIV, 'blind_decode_INTERNAL_v1.1.txt'), 'w')
priv_dec.write('# INTERNAL: decode of the blind transcription, ONE pass, frozen keys, no emendation. Do not file before the target is finished.\n')
flags = {}
LED = {}
for ln in open(nap.W + '/../ledger_per_letter_v1.0.tsv', encoding='utf-8'):
    x = ln.rstrip('\n').split('\t')
    if len(x) > 8 and x[4] == 'yes': LED[x[0]] = (x[2], x[5], x[9], x[10])
rows = []; extra_rows = []
for rec in nap.ORDER:
    sysn, key, raw, decp, tx, role = nap.REC[rec]
    oe = ours_events(rec); order = [p for p, _ in oe]
    be_all = blind_events(rec, order)
    hasfig = lambda lines: any(e[0] == 'd' for L in lines for e in L)
    be = [(p, l) for p, l in be_all if p in order and hasfig(l)]
    be_extra = [(p, l) for p, l in be_all if p not in order and hasfig(l)]
    for p, lines in be:
        rawf.write('[%s | blind | %s]\n' % (rec, p)); rawf.write('\n'.join(raw_line(L) for L in lines) + '\n')
    res = {}
    if sysn == 'A':
        d = decoder(rec); keyv = d.key; s01 = 'S2_01' in decp; v11 = 'any' if 'S2_04' in decp else ('74150' if 'v1.1' in os.path.basename(decp) else False)
        # --- blind through the frozen pipeline: tok.tok -> decoder parse/words
        blines = []
        for p, lines in be: blines.append('[%s | blind | %s]' % (rec, p)); blines += [raw_line(L) for L in lines]
        tl, odd = TOK.tok(blines)
        tokf.write('\n'.join(tl) + '\n')
        tp = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'napcmp24_%s.txt' % rec)
        open(tp, 'w').write('\n'.join(tl) + '\n')
        off = [[c for c in w[1]] for h, u in d.parse(tp) for w in d.words(u) if w[0] == 'w']
        os.remove(tp)
        # --- my indexed mirror, checked against it
        # tok carries across headers too (headers do not reset carry); mirror that: one stream of lines, headers emitted as no tokens
        flat_lines = []
        for p, lines in be: flat_lines += lines
        rows_b = tok_idx(flat_lines)
        tl_mine = [tok_string(r) for r in rows_b]
        tl_off = [x for x in tl if not x.startswith('[')]
        val.write('%s blind tok mirror == tok.py: %s\n' % (rec, tl_mine == tl_off))
        # page boundaries: the blind tokenised file has a header per page; the decoder closes words at a header
        rows_bp = []; kk = 0
        for p, lines in be:
            if rows_bp: rows_bp.append(None)
            rows_bp += rows_b[kk:kk + len(lines)]; kk += len(lines)
        Wb = words_idx(units_idx(rows_bp, v11), s01)
        val.write('%s blind words mirror == decoder words: %s (%d words)\n' % (rec, [[c[1] for c in w] for w in Wb] == [[c[1] for c in w] for w in off], len(Wb)))
        # --- ours: frozen tokenised file through the decoder (figure of record pipeline), and the indexed mirror from our raw
        offo = [[c for c in w[1]] for h, u in d.parse(tx) if h[1:].split()[0] == rec for w in d.words(u) if w[0] == 'w']
        rows_o = tok_idx([L for p, lines in oe for L in lines])
        # our page boundaries close words only where our source starts the page with a header line ('#P2' comment lines do not)
        hdr = (raw is None) or sum(1 for l in open(raw, encoding='utf-8') if l.startswith('[')) > 1
        rows_op = []; kk = 0
        for p, lines in oe:
            if rows_op and hdr: rows_op.append(None)
            rows_op += rows_o[kk:kk + len(lines)]; kk += len(lines)
        Wo = words_idx(units_idx(rows_op, v11), s01)
        val.write('%s ours words mirror (from figures) == decoder words on frozen file: %s\n' % (rec, [[c[1] for c in w] for w in Wo] == [[c[1] for c in w] for w in offo]))
        def metr(words, dd):
            n = sum(len(w) for w in words); k = sum(1 for w in words for c in w if c[1] in keyv)
            vw = sum(len(w) for w in words if all(c[1] in keyv for c in w) and invocab(dd(w)))
            return n, k, vw
        dd = lambda w: d.dec([c[:3] for c in w])
        mo = metr(offo, lambda w: d.dec(w)); mb = metr(off, lambda w: d.dec(w))
        # flags per figure: does the word holding it read?
        for side, Ww in (('o', Wo), ('b', Wb)):
            for w in Ww:
                rd = all(c[1] in keyv for c in w) and invocab(dd(w))
                for c in w:
                    for ix in c[3]: flags[(rec, side, ix)] = rd
        priv_dec.write('[%s | blind decode | key %s]\n' % (rec, key))
        priv_dec.write(' '.join(d.dec(w) for w in off) + '\n\n')
    else:
        d = decoder(rec); keyv = d.key; marks = d.marks
        import common2
        offo = [[g for g, v in w if '!' not in g] for w in d.units(rec, skip_damaged=False)]
        # ours mirror from figures (page = section; digits() keeps digits only, x dropped)
        Wo = []
        for p, lines in oe:
            if rec == 'R8093' and p == 'P2':  # gutter page: per line, as common2.words_of
                for L in lines: Wo += bc_parse_idx([(e[1], e[3]) for e in L if e[0] == 'd' and e[1].isdigit()])
                continue
            seq = [(e[1], e[3]) for L in lines for e in L if e[0] == 'd' and e[1].isdigit()]
            Wo += bc_parse_idx(seq)
        val.write('%s ours BC mirror == decoder units: %s\n' % (rec, [[g for g, ix in w if '!' not in g] for w in Wo if [g for g, ix in w if '!' not in g]] == [w for w in offo if w]))
        Wb = []
        for p, lines in be:
            if rec == 'R8093' and p == 'P2':  # gutter page: per line on the blind side too (method v1.1 s.2.3)
                mine = []; offl = []
                for L in lines:
                    sq = [(e[1], e[3]) for e in L if e[0] == 'd' and e[1].isdigit()]
                    mine += bc_parse_idx(sq); offl += common2.parse(''.join(x for x, _ in sq))
                val.write('%s %s blind BC mirror (per line) == common2.parse: %s\n' % (rec, p, [[g for g, ix in w] for w in mine] == offl))
                Wb += mine; continue
            seq = [(e[1], e[3]) for L in lines for e in L if e[0] == 'd' and e[1].isdigit()]
            rawf_seq = ''.join(s for s, _ in seq)
            off = common2.parse(rawf_seq)
            mine = bc_parse_idx(seq)
            val.write('%s %s blind BC mirror == common2.parse: %s\n' % (rec, p, [[g for g, ix in w] for w in mine] == off))
            Wb += mine
        def metr(words):
            ws = [[g for g, ix in w if '!' not in g] for w in words]; ws = [w for w in ws if w]
            n = sum(len(w) for w in ws); k = sum(1 for w in ws for g in w if g in keyv)
            vw = sum(len(w) for w in ws if all(g in keyv for g in w) and invocab(''.join(keyv[g] for g in w)))
            return n, k, vw
        mo = metr(Wo); mb = metr(Wb)
        for side, Ww in (('o', Wo), ('b', Wb)):
            for w in Ww:
                g = [x for x, ix in w if '!' not in x]
                rd = bool(g) and all(x in keyv for x in g) and invocab(''.join(keyv[x] for x in g))
                for x, ix in w:
                    for i in ix: flags[(rec, side, i)] = rd
        priv_dec.write('[%s | blind decode | key %s]\n' % (rec, key))
        priv_dec.write(' '.join(''.join((keyv.get(g) if '!' not in g else marks.get(g, '')) or '<' + g + '>' for g, ix in w) for w in Wb) + '\n\n')
    if be_extra:  # blind-only pages (method v1.1 s.6): same single pass, own line, no ours
        assert sysn == 'A'
        for p, lines in be_extra:
            xl = ['[%s-%s-blindonly | blind only | %s]' % (rec, p, p)] + [raw_line(L) for L in lines]
            rawf.write(xl[0] + '\n' + '\n'.join(xl[1:]) + '\n')
            txl, _ = TOK.tok(xl); tokf.write('\n'.join(txl) + '\n')
            tp = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'napcmp24_%s_%s.txt' % (rec, p)); open(tp, 'w').write('\n'.join(txl) + '\n')
            offx = [[c for c in w[1]] for h, u in d.parse(tp) for w in d.words(u) if w[0] == 'w']; os.remove(tp)
            mx = metr(offx, lambda w: d.dec(w))
            priv_dec.write('[%s-%s-blindonly | blind decode | key %s]\n' % (rec, p, key)); priv_dec.write(' '.join(d.dec(w) for w in offx) + '\n\n')
            extra_rows.append(['%s-%s-blindonly' % (rec, p), role, key, 'none (page not in our first transcription)', '-', '-', '-',
                               mx[0], '%.1f' % (100.0 * mx[1] / mx[0]), '%.1f' % (100.0 * mx[2] / mx[0]), '-', '-', '-', '-', '%d/%d' % (mx[1], mx[0]), '%d/%d' % (mx[2], mx[0])])
    led = LED.get(rec)
    ok_units = (led is None) or int(led[1]) == mo[0]
    val.write('%s ours units %d vs ledger %s: %s\n' % (rec, mo[0], led[1] if led else '(training, no ledger row)', 'MATCH' if led and ok_units else ('n/a' if not led else 'MISMATCH')))
    rows.append([rec, role, key, led[2] if led else 'training: no figure (circular)',
                 mo[0], '%.1f' % (100.0 * mo[1] / mo[0]), '%.1f' % (100.0 * mo[2] / mo[0]),
                 mb[0], '%.1f' % (100.0 * mb[1] / mb[0]), '%.1f' % (100.0 * mb[2] / mb[0]),
                 '%+.1f' % (100.0 * mb[1] / mb[0] - 100.0 * mo[1] / mo[0]), '%+.1f' % (100.0 * mb[2] / mb[0] - 100.0 * mo[2] / mo[0]),
                 '%d/%d' % (mo[1], mo[0]), '%d/%d' % (mo[2], mo[0]), '%d/%d' % (mb[1], mb[0]), '%d/%d' % (mb[2], mb[0])])
with open('read_figures_v1.1.tsv', 'w') as f:
    f.write('# NAP-CMP-24 step 3 v1.1: read figures. first_pass_S = our figure of record (per-unit S, hand-judged; ledger_per_letter_v1.0.tsv).\n')
    f.write('# in_key = groups in the frozen key / groups; vocab_word = groups in words wholly in key and in the it-nunziature + it-renaissance vocabulary / groups. Same code on both sides. One decode, no emendation.\n')
    f.write('\t'.join(['record', 'role', 'key', 'first_pass_S_of_record', 'ours_groups', 'ours_in_key_pct', 'ours_vocab_word_pct', 'blind_groups', 'blind_in_key_pct', 'blind_vocab_word_pct', 'delta_in_key', 'delta_vocab_word', 'ours_in_key', 'ours_vocab', 'blind_in_key', 'blind_vocab']) + '\n')
    for r in rows + extra_rows: f.write('\t'.join(map(str, r)) + '\n')
    f.write('# AI-checked; no person has checked this by hand.\n')
json.dump({'%s|%s|%s|%d' % (r, s, ix[0], ix[1]): v for (r, s, ix), v in flags.items()}, open(os.path.join(PRIV, 'word_reads_flags_v1.1.json'), 'w'))
val.close(); priv_dec.close()
print(open('validation_v1.1.txt').read())
print(open('read_figures_v1.1.tsv').read())
