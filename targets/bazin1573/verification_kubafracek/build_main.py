"""Build the main files of pp. 191-198 (25 Dec 2026) from the corrected text of pp. 191-194 and the older main files.

Input: ../main_files_before_2026-12-25/ (tttzqw's transcription, key and reading, unchanged), corrected_transcription_p191_194.txt,
key_proposal_v2.tsv, pairs.tsv, heldout_pairs.tsv, extra_lines_p193_198.txt, reading_p191_194.txt.
Output in the target folder: key_bazin1573.tsv, pp191_198_transcription.txt, pp191_198_cipher_tokens.txt, pp191_198_decryption.md,
pp189_190_decryption.md, pp191_198_reading.md, validation.tsv; here: main_labels.tsv, main_doubtful_signs.tsv.

Labels. A shape keeps an old G code when it is the shape most often found under that code, that code is the one the shape most often
had, and the value is the same (// keeps G02, now c). Every other shape gets a new code from G52 on. So G01-G51 mean on pp. 195-198
what they meant before, and on pp. 191-194 each code is one shape.
Lines. A line the older file lacks is put after its neighbour with an 'a' (p192.18a), so that every older line number stays valid.
Run: python -I -B build_main.py            (add --check to compare with the files on disk and write nothing)"""
import collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent; T = H.parent; O = T / 'main_files_before_2026-12-25'
text = lambda p: p.read_text(encoding='utf-8')
rows = lambda f: [l.split('\t') for l in text(H / f).splitlines()[1:]]
OUT = {}
# ---- labels
prop = {r[0]: r for r in rows('key_proposal_v2.tsv')}
VAL = {s: {'null': '', 's or z': 's'}.get(r[2], r[2].split(' (')[0]) for s, r in prop.items()}
corr = [l.split('\t') for l in text(H / 'corrected_transcription_p191_194.txt').splitlines()[1:]]
base = lambda t: t.replace('^', '').rstrip('?')
seen = collections.Counter(base(t) for i, m, r in corr for t in re.sub(r'\|[^|]*\|', ' ', r).split())
for x in ('', 'X', '~', 'i'): seen.pop(x, None)               # i: two places on p. 191, no value found, written ?
met = collections.defaultdict(collections.Counter)
for f in ('pairs.tsv', 'heldout_pairs.tsv'):
    for a in rows(f):
        if a[1] != 'none' and a[5].startswith('G') and a[4] not in ('-', '~', 'X', '?'): met[base(a[4])][a[5]] += 1
old_rows = [l.split('\t') for l in text(O / 'key_bazin1573.tsv').splitlines() if l.startswith('G')]
OLD = {r[0]: r[1] for r in old_rows}
usual = {s: max(c, key=lambda g: (c[g], g)) for s, c in met.items()}
under = collections.defaultdict(collections.Counter)
for s, c in met.items():
    for g, n in c.items(): under[g][s] += n
CODE = {}
for s in seen:
    g = usual.get(s)
    if g and max(under[g], key=lambda x: (under[g][x], x)) == s and (OLD[g] == VAL[s] or s == '//'): CODE[s] = g
n = 52
for s in sorted((s for s in seen if s not in CODE), key=lambda s: (VAL[s], -seen[s], s)): CODE[s] = f'G{n}'; n += 1
assert n <= 100 and len(set(CODE.values())) == len(CODE)
fitted = lambda s: prop[s][3] == 'yes'
def basis(s):
    if s == '//': return 'print 1867 (was null; the c was seen in the decode, settled with the print open)'
    if s in ('lam', 'wb'): return 'print 1867 (s or z, undecided)'
    if s == '8': return 'ciphertext, tested (g at the 2 places tested: 8 and 8b not always distinct)'
    if s == 'sq': return 'older key; print 1867 (the new ciphertext run gave n)'
    if fitted(s): return 'print 1867'
    return 'ciphertext' + ('' if prop[s][5] == '-' else ', tested')
