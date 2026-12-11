# paulmyer_convert.py v1 (5 Dec 2026). Combined Paulmyer file (combine.py output, TEMPLATE format) -> input for the frozen
# decoder paulmyer_bare/frozen/decode.py (sha256 f7d7b0f4...513c): lines 'LINEID|text', cipher runs in <...>, tokens split by '.'.
# Usage: python3 -I paulmyer_convert.py COMBINED.txt KEY_v7.tsv OUTDIR
#   writes OUTDIR/paulmyer_<letter>.txt (one per letter, each letter scored on its own) and OUTDIR/CONVERT_LOG.txt.
# Rules (mechanical, no judgement):
#   - label mapping per SCORING_PLAN.md: S01 ct, S02 LL, S03 B, S04 X, S05 PSI, S06 BET, S07 MT, S08 QX, S09 LAM, S10 T, S11 Y,
#     S12 G, S13 Q, S14 TH, S15 HSH, S16 U4, S17 HB, S18 PF, S19 DB, S20 FF, S21 PM, S22 E8;
#   - cipher tokens: digit strings (numbers kept as written), S-labels (mapped), {sign:...} (-> SIGN, not a key token),
#     HOLE (-> '_', not a key token; decode.py prints it as [_], i.e. unknown);
#   - a cipher run = a maximal sequence of consecutive cipher tokens on one line; each run becomes one <a.b.c> group;
#   - everything else (clear words, '[clear line]') is copied as clear text; HOLE-TEXT (a hole where every vote was plain text)
#     is written '_' in the clear text; '<', '>' and '|' are removed from clear text so they cannot open or close a run;
#   - LINEID = <page name without .jpg>.<line label>, e.g. 01_144R.L03;
#   - stops if the key sha256 is not the frozen one, or if '_' or 'SIGN' are key tokens.
import sys, os, re, hashlib

KEY_SHA = 'c44f5b560898538d299c4afe6e74c57f72b9c64a6a269a502ca6b0b79033fdea'
LABELS = ['ct', 'LL', 'B', 'X', 'PSI', 'BET', 'MT', 'QX', 'LAM', 'T', 'Y', 'G', 'Q', 'TH', 'HSH', 'U4', 'HB', 'PF', 'DB', 'FF', 'PM', 'E8']
SMAP = {'S%02d' % (i + 1): k for i, k in enumerate(LABELS)}
HOLE_TOKEN, SIGN_TOKEN = '_', 'SIGN'
LETTERS = [  # (output name, pages) per SCORING_PLAN.md / PACKET_MANIFEST.txt
    ('1664-04-18', ['01_144R.jpg']),
    ('leaf150R', ['02_150R.jpg']),
    ('1664-05-23', ['03_154L.jpg']),
    ('1664-06-26', ['04_162L.jpg', '05_162R.jpg']),
    ('1665-03-31', ['06_189R.jpg', '07_190L.jpg']),
    ('1665-04-14', ['08_191.jpg', '09_192L.jpg', '10_192R.jpg']),
    ('1665-09-15', ['11_195.jpg']),
]

def tokenize(text):  # same grouping as combine.py: {...} and [...] are one token each
    out, i, n = [], 0, len(text)
    while i < n:
        if text[i].isspace():
            i += 1; continue
        if text[i] in '{[':
            j = text.find('}' if text[i] == '{' else ']', i + 1)
            j = n - 1 if j < 0 else j
            k = j + 1
            while k < n and not text[k].isspace():
                k += 1
            out.append(text[i:k]); i = k
        else:
            j = i
            while j < n and not text[j].isspace():
                j += 1
            out.append(text[i:j]); i = j
    return out

def cipher_form(t):
    if t == 'HOLE':
        return HOLE_TOKEN
    if re.fullmatch(r'\d+', t):
        return t
    if re.fullmatch(r'S\d\d', t):
        if t not in SMAP:
            sys.exit('STOP: label outside S01-S22: ' + t)
        return SMAP[t]
    if t.startswith('{sign:'):
        return SIGN_TOKEN
    return None

