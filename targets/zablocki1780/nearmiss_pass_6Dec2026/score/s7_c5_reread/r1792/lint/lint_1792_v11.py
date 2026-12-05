# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
"""Lint for the 1792 readings, v1.1 4Dec2026. Written AFTER the readings were returned (DEVIATIONS item 19).
Same rules as lint_1792.py v1.0 (frozen, SHA-256 8a749813...), whose functions it imports unchanged. Changes:
  1. Alignment over the whole piece, not line by line. The reading lines (mapped by LINEMAP, in copy order) and the
     decoder groups of all copy lines are each joined into one stream, so a word the reader wrote whole on the line
     where it starts may take groups from the next line. A word the reader split as 'xx-' / '-yy' is joined back.
  2. The banned-form scan covers the reading lines only (not the AI-work header, notes or the English translation,
     which v1.0 also scanned). '(x)' is matched only with no space inside, as the decoder prints T values
     ('(tout_à_fait)'); a decoder punctuation pair '( ... )' with words between is not a T value.
  3. Forward search over (word, group) states instead of recursion. On failure it names the furthest word reached.
  3a. A token with no letter, digit or bracket (a decoder '(' or ')', a lone '-') is punctuation, not a word.
  4. --fix OUT.md: the mechanical correction the prereg allows ("corrections after lint may only add marks"). While
     the piece does not align, the word at the furthest point reached is turned into a hole by writing it '[?word]'
     (letters unchanged; both halves of a split word), and the search is run again. Every correction is logged.
     It stops after 80 corrections or when the stuck word is already marked.

    python -I lint_1792_v11.py LINT_V10.py KEY.tsv CIPHER_No<n>.txt READING.md LINEMAP.tsv [--fix OUT.md]
Exit 0 if clean (after corrections, with --fix), 1 if not."""
import sys, re, importlib.util

spec = importlib.util.spec_from_file_location('l10', sys.argv[1]); L = importlib.util.module_from_spec(spec)
_a = sys.argv; sys.argv = ['x']; spec.loader.exec_module(L); sys.argv = _a
keyf, copyf, readf, mapf = sys.argv[2:6]
fixout = sys.argv[sys.argv.index('--fix') + 1] if '--fix' in sys.argv else None
STRIP = '.,;:!?«»—¶"\''
BAN = [((r'(?<![\w\[])\([^)\s]*\)'), '(x)') if name == '(x)' else (pat, name) for pat, name in L.BANNED]