back = {g: s for s, g in CODE.items()}
key = ['# Jean Bazin cipher key (Cracow, 15 September 1573; BnF Cinq cents de Colbert 338, pp. 189-198)',
 '# G01..G51: key and codes by tttzqw (with Gemini 4 Carbon); G01, G03..G50 match frozen verification/key_v1.tsv; G51 separates plain closed circle o (= f) from horned sigma G34 (= p).',
 '# Changed 25 Dec 2026 (KubaFracek, with Claude): G02 // is c, not a null. New codes G52 on: shapes of pp. 191-194 that stood under a code of another shape or value.',
 '# On pp. 191-194 every code is one shape. On pp. 189-190 and 195-198 G01..G51 are the older labels, some of which cover two shapes (NOTES.md); G16 there mostly stands at a printed ss.',
 '# Two letters in the value column = one sign for both. Older key: main_files_before_2026-12-25/.',
 '# Last column, what the value rests on for pp. 191-194. ciphertext = found on pp. 191-192 from the older key and a French letter model, fixed before the print was opened;',
 '#   tested = the shape was also met in the held-out test on pp. 193-194; print 1867 = FITTED with the printed text open, no test speaks for it.',
 '# code\tvalue\tshape\tcategory\tbasis on pp. 191-194']
for r in old_rows:
    g = r[0]; s = back.get(g)
    if g == 'G02': r = [g, 'c', '//', 'letter']
    key.append('\t'.join(r + [basis(s) if s else 'not used there; older key']))
for s in sorted((s for s in CODE if CODE[s] > 'G51'), key=CODE.get):
    key.append('\t'.join([CODE[s], VAL[s], s, 'letter', basis(s)]))
OUT[T / 'key_bazin1573.tsv'] = '\n'.join(key) + '\n'
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in key if l.startswith('G')}
OUT[H / 'main_labels.tsv'] = 'own shape (signlist_v2.txt)\tcode in the main files\tvalue\tfitted with the 1867 print open\tsigns on pp. 191-194\tcodes this shape had in the older transcription\n' + ''.join(
    f"{s}\t{CODE[s]}\t{VAL[s] or 'null'}\t{'yes' if fitted(s) and s != '8' else 'no'}\t{seen[s]}\t{' '.join(f'{g}:{c}' for g, c in met[s].most_common(6)) or '-'}\n" for s in sorted(CODE, key=CODE.get))
# ---- transcription
CLEAR = ('endroict', 'a Vous', 'ce qui concerne', 'grandeur et')
def words(p):
    if p.startswith(CLEAR): return ['{' + p + '}']
    return [{'Cur': '<cur>', 'januier': '<Januier>', 'J': '<J...>', 'word': '<...>'}.get(w, f'<{w}>') for w in p.split()]
doubt = []; new = {}; order = []; last = None; kinds = collections.Counter()
for i, m, r in corr:
    if m == 'none': m = last + 'a'
    else: last = m
    o = []
    for part in re.split(r'(\|[^|]*\|)', r):
        if part.startswith('|'): o += ['{' + part.strip('|') + '}'] if '.c' in i else words(part.strip('|')); continue
        for t in part.split():
            b = base(t); k = ''
            if t == '~': c, k = '?', 'fold: the line runs into the binding, signs may be lost'
            elif b == 'i': c, k = '?', 'clear sign, shape i: value open'
            elif b in ('', 'X'): c, k = '?', 'blot, deleted or unread sign'
            else: c, k = CODE[b], 'doubtful sign' if t.endswith('?') else 'written above the line' if '^' in t else ''
            o.append(c); kinds[k[:5]] += 1
            if k: doubt.append((m, i, len([x for x in o if x[0] != '{']), c, t, k))
    new[m] = ' '.join(o); order.append(m)
