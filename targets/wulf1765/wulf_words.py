"""Word-level reading of Wulf's cipher letter (Riksarkivet R0003632, images 00011-00013) against its clear copy
(images 00007-00010), by the read bar of README Conventions (19 Nov 2026: a word is read when the key gives it or the
plain text beside it does).

Run from the repository root:  python targets/wulf1765/wulf_words.py
Reads (unchanged contributor files, Viktor Kvant, PR #1610 / issue #1559):
  contributor_kvant/r29_2026-12-09/wulf_1764_line_alignment.tsv   86 cipher rows, 2,790 groups
  contributor_kvant/r29_2026-12-09/wulf_1764_clear_00007_00010.txt the clear copy
  contributor_kvant/nyckel_marocko_1765.tsv                        his key (from Wenström's glosses)
Writes (in targets/wulf1765/reading/):
  key_clearcopy.tsv     his key, with values corrected or filled from the clear copy (rule below)
  words.tsv             every word of the cipher letter: source, groups, key output, status
  reading.txt           the letter as the cipher has it, holes marked [?]
  decryption.txt        the extended key applied to the groups, row by row, unedited
  summary.json          the counts

Method. The cipher has no word division and its text is not word for word the clear copy: it writes out the title of
the Kanslipresident where the copy writes "Ed. Ex:ce", it has a salutation and a closing the copy leaves out, and it
spells out three sums the copy writes in figures. The cipher's own text is therefore set up as the clear copy with
the edits listed in EDITS below (each read off the key's output for that stretch). Words in ⟨ ⟩ are in the cipher only,
⟨?⟩ is a cipher word not read, «x» a sum the copy writes in figures. Then a banded edit alignment between the key's
output (an unvalued group is a wildcard taking 0-6 letters) and that text gives every word its groups.

  - copy word: read (the plain text beside it gives it), whatever the key's output.
  - cipher-only word: read only if the key's output for its groups is the word (letters folded: w=v, c=k=q, z=s, ä=e,
    å=a, ö=o, y=i=j, doubled letters single). Otherwise a hole. ⟨?⟩ is a hole.
  - a copy word with no group is not a cipher word (counted apart).

Key: his value is kept unless the clear copy gives another value (folded, doubled letters single) in at least 2
occurrences and in more than half of them; an unvalued code takes the copy's value on the same condition. Only groups under
copy words give evidence, so the cipher-only words are read with values found elsewhere in the letter, never from
themselves. Rounds until the key no longer changes (at most three).
"""
import csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

T = Path(__file__).resolve().parent
K = T / 'contributor_kvant'
OUT = T / 'reading'

FOLD = str.maketrans({'W': 'V', 'C': 'K', 'Q': 'K', 'Z': 'S', 'Ä': 'E', 'Å': 'A', 'Ö': 'O', 'Y': 'I', 'J': 'I', 'É': 'E'})
def fold(s):
    return s.upper().translate(FOLD)
def fold2(s):  # for word identity: doubled letters single
    return re.sub(r'(.)\1+', r'\1', fold(re.sub(r'[^A-Za-zÅÄÖåäöÉé0-9]', '', s)))