def main():
    comb, keyf, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    if hashlib.sha256(open(keyf, 'rb').read()).hexdigest() != KEY_SHA:
        sys.exit('STOP: key sha256 is not the frozen key v7')
    keytoks = {l.split('\t')[0] for l in open(keyf, encoding='utf8') if not l.startswith('#') and l.strip()}
    for t in (HOLE_TOKEN, SIGN_TOKEN):
        if t in keytoks:
            sys.exit('STOP: placeholder %r is a key token' % t)
    os.makedirs(outdir, exist_ok=True)
    pages, page = {}, None
    for line in open(comb, encoding='utf-8'):
        line = line.rstrip('\n')
        m = re.match(r'===\s*PAGE\s+(\S+)\s*===', line)
        if m:
            page = m.group(1); pages.setdefault(page, []); continue
        if page is None:
            continue
        m = re.match(r'(L\d+[a-z]*)\b ?(.*)$', line)
        if m:
            pages[page].append((m.group(1), tokenize(m.group(2))))
    known = {p for _, ps in LETTERS for p in ps}
    extra = sorted(set(pages) - known)
    if extra:
        sys.exit('STOP: pages not in the letter map: ' + ', '.join(extra))
    log = ['CONVERT_LOG paulmyer_convert.py v1', 'combined: %s sha256 %s' % (os.path.basename(comb), hashlib.sha256(open(comb, 'rb').read()).hexdigest()),
           'key: sha256 %s (frozen v7)' % KEY_SHA,
           'letter\tlines\tcipher_runs\tcipher_tokens\tholes_in_runs\tsign_tokens\tlabels_mapped\tnumbers\tclear_tokens\tholes_text\tfile\tsha256']
    for name, pgs in LETTERS:
        rows = ['# paulmyer_%s: combined consensus (2-of-N), converted by paulmyer_convert.py v1 for frozen decode.py; pages %s' % (name, ' '.join(pgs))]
        c = dict(lines=0, runs=0, ctok=0, holes=0, signs=0, labels=0, nums=0, clear=0, htext=0)
        for pg in pgs:
            for lab, toks in pages.get(pg, []):
                parts, run = [], []
                def flush():
                    if run:
                        parts.append('<' + '.'.join(run) + '>'); c['runs'] += 1; run.clear()
                for t in toks:
                    cf = cipher_form(t)
                    if cf is not None:
                        run.append(cf); c['ctok'] += 1
                        if cf == HOLE_TOKEN: c['holes'] += 1
                        elif cf == SIGN_TOKEN: c['signs'] += 1
                        elif re.fullmatch(r'\d+', cf): c['nums'] += 1
                        else: c['labels'] += 1
                    else:
                        flush()
                        if t == 'HOLE-TEXT':
                            parts.append('_'); c['htext'] += 1
                        else:
                            parts.append(re.sub(r'[<>|]', '', t)); c['clear'] += 1
                flush()
                rows.append('%s.%s|%s' % (pg[:-4] if pg.endswith('.jpg') else pg, lab, ' '.join(parts)))
                c['lines'] += 1
        assert c['ctok'] == c['holes'] + c['signs'] + c['labels'] + c['nums']
        fn = os.path.join(outdir, 'paulmyer_%s.txt' % name)
        open(fn, 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
        log.append('%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%s' % (name, c['lines'], c['runs'], c['ctok'], c['holes'], c['signs'], c['labels'],
                   c['nums'], c['clear'], c['htext'], os.path.basename(fn), hashlib.sha256(open(fn, 'rb').read()).hexdigest()))
    open(os.path.join(outdir, 'CONVERT_LOG.txt'), 'w', encoding='utf-8').write('\n'.join(log) + '\n')
    print('\n'.join(log))

if __name__ == '__main__':
    main()