old = [l.split(' ', 1) for l in text(O / 'pp191_198_transcription.txt').splitlines() if re.match(r'p19\d\.', l)]
first = lambda m: next((x + ' ' for x in [dict(old).get(m, '')] for x in re.findall(r'^\{[^}]*\}', x)), '')
for m in ('p191.10', 'p192.01'): new[m] = first(m) + new[m]          # clear words that open a line of signs
want = {m for m, _ in old if m < 'p195'}
assert want <= set(order) and len(order) == len(set(order)), (want - set(order))
extra = dict(l.split(' ', 1) for l in text(H / 'extra_lines_p193_198.txt').splitlines() if l.startswith('p'))
ADD = {'p195.08': 'p195.i09', 'p198.11': 'p198.i12'}; lines = [(m, new[m]) for m in order]; wrong = []
for m, r in old:
    if m < 'p195': continue
    lines.append((m, r))
    if m in ADD:
        o = []
        for part in re.split(r'(\|[^|]*\|)', extra[ADD[m]]):
            if part.startswith('|'): o += words(part.strip('|')); continue
            for t in part.split():
                if t == '~': o.append('?'); continue
                g = usual[base(t)]; o.append(g); v = 'c' if g == 'G02' else OLD[g]
                if v.replace('null', '') != VAL[base(t)]: wrong.append(f'{m}a {t}={VAL[base(t)]} as {g}={v}')
        lines.append((m + 'a', ' '.join(o)))
head = f'''# BnF Cinq cents de Colbert 338, pp. 191-198 (Gallica ark:/12148/btv1b10033937d, views f112r-f116l)
# Jean Bazin to King-Elect Henri d'Anjou (King of Poland), Cracow, 15 September 1573
# Clear French spans in {{...}}; clear-script cover/null words inside cipher in <...>; cipher signs in G01..G{n - 1}; unreadable sign as ?
# pp. 191-194: corrected text of 24 Dec 2026 (KubaFracek, with Claude), put here on 25 Dec 2026; one code for each shape (G52 on are new).
#   Ten lines the first transcription lacks are added with an 'a' after the line before them (p192.18a). A ? at the end of a line is mostly the
#   fold of the binding, where signs may be lost; doubtful signs are listed in verification_kubafracek/main_doubtful_signs.tsv.
# pp. 195-198: NOT READ AGAIN. First transcription by tttzqw (with Gemini 4 Carbon) with the OLD LABELS, some of which cover two shapes; unchanged
#   but for two added lines, p195.08a and p198.11a, written with the old label each shape mostly had, so some of their signs decode wrongly.
# The whole first transcription, pp. 191-198, is kept in main_files_before_2026-12-25/. Order of the text: pp. 191, 192, 195, 196, 193, 194, 197, 198.
'''
trans = head + '\n' + ''.join(f'{m} {r}\n' for m, r in lines)
OUT[T / 'pp191_198_transcription.txt'] = trans
OUT[H / 'main_doubtful_signs.tsv'] = 'line\tline on the page\tplace among the signs and cover words\tcode\town sign\twhat\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in doubt)
# ---- tokens, decryptions, validation (same rules as verify_bazin1573.py)
TOK = re.compile(r'\{[^}]*\}|<[^>]+>|G\d{2}|\?')
def toks(src): return [(l.split(' ', 1)[0], TOK.findall(l.split(' ', 1)[1])) for l in src.splitlines() if l.strip() and l[0] != '#']
def dec(title, src):
    o = [f'# {title}', '', 'Unedited symbol-by-symbol mechanical substitution of the transcription against `key_bazin1573.tsv`.',
         'Null slashes (`G01`) appear as `·`, clear-script cover/null words stand in `<...>`,', 'blotted/unreadable signs stand as `?`, and clear French spans stand in `⟨...⟩`.', '']
    for m, ts in toks(src): o.append(f'- `{m}` ' + ' '.join('⟨' + t[1:-1] + '⟩' if t[0] == '{' else t if t[0] in '<?' else KEY[t] or '·' for t in ts))
    return '\n'.join(o) + '\n'