# ---- the cipher's text: the clear copy with these edits (first occurrence after the previous edit) ----
TITLE_GEN = '⟨Riksrådets Cantslipresidentens samt Riddarens och Commendeurens⟩'
TITLE = '⟨Riksrådet Cantslipresidenten samt Riddaren och Commendeuren⟩'
EDITS = [
    # salutation, not in the copy (11R rows 1-2)
    ('Till underdånödmiuk', '⟨Högwälborne Herr Grefwe Kongl. May:ts och Sweriges Rikes Råd⟩ ⟨?⟩ ⟨?⟩ ⟨?⟩ '
     '⟨Riddare och Commendeur af Kongl. May:ts Orden⟩ Till underdånödmiuk'),
    ('af Eders Excellences ankomne', 'af Eders ' + TITLE_GEN + ' ankomne'),
    ('till Herr Ambassad:eur baron', 'till Ambassad:eur ⟨Högwälborne⟩ Herr baron'),
    ('förtekningar på quantiteten', 'förtekningar ⟨uppå⟩ quantiteten'),
    ('Maroccanske Käysarens först påstådde', 'Maroccanske Käysarens ⟨note uppå dess⟩ först påstådde'),
    ('accorderade blifwit: enligit', 'accorderade blifwit: ⟨en dito uppå de wid fredsslutet⟩ ⟨?⟩ ⟨accorderade fredspresenterne⟩ enligit'),
    ('och min Specification', 'och min ⟨underdånödmiuka⟩ Specification'),
    ('wid fredsslutet oundwikeligen tillrustas måten: hos Ed. Ex:ce i all',
     'wid ⟨fredspresenternes aflefwererande⟩ oundwikeligen ⟨tilldelas⟩ måten: hos Ed. ' + TITLE + ' i all'),
    ('endast 5,200 Spanske', 'endast «femtusen twåhundra» Spanske'),
    ('ehuru Ed. Ex:ces nådgunstige', 'ehuru Ed. ' + TITLE_GEN + ' nådgunstige'),
    ('för 10,700 Pesos', 'för «tiotusen siuhundra» Pesos'),
    ('Witfoth insände räkningen', 'Witfoth insände ⟨?⟩ räkningen'),
    ('då Ed. Ex:ce i diupaste', 'då Ed. ' + TITLE + ' i diupaste'),
    ('bärgningen, samt de dertill och för', 'bärgningen, och de dertill samt för'),   # the cipher has och/samt swapped
    ('Saldo af 565', 'Saldo af «femhundra sextiofem»'),
    ('på en ort derest', 'på en ⟨?⟩ ort derest'),
    ('om Eders Excellences nådgunstige', 'om Eders ' + TITLE_GEN + ' nådgunstige'),
    ('genast erhålla det', 'genast ⟨bekomma⟩ det'),
    ('Withfots få remiss', 'Withfots ⟨?⟩ ⟨desamma⟩ remiss'),
    ('genom dess correspondenter i Gibraltar Eneane', 'genom dess i Gibraltar ⟨warande⟩ correspondenter Eneane'),
    ('hos Eder Excellence i all', 'hos Eder ' + TITLE + ' i all'),
    ('hos Ed. Ex:ce härigenom', 'hos Ed. ' + TITLE + ' härigenom'),
    ('med lika ödmiuk anhållan', 'med lika ⟨underdånödmiuk⟩ anhållan'),
    ('täcktes Ed. Ex:ce nådgunstigast', 'täcktes Ed. ' + TITLE + ' nådgunstigast'),
    # closing: the copy has "Ed. Ex:ces tit." (13L rows 13-17)
    ('framhärdar jag Ed. Ex:ces tit.', 'framhärdar jag ⟨med diupaste wördnad Högwälborne Herr Grefwens Kongl. May:ts och '
     'Sweriges Rikes Råds Cantslipresidentens samt Riddarens och Commendeurens underdånödmiukaste tienare⟩ ⟨?⟩'),
]
# Two abbreviations of the copy stand for the same word in the cipher: Ed. = Eder(s). They count as copy words.

def load():
    key = {}
    for r in csv.DictReader(open(K / 'nyckel_marocko_1765.tsv', encoding='utf-8'), delimiter='\t'):
        key[r['symbol']] = r['varde']
    rows = list(csv.DictReader(open(K / 'r29_2026-12-09/wulf_1764_line_alignment.tsv', encoding='utf-8'), delimiter='\t'))
    groups = []
    for r in rows:
        lab = r['file'].replace('.tsv', '') + ' row ' + r['row']
        for g in r['groups'].split():
            groups.append((lab, g))
    txt = open(K / 'r29_2026-12-09/wulf_1764_clear_00007_00010.txt', encoding='utf-8').read()
    body = ''
    for ln in txt.splitlines():
        s = ln.strip()
        if not s or s.startswith('===') or s == '[Blank]' or s.startswith('ank:') or s.startswith('-o ') or s == '2 /':
            continue
        s = s.replace('^', '')
        body = body[:-1] + s if body.endswith('=') else body + (' ' if body else '') + s
    return key, groups, body

# "Kongl. May:t" is one code (773) in the cipher: it is taken as one word here, in the copy and in the cipher's text.
def join_kongl(text):
    return re.sub(r'Kongl\. May:t', 'Kongl.May:t', text)

# Two misreadings of the contributor's transcription of the clear copy, corrected on the images (9 Dec 2026, round 31):
COPY_FIXES = [
    ('willkor: och een Specification', 'willkor: och min Specification'),     # 00008L line 8
    ('på någon wiss tid erhålla', 'på några åhrs tid erhålla'),             # 00010L line 2
    ('tanka af om', 'tanka om'),                                            # 00008R line 19: 'af' struck through (10 Dec 2026)
]

def apply_edits(body):
    for old, new in COPY_FIXES:
        if old not in body:
            raise SystemExit(f'copy fix not found: {old}')
        body = body.replace(old, new, 1)
    pos = 0
    for old, new in EDITS:
        i = body.find(old, pos)
        if i < 0:
            raise SystemExit(f'edit not found: {old}')
        body = body[:i] + new + body[i + len(old):]
        pos = i + len(new)
    return body