lmap = {}
for l in open(mapf, encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        a, b = l.rstrip('\n').split('\t')[:2]; lmap[a] = b
key = L.load_key(keyf); st = L.stream(key, copyf)
groups = [g for k in st for g in st[k]]
n = len(groups)
flines = open(readf, encoding='utf-8').read().split('\n')


def reading_lines(fl):
    """(file line index, label, body) for each reading line, first occurrence of each mapped label; comments blanked."""
    text = '\n'.join(fl)
    # blank HTML comments but keep line structure
    text = re.sub(r'<!--.*?-->', lambda m: re.sub(r'[^\n]', ' ', m.group(0)), text, flags=re.S)
    out, seen = [], set()
    for idx, l in enumerate(text.split('\n')):
        t = l.split(None, 1)
        if not t: continue
        lab = lmap.get(t[0], t[0])
        if lab not in st or lab in seen: continue
        seen.add(lab)
        start = l.index(t[0]) + len(t[0])
        out.append((idx, t[0], l, start))
    return out, seen


def tokens(fl):
    """words with their spans: list of (word, [(file line, start, end) ...], label)."""
    rl, seen = reading_lines(fl)
    toks = []
    for idx, lab, l, start in rl:
        body = re.sub(r'\{[^}]*\}', lambda m: ' ' * len(m.group(0)), l[start:])
        for m in re.finditer(r'\S+', body):
            w = m.group(0); a = m.start() + start; b = m.end() + start
            core = w.strip(STRIP)
            if not core or (not re.search(r'\w', core) and '[' not in core): continue   # bare punctuation, e.g. a decoder '('
            off = w.index(core); a2 = a + off; toks.append([core, [(idx, a2, a2 + len(core))], lab])
    j = []
    for t in toks:
        if j and j[-1][0].endswith('-') and t[0].startswith('-'):
            j[-1] = [j[-1][0][:-1] + t[0][1:], j[-1][1] + t[1], j[-1][2]]
        else:
            j.append(t)
    return j, rl, seen


def search(words):
    m = len(words); marked = ['[' in w and ']' in w for w in words]; nw = [L.norm(w) for w in words]
    reach = {(0, 0)}; stack = [(0, 0)]; best = 0
    while stack:
        i, j = stack.pop(); best = max(best, i)
        if i == m:
            if all(g[0] == 'M' for g in groups[j:]): return True, m
            continue
        nxt = []
        if j < n and groups[j][0] == 'M': nxt.append((i, j + 1))
        if marked[i]:
            nxt += [(i + 1, j + k) for k in range(1, L.MAXG + 1) if j + k <= n]
        else:
            for i2 in range(i + 1, min(m, i + 4) + 1):
                if any(marked[x] for x in range(i, i2)): break
                target = ''.join(nw[i:i2]); acc = ''
                for k in range(j, n):
                    g = groups[k]
                    if g[0] != 'SP': break
                    acc += L.norm(g[1])
                    if len(acc) > len(target): break
                    if acc == target: nxt.append((i2, k + 1))
        for s in nxt:
            if s not in reach: reach.add(s); stack.append(s)
    return False, best


print('# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person. lint_1792_v11.py v1.1')
print('# reading %s; copy %s; key %s' % (readf, copyf, keyf))
toks, rl, seen = tokens(flines)
scan = '\n'.join(l[start:] for idx, lab, l, start in rl)
scan = re.sub(r'<!--.*?-->', ' ', scan, flags=re.S)
banned = [(name, mt.group(0)) for pat, name in BAN for mt in re.finditer(pat, scan)]
missing = [k for k in st if k not in seen and any(g[0] != 'M' for g in st[k])]
ok, best = search([t[0] for t in toks])
print('words %d (split words joined); groups %d (punctuation %d); N3 groups %d' %
      (len(toks), n, sum(1 for g in groups if g[0] == 'M'), sum(1 for g in groups if g[0] == 'N3')))
print('first-pass alignment: %s' % ('whole piece aligns' if ok else 'FAILS at word %d of %d, line %s: %s' % (
    best, len(toks), toks[best][2] if best < len(toks) else '(end)', ' '.join(t[0] for t in toks[best:best + 8]))))
print('missing lines: %d %s' % (len(missing), ' '.join(missing)))
print('banned forms: %d %s' % (len(banned), ' '.join('%s:%s' % b for b in banned[:50])))
fixes = []
if fixout and not ok:
    fl = list(flines)
    for it in range(80):
        toks, rl, seen = tokens(fl)
        ok, best = search([t[0] for t in toks])
        if ok or best >= len(toks): break
        w, spans, lab = toks[best]
        if '[' in w and ']' in w:
            print('stuck at an already marked word %r on %s; stopping' % (w, lab)); break
        for idx, a, b in sorted(spans, reverse=True):
            piece = fl[idx][a:b]; lead = '-' if piece.startswith('-') else ''; trail = '-' if piece.endswith('-') and len(piece) > 1 else ''
            core = piece[len(lead):len(piece) - len(trail)] if trail else piece[len(lead):]
            fl[idx] = fl[idx][:a] + lead + '[?' + core + ']' + trail + fl[idx][b:]
        fixes.append((lab, w))
    toks, rl, seen = tokens(fl)
    ok, best = search([t[0] for t in toks])
    open(fixout, 'w', encoding='utf-8', newline='\n').write('\n'.join(fl))
    print('corrections (word -> [?word], letters unchanged): %d' % len(fixes))
    for lab, w in fixes: print('  %s\t%s' % (lab, w))
    print('after corrections: %s' % ('whole piece aligns' if ok else 'still FAILS at word %d, line %s: %s' % (
        best, toks[best][2] if best < len(toks) else '(end)', ' '.join(t[0] for t in toks[best:best + 8]))))
clean = ok and not banned and not missing
print('LINT CLEAN' if clean else 'LINT FAILS')
sys.exit(0 if clean else 1)