OUT[T / 'pp191_198_decryption.md'] = dec("Mechanical Decryption: Jean Bazin to Henri d'Anjou (`pp. 191–198`, 15 September 1573)", trans)
t1 = text(T / 'pp189_190_transcription.txt')
OUT[T / 'pp189_190_decryption.md'] = dec("Mechanical Decryption: Jean Bazin to Catherine de' Medici (`pp. 189–190`, 15 September 1573)", t1)
ct = [' '.join(t for t in ts if t[0] != '{') for _, ts in toks(trans)]
OUT[T / 'pp191_198_cipher_tokens.txt'] = '# Cipher-only tokens extracted from pp191_198_transcription.txt (clear {...} spans excluded)\n' + ''.join(c + '\n' for c in ct if c)
hdr = [l for l in text(O / 'validation.tsv').splitlines() if l.startswith('#')]
OUT[T / 'validation.tsv'] = ''.join(l + '\n' for l in hdr) + ''.join(
    f"{t}\t{'?' if t[0] in '<?' else KEY[t] or '-'}\n" for src in (t1, trans) for _, ts in toks(src) for t in ts if t[0] != '{')
# ---- reading: pp. 191-194 from reading_p191_194.txt, pp. 195-198 as before
COV = {'may': 'Vostre', 'maie': 'Vostre', 'maia': 'Vostre', 'Januier': 'Majesté', 'januier': 'Majesté', 'Juno': 'vous', 'Cur': "l'Empereur", 'atque': 'palatin'}
rd = dict(l.split(' ', 1) for l in text(H / 'reading_p191_194.txt').splitlines() if re.match(r'p\d', l))
def cover(m):
    p = m[1]
    if p.startswith(CLEAR): return '⟨' + p + '⟩'
    return ' '.join(f'[{w} = {COV[w]}]' if w in COV else '[?]' if w in ('word', 'J') else f'[?{w}]' for w in p.split())
def mark(w):                                           # a word with a slip, a doubtful sign or supplied letters is a hole
    if w[0] == '⟨' or w[:2] == '[?' or ' = ' in w: return w
    if '{' in w: return '[?' + re.sub(r'[^\w]', '', w) + ']'
    if '[~]' in w: w = w.replace('[~]', ''); tail = ' [?]'
    else: tail = ''
    if not w: return '[?]'
    if '*' in w or '[' in w: return '[' + re.sub(r'[*\[\]]', '', w) + ']' + tail
    return w + tail
para = {}
for p in ('191', '192', '193', '194'):
    s = ' '.join(rd[i] for i in rd if i[1:4] == p)
    s = s.replace('= ', '')                            # one word over two lines
    s = re.sub(r'<([^>]*)>', cover, s)
    parts = re.findall(r'\[[^\]]* = [^\]]*\]|\[\?[^\]]*\]|⟨[^⟩]*⟩|\S+', s)
    para[p] = ' '.join(mark(w) for w in parts)