WORD = re.compile(r"⟨\?⟩|[A-Za-zÅÄÖåäöÉé0-9]+(?:[:.][A-Za-zåäö]+){0,2}")
def tokenize(text):
    """[(word, source)] with source copy / ins / num / hole."""
    out = []
    i = 0
    src = 'copy'
    while i < len(text):
        ch = text[i]
        if text.startswith('⟨?⟩', i):
            out.append(('[?]', 'hole')); i += 3; continue
        if ch == '⟨': src = 'ins'; i += 1; continue
        if ch == '⟩': src = 'copy'; i += 1; continue
        if ch == '«': src = 'num'; i += 1; continue
        if ch == '»': src = 'copy'; i += 1; continue
        m = WORD.match(text, i)
        if m:
            out.append((m.group(0), src)); i = m.end(); continue
        i += 1
    return out

def align(key, groups, words):
    letters, raw, spans = [], [], []
    for w, src in words:
        st = len(letters)
        if src != 'hole':
            lw = re.sub(r'[^A-Za-zÅÄÖåäöÉé0-9]', '', w)
            letters.extend(fold(lw)); raw.extend(lw.upper())
        spans.append((st, len(letters)))
    C, m = letters, len(letters)
    seq = []
    for gi, (lab, g) in enumerate(groups):
        v = key.get(g, '')
        if v:
            for ch in fold(v): seq.append((gi, ch))
        else:
            seq.append((gi, None))
    n = len(seq)
    INF = 1e18; band = 420; ratio = m / n
    def lo_hi(i):
        c = int(i * ratio); return max(0, c - band), min(m, c + band)
    lo, hi = lo_hi(0)
    dp = {j: float(j) for j in range(lo, hi + 1)}
    bps = [{j: ('D', j - 1) for j in dp}]
    for i in range(n):
        nxt, nb = {}, {}
        lo, hi = lo_hi(i + 1)
        gi, ch = seq[i]
        for j, val in dp.items():
            if ch is None:
                for k in range(0, 7):
                    jj = j + k
                    if jj > hi: break
                    if jj < lo: continue
                    c2 = val + (0.4 + 0.2 * k if k else 1.5)
                    if c2 < nxt.get(jj, INF): nxt[jj] = c2; nb[jj] = ('W', j)
            else:
                if lo <= j <= hi and val + 1 < nxt.get(j, INF): nxt[j] = val + 1; nb[j] = ('I', j)
                if j < m and lo <= j + 1 <= hi:
                    c2 = val + (0 if C[j] == ch else 1)
                    if c2 < nxt.get(j + 1, INF): nxt[j + 1] = c2; nb[j + 1] = ('M', j)
        for j in range(lo, hi + 1):
            if j - 1 in nxt and nxt[j - 1] + 1 < nxt.get(j, INF): nxt[j] = nxt[j - 1] + 1; nb[j] = ('D', j - 1)
        dp = nxt; bps.append(nb)
    assign = [None] * n; copy_of = [None] * m
    i, j = n, m
    while i > 0 or j > 0:
        if i == 0: j -= 1; continue
        b = bps[i][j]
        if b[0] == 'D': j = b[1]; continue
        if b[0] == 'I': assign[i - 1] = []; i -= 1; continue
        if b[0] == 'M': assign[i - 1] = [j - 1]; copy_of[j - 1] = i - 1; j = b[1]; i -= 1; continue
        pj = b[1]; assign[i - 1] = list(range(pj, j))
        for x in range(pj, j): copy_of[x] = i - 1
        j = pj; i -= 1
    return dict(C=C, raw=raw, spans=spans, seq=seq, assign=assign, copy_of=copy_of)

def word_groups(A, groups, words):
    """For every word: the groups aligned to its letters; unaligned groups between two words go to the nearer word
    (a hole takes the groups that fall between its neighbours)."""
    seq, assign, copy_of, spans = A['seq'], A['assign'], A['copy_of'], A['spans']
    m = len(A['C'])
    word_of = [None] * m
    for wi, (st, en) in enumerate(spans):
        for x in range(st, en): word_of[x] = wi
    gw = {}   # group -> word
    for c, a in enumerate(assign):
        if a:
            gw.setdefault(seq[c][0], word_of[a[0]])
    # groups with no aligned letter: give them to the hole between their neighbours if there is one, else the next word
    ng = len(groups)
    al = dict(gw)
    for gi in range(ng):
        if gi in al: continue
        p = gi - 1
        while p >= 0 and p not in al: p -= 1
        q = gi + 1
        while q < ng and q not in al: q += 1
        pw = al.get(p, -1); qw = al.get(q, len(words))
        holes = [wi for wi in range(pw + 1, qw) if words[wi][1] == 'hole']
        if holes:
            gw[gi] = holes[0]
        else:
            gw[gi] = ('between', pw, qw)
    return gw