oldrd = text(O / 'pp191_198_reading.md')
op = dict(re.findall(r'^(\[p\. 19\d\]) (.*)$', oldrd, re.M))
lead = lambda p: ' '.join(re.match(r'((?:⟨[^⟩]*⟩\s*)*)', op[f'[p. {p}]'])[1].split())
rhead = '''# Partial Reading: Jean Bazin to Henri d'Anjou (`pp. 191–198`, 15 September 1573)

Conventions: Clear French spans in the original manuscript are enclosed in `⟨...⟩` (`clear_markup: "⟨⟩"`).
Two parts of unlike quality stand here; the whole keeps `state: "decoded, not read"`.

Pp. 191–194 (changed 25 Dec 2026; KubaFracek, with Claude) are the reading of the corrected transcription. It follows the signs letter for
letter (`verification_kubafracek/check_reading.py`); v/u, i/j, accents, apostrophes and word division are editorial and were made with the
edition of 1867 known (Noailles, t. III, pp. 475–484), so this is no first reading. A word without brackets has every letter from a sure sign.
Brackets are holes: `[word]` = probable (a writer's slip, a doubtful sign, or letters supplied at the fold), `[?abc]` = letters read but not the
word, `[?]` = lost or unread, `[may = Vostre]` = cover word with its value from the print, `[?Coram]` = cover word without a value.

Pp. 195–198 are as before, NOT READ AGAIN: old labels, `//` still passed over as a null, the lines p195.08a and p198.11a not included, every
clear-script cover word (`[?may]`, `[?Januier]`, ...), unreadable sign (`[?]`) and unsegmented letter run (`[?...]`) in hole brackets; Viterbi
segmentation over the French lexicon gives the word spacing for inspection, not a polished reading. The earlier text of pp. 191–194 is in
`main_files_before_2026-12-25/`. In the letter pp. 195–196 come before pp. 193–194.

## Reading

'''
OUT[T / 'pp191_198_reading.md'] = rhead + '\n\n'.join(f'[p. {p}] ' + (lead(p) + ' ' if lead(p) and p in ('191', '192') else '') + para[p] for p in para) \
    + '\n\n' + oldrd[oldrd.index('[p. 195]'):]
# ---- translation: pp. 191-194 from translation_p191_194.txt; pp. 195-198 as before, raw strings taken again from the new decryption
def slices(src, key):                                   # (page, line) -> [(token, letters)]; clear words are a barrier |
    d = collections.defaultdict(list)
    for m, ts in toks(src): d[m[:7]] += [(t, '|' if t[0] == '{' else t if t[0] in '<?' else key[t].replace('null', '')) for t in ts]
    return d
S0, S1 = slices(text(O / 'pp191_198_transcription.txt'), {g: '' if g in ('G01', 'G02') else v for g, v in OLD.items()}), slices(trans, KEY)
def fresh(p, lo, hi, frag, start):
    ks = [f'p{p}.{k:02d}' for k in range(lo, hi + 1) if f'p{p}.{k:02d}' in S0]
    a = [(k, x, t, v) for k in ks for x, (t, v) in enumerate(S0[k])]; s = ''.join(v for *_, v in a)
    at = s.find(frag, start); assert at >= 0, (p, lo, frag)
    pos = 0; use = []
    for k, x, t, v in a:
        if v and pos < at + len(frag) and pos + len(v) > at: use.append((k, x))
        pos += len(v)
    o = ''
    for k in ks:
        for x, (t, v) in enumerate(S1[k][:len(S0[k])]):
            assert t == S0[k][x][0]
            if use[0] <= (k, x) <= use[-1]: o += v
    return o, at + len(frag)
def clause(m):
    b = m[0]; r = re.match(r'`p(19\d)\.(\d\d)(?:–(\d\d))?`', b); lo = int(r[2]); hi = int(r[3] or lo); cut = b.split('->', 1); q = cut[0]; pos = 0; o = []
    for part in re.split(r'(\+\s*clear\s*`⟨[^`]*⟩`|`[^`]+`)', q[r.end():]):
        if part[:1] == '`': f, pos = fresh(r[1], lo, hi, part[1:-1], pos); part = '`' + f + '`'
        o.append(part)
    return '->'.join([q[:r.end()] + ''.join(o)] + cut[1:])
tr = text(O / 'pp191_198_translation.md'); tail = tr[tr.index('## `[p. 195]`'):]
tail = re.sub(r'`p19\d\.\d\d(?:–\d\d)?`\s+raw:[^);]*', clause, tail)
body = [l for l in text(H / 'translation_p191_194.txt').splitlines() if l[:1] != '#']
mine = re.split(r'^\[p\. (19[1-4])\] ', '\n'.join(body).strip(), flags=re.M)
heads = {'191': "Imperial practices, the diets, the dispatches to Great and Little Poland", '192': 'The diets of Great and Little Poland, religion, Danzig',
         '193': 'Lithuania and Little Poland, the Infanta, the coronation', '194': 'The articles, the passage through Germany, money, foreign princes'}