def evidence(A, groups, words, gw):
    ev = defaultdict(Counter)
    seq, raw, spans = A['seq'], A['raw'], A['spans']
    # per word: its groups in order, and the copy letters; split the word's letters among its groups by the alignment
    byword = defaultdict(list)
    for gi, w in gw.items():
        if isinstance(w, int): byword[w].append(gi)
    for wi, gis in byword.items():
        if words[wi][1] not in ('copy', 'num'): continue
        gis.sort()
        st, en = spans[wi]
        # each group's aligned copy letters
        pos = {}
        for c, a in enumerate(A['assign']):
            if a and seq[c][0] in gis:
                for x in a:
                    if st <= x < en: pos.setdefault(seq[c][0], []).append(x)
        # unaligned letters of the word go to the group before them (or the first group)
        own = {g: set(pos.get(g, [])) for g in gis}
        cur = gis[0]
        for x in range(st, en):
            hit = [g for g in gis if x in own[g]]
            if hit: cur = hit[0]
            else: own[cur].add(x)
        for g in gis:
            if own[g]:
                ev[groups[g][1]][''.join(raw[x] for x in sorted(own[g]))] += 1
            else:
                ev[groups[g][1]][''] += 1
    return ev

def rekey(key0, ev):
    rows, key = [], {}
    for code in sorted(set(key0) | set(ev)):
        kv = key0.get(code, '')
        tot = sum(c for v, c in ev[code].items())
        folded = Counter()
        for v, c in ev[code].items(): folded[fold2(v)] += c
        top, tn = (folded.most_common(1)[0] if tot else ('', 0))
        topraw = max((v for v in ev[code] if fold2(v) == top), key=lambda v: ev[code][v]) if tot else ''
        if kv and tot and top != fold2(kv) and top and tn >= 2 and tn * 2 > tot:
            fin, src = topraw, 'corrected from clear copy'
        elif not kv and top and tn >= 2 and tn * 2 > tot:
            fin, src = topraw, 'filled from clear copy'
        elif kv:
            fin, src = kv, 'Kvant'
        else:
            fin, src = '', 'unvalued'
        key[code] = fin
        rows.append((code, kv, fin, src, tot, ', '.join(f'{v or "-"}:{c}' for v, c in ev[code].most_common(6))))
    return key, rows

def main():
    key0, groups, body = load()
    text = join_kongl(apply_edits(body))
    words = tokenize(text)
    key = dict(key0)
    for rnd in range(3):
        A = align(key, groups, words)
        gw = word_groups(A, groups, words)
        ev = evidence(A, groups, words, gw)
        newkey, krows = rekey(key0, ev)
        if newkey == key: break
        key = newkey
    A = align(key, groups, words)
    gw = word_groups(A, groups, words)
    OUT.mkdir(exist_ok=True)
    with open(OUT / 'key_clearcopy.tsv', 'w', encoding='utf-8', newline='') as f:
        f.write('# Viktor Kvant\'s key (nyckel_marocko_1765.tsv, from Wenström\'s glosses) with values corrected or filled from the\n'
                '# clear copy of Wulf\'s letter (00007-00010) by wulf_words.py; evidence = copy letters under each group, under copy words only.\n')
        f.write('code\tkvant\tfinal\tsource\tn_in_copy\tcopy_evidence\n')
        for r in krows:
            f.write('\t'.join(map(str, r)) + '\n')
    byword = defaultdict(list)
    between = defaultdict(list)
    for gi, w in gw.items():
        if isinstance(w, int): byword[w].append(gi)
        else: between[w].append(gi)
    seq = A['seq']
    rows = []
    cnt = Counter()
    for wi, (w, src) in enumerate(words):
        gis = sorted(byword.get(wi, []))
        ko = ''.join((key.get(groups[g][1]) or '·') for g in gis)
        if src == 'hole':
            st = 'hole'
        elif not gis:
            st = 'no groups'
        elif src in ('copy', 'num'):
            st = 'read (copy)' if fold2(ko) != fold2(w) else 'read (key)'
        else:
            # an alignment tie can hand a neighbour's first or last group to the word: the word is read if the key's
            # output equals it with or without that one boundary group
            outs = [ko]
            if len(gis) > 1:
                outs += [''.join((key.get(groups[g][1]) or '·') for g in gis[1:]),
                         ''.join((key.get(groups[g][1]) or '·') for g in gis[:-1])]
            st = 'read (key)' if any(fold2(o) == fold2(w) for o in outs) else 'hole'
        cnt[(src, st)] += 1
        rows.append((wi + 1, w, src, st, ' '.join(groups[g][1] for g in gis), ko, groups[gis[0]][0] if gis else ''))
    # groups that fell between two copy words (cipher letters with no word): report
    loose = sum(len(v) for v in between.values())
    with open(OUT / 'words.tsv', 'w', encoding='utf-8', newline='') as f:
        f.write('n\tword\tsource\tstatus\tgroups\tkey_output\tcipher_row\n')
        for r in rows:
            f.write('\t'.join(map(str, r)) + '\n')
    cipher_words = [r for r in rows if r[3] != 'no groups']
    holes = [r for r in cipher_words if r[3] == 'hole']
    by_key = [r for r in cipher_words if r[3] == 'read (key)']
    summ = {
        'cipher_groups': len(groups),
        'cipher_words': len(cipher_words),
        'read': len(cipher_words) - len(holes),
        'holes': len(holes),
        'read_share': round((len(cipher_words) - len(holes)) / len(cipher_words), 4),
        'read_by_key_exactly': len(by_key),
        'read_from_copy_where_key_differs': sum(1 for r in cipher_words if r[3] == 'read (copy)'),
        'cipher_only_words': sum(1 for r in cipher_words if r[2] in ('ins', 'hole')),
        'cipher_only_read_by_key': sum(1 for r in cipher_words if r[2] == 'ins' and r[3] == 'read (key)'),
        'copy_words_without_groups': [r[1] for r in rows if r[3] == 'no groups'],
        'groups_between_words': loose,
        'groups_between_words_by_code': dict(Counter(groups[g][1] for v in between.values() for g in v).most_common()),
        'key_values': Counter(r[3] for r in krows),
        'counts': {f'{a}/{b}': c for (a, b), c in sorted(cnt.items())},
    }
    json.dump(summ, open(OUT / 'summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # reading: the words, holes [?], cipher-only words given by the key plain; row breaks of the cipher kept as line breaks
    lines, cur, currow = [], [], None
    for r in rows:
        if r[3] == 'no groups':
            continue
        row = r[6] or currow
        if currow is not None and row != currow:
            lines.append(' '.join(cur)); cur = []
        currow = row
        cur.append('[?]' if r[3] == 'hole' else r[1].replace('Kongl.May', 'Kongl. May'))
    lines.append(' '.join(cur))
    hdr = ('# Peter Christian Wulf to the Kanslipresident, Salé, 21 April 1764 (Riksarkivet R0003632, images 00011-00013).\n'
           '# Reading: the words of the cipher letter. Words the clear copy (00007-00010) gives are read from it (README\n'
           '# Conventions, 19 Nov 2026), in its spelling; words in the cipher only (the title, salutation and closing the copy\n'
           '# abbreviates or leaves out) are read where the key gives them; [?] = a cipher word not read. One line per run of\n'
           '# words starting in the same cipher row. Made by wulf_words.py; per-word sources in words.tsv.\n')
    (OUT / 'reading.txt').write_text(hdr + '\n'.join(lines) + '\n', encoding='utf-8')
    # transcription: the groups, one cipher row per line (from the contributor's alignment file, overlaps removed by him)
    tl, currow, cur = [], None, []
    for lab, g in groups:
        if lab != currow and cur:
            tl.append(' '.join(cur)); cur = []
        currow = lab
        cur.append(g)
    tl.append(' '.join(cur))
    (OUT / 'transcription.txt').write_text('\n'.join(tl) + '\n', encoding='utf-8')
    # decryption: the extended key on the groups, row by row, unedited
    dl, currow, cur = [], None, []
    for lab, g in groups:
        if lab != currow and cur:
            dl.append(f'[{currow}] ' + ' '.join(cur)); cur = []
        currow = lab
        cur.append(key.get(g) or '?')
    dl.append(f'[{currow}] ' + ' '.join(cur))
    (OUT / 'decryption.txt').write_text(
        '# Decryption: key_clearcopy.tsv (column final) applied to the 2,790 groups of wulf_1764_line_alignment.tsv, group by\n'
        '# group, unedited; ? = no value. Made by wulf_words.py.\n' + '\n'.join(dl) + '\n', encoding='utf-8')
    print(json.dumps(summ, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    main()