OUT[T / 'pp191_198_translation.md'] = f"""# Translation of pp. 191–194, and Clear Passages & Summary of Decoded Cipher Sections of pp. 195–198 (15 September 1573)

Note: two parts of unlike quality stand here; the letter (`Colbert338_pp191_198`) keeps `state: "decoded, not read"`.

**Pp. 191–194** (changed 25 Dec 2026; KubaFracek, with Claude) are translated in full from the corrected reading. The French was printed in 1867 (Noailles, *Henri de Valois et la Pologne en 1572*, t. III, pp. 475–484) and was known when the words were divided, so this is not a first reading. `[...]` = lost at the fold or not read; `[word?]` and `[word]` = probable, or supplied after the sense of the print; `<...>` = cover word without a known meaning. "Your Majesty" and "you" mostly stand for cover words.

**Pp. 195–198** are NOT READ AGAIN. The text below is the earlier one: **clear French passages** (`p196.30–46`, `p198.12–21`) are translated **verbatim** in plain roman, while the **cipher sections** (`[Summary of decoded cipher clauses, ...]`) give **editorial clause summaries** paired with **exact null-stripped mechanical letter strings (`raw: ...`) from `pp191_198_decryption.md`**, so that every transcription slip or supplied letter in the editorial French (`-> *...*`) is visible. Only the strings were taken again from the new decryption, where `//` is *c*. Cover words with a value from the print (`[?may] [?Januier]` = Your Majesty, `[?docetur]` = the king of Denmark, and others) are in `print_check/cover_words.tsv`. In the letter these pages come before p. 193. The earlier text of pp. 191–194 is in `main_files_before_2026-12-25/`.

---

{mine[0].strip()}

""" + ''.join(f'## `[p. {mine[k]}]` {heads[mine[k]]}\n\n{mine[k + 1].strip()}\n\n' for k in range(1, len(mine), 2)) + tail
# ---- write or compare
bad = 0
for p, s in OUT.items():
    if '--check' in sys.argv:
        if not p.exists() or p.read_bytes().replace(b'\r\n', b'\n') != s.encode('utf-8'): bad += 1; print('differs:', p.name)
    else: p.write_text(s, encoding='utf-8', newline='\n')
al = [(m, t) for m, ts in toks(trans) for t in ts if t[0] != '{']; ol = [t for _, ts in toks(text(O / 'pp191_198_transcription.txt')) for t in ts if t[0] != '{']
def tell(name, L): print(f"{name}: {len(L)} tokens, {len(set(L))} different, {sum(t[0] == 'G' for t in L)} signs, {L.count('?')} '?', {sum(t[0] == '<' for t in L)} cover or null words")
print(len(CODE), 'shapes on pp. 191-194:', sum(g < 'G52' for g in CODE.values()), 'keep an old code,', n - 52, f'new codes G52-G{n - 1};', len(lines), 'lines')
tell('older file, pp. 191-198', ol); tell('main file, pp. 191-198', [t for _, t in al])
for a, z, q in (('p191', 'p195', 'pp. 191-194'), ('p195', 'p199', 'pp. 195-198')):
    tell('  older, ' + q, [t for m, ts in toks(text(O / 'pp191_198_transcription.txt')) if a <= m < z for t in ts if t[0] != '{']); tell('  main,  ' + q, [t for m, t in al if a <= m < z])
print("'?' and doubts on pp. 191-194:", dict(collections.Counter(d[5].split(':')[0].split(',')[0] for d in doubt)))
print('signs of the two added lines whose old label has another value:', len(wrong), '|', '; '.join(wrong))
if '--check' in sys.argv: print('files as built' if not bad else f'{bad} files differ'); sys.exit(bool(bad))
