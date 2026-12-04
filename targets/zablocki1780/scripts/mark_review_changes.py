"""mark_review_changes.py TARGET_DIR MARKS_TSV [--write]

Marks, in readings/No<piece>.fr.md, the reading words and dropped groups that the independent reading review of
4 Dec 2026 found the v6.3 decryption does not give (README Conventions, 16 Nov 2026: every letter or word the key
does not give is marked, and marked letters are holes).

MARKS_TSV columns: piece, kind, ref, token, word, how
  kind D (disputed word): token is the reading token that holds the word (punctuation included), word the letters
         disputed; how is E:<ending> (ending supplied: the ending is put in square brackets, ordre[s]) or O (any other
         change: the word becomes [?word]).
  kind G (dropped group): ref is line/position of the decrypted group, token is code=value; the group is put back
         as [?<code digits> <value>] after the reading word the preceding group maps to.
Entries are in decryption order. Each D entry is placed on the occurrence of its token, after the previous entry,
nearest to where a letter alignment of the decryption with the reading (difflib, accents and case ignored) puts its
first group. Without --write it prints what it would do. Only the "## Reading" section is changed. A reading that
already carries the review-marks note is skipped, so the script runs once on the readings as filed before the marks.
"""
import sys, re, csv, difflib, unicodedata, os
from collections import defaultdict

HEADER_NOTE = ('<!-- Review marks (4 Dec 2026): after the independent reading review of 4 Dec 2026, every letter or word that '
               'the v6.3 decryption does not give is marked here, as README Conventions (16 Nov 2026) requires: a supplied '
               'ending stands in square brackets (`ordre[s]`), any other change, cut or T-based word becomes `[?word]`, and '
               'a decrypted group the reading had left out is put back as `[?code value]`. Each counts as a hole. The marks '
               'are listed in `readings/REVIEW_MARKS_4Dec2026.tsv` and applied by `scripts/mark_review_changes.py`. '
               '(A comment, so that docs/_check_reading.py does not score this note as reading text.) -->')


def norm_ch(c):
    c = unicodedata.normalize('NFD', c.lower())[0]
    return {'j': 'i', 'u': 'v', 'ł': 'l'}.get(c, c)

def letters(s):
    return [(i, norm_ch(c)) for i, c in enumerate(s) if c.isalpha()]

def parse_decryption(path):
    groups = []   # (ref, text)
    for line in open(path, encoding='utf8'):
        if line.startswith('#') or not line.strip(): continue
        parts = line.split()
        lab = parts[0]
        for k, tok in enumerate(parts[1:], 1):
            groups.append((f'{lab}/{k}', tok))
    return groups

def group_letters(tok):
    if re.fullmatch(r'\[\??\^?\d+\w*\]', tok): return ''
    t = tok.replace('_', ' ')
    return ''.join(norm_ch(c) for c in t if c.isalpha())

def main():
    tdir, marks = sys.argv[1], sys.argv[2]
    write = '--write' in sys.argv
    rows = [r for r in csv.reader(open(marks, encoding='utf8'), delimiter='\t') if r and not r[0].startswith('#')]
    by_piece = defaultdict(list)
    for r in rows: by_piece[r[0]].append(r)
    cited = {}
    for line in open(os.path.join(tdir, 'decryptions', 'V6_3_CITED.tsv'), encoding='utf8'):
        if line.startswith('#') or line.startswith('no\t'): continue
        no, p = line.rstrip('\n').split('\t'); cited[no] = p
    log = []
    for piece, ents in by_piece.items():
        rpath = os.path.join(tdir, 'readings', f'No{piece}.fr.md')
        text = open(rpath, encoding='utf8').read()
        m = re.search(r'^## Reading[ \t]*\n', text, re.M)
        start = m.end(); nxt = re.search(r'^## ', text[start:], re.M)
        end = start + nxt.start() if nxt else len(text)
        body = text[start:end]
        if HEADER_NOTE in text[:m.start()]:
            log.append(f'{piece}\tSKIPPED\talready marked (review-marks note present); the marks apply to the readings as filed before 4 Dec 2026')
            continue
        # alignment decryption -> reading body
        groups = parse_decryption(os.path.join(tdir, cited[piece]))
        dec, owner = [], []
        for gi, (ref, tok) in enumerate(groups):
            for c in group_letters(tok): dec.append(c); owner.append(gi)
        rl = letters(body)
        sm = difflib.SequenceMatcher(None, ''.join(dec), ''.join(c for _, c in rl), autojunk=False)
        g2r = {}
        for a, b, n in sm.get_matching_blocks():
            for k in range(n):
                gi = owner[a + k]
                g2r.setdefault(gi, [rl[b + k][0], rl[b + k][0]])
                g2r[gi][1] = rl[b + k][0]
        refidx = {ref: gi for gi, (ref, _) in enumerate(groups)}
        def est(ref, last=False):
            gi = refidx.get(ref)
            if gi is None: return None
            for d in range(0, 40):
                for g in (gi - d, gi + d):
                    if g in g2r: return g2r[g][1 if last else 0]
            return None
        # token occurrences (outside square brackets)
        tokpos = [(mm.start(), mm.group(0)) for mm in re.finditer(r'\S+', body)]
        depth, d = [0] * (len(body) + 1), 0
        for k, ch in enumerate(body):
            depth[k] = d
            if ch == '[': d += 1
            elif ch == ']': d = max(0, d - 1)
        inside = lambda p: depth[p] > 0
        edits = []   # (pos, old, new)
        prev = -1; used = {}
        i = 0
        while i < len(ents):
            e = ents[i]
            kind, ref, token = e[1], e[2], e[3]
            if kind == 'D':
                same = [e]
                while i + 1 < len(ents) and ents[i + 1][1] == 'D' and ents[i + 1][2] == ref and ents[i + 1][3] == token:
                    i += 1; same.append(ents[i])
                es = est(ref)
                cands = [p for p, t in tokpos if t == token and p > prev and p not in used]
                if not cands:
                    log.append(f'{piece}\tNOT FOUND\t{ref}\t{token}'); i += 1; continue
                pos = min(cands, key=lambda p: abs(p - es)) if es is not None else cands[0]
                if inside(pos):
                    used[pos] = 1; prev = pos
                    for s_ in same: log.append(f'{piece}\tALREADY A HOLE\t{ref}\t{token}\t{s_[4]}\t(inside an existing [..] mark; not changed)')
                    i += 1; continue
                new = token; off = 0
                for s in same:
                    word, how = s[4], s[5]
                    k = new.find(word, off)
                    if k < 0: log.append(f'{piece}\tWORD NOT IN TOKEN\t{ref}\t{token}\t{word}'); continue
                    if how.startswith('E:'):
                        L = len(how[2:])
                        stem, tail = word[:-L], word[-L:]
                        if ''.join(norm_ch(c) for c in tail) != ''.join(norm_ch(c) for c in how[2:]):
                            rep = f'[?{word}]'; log.append(f'{piece}\tENDING MISMATCH->[?]\t{ref}\t{word}\t{how}')
                        else:
                            rep = f'{stem}[{tail}]'
                    else:
                        rep = f'[?{word}]'
                    new = new[:k] + rep + new[k + len(word):]; off = k + len(rep)
                used[pos] = 1; prev = pos
                edits.append((pos, token, new))
                log.append(f'{piece}\tD\t{ref}\t{token}\t->\t{new}\t(est {es}, at {pos})')
            else:
                code, val = token.split('=', 1)
                gi = refidx.get(ref)
                # end of the reading word that the nearest preceding mapped group falls in
                p = None
                if gi is not None:
                    for g in range(gi - 1, max(-1, gi - 40), -1):
                        if g in g2r: p = g2r[g][1]; break
                if p is None:
                    log.append(f'{piece}\tG NO POSITION\t{ref}\t{token}'); i += 1; continue
                q = p
                while q < len(body) and not body[q].isspace(): q += 1
                ins = f' [?{re.sub(r"[^0-9]", "", code)} {val}]'   # code digits only: a letter suffix (3000_x) would count as a word
                edits.append((q, '', ins))
                log.append(f'{piece}\tG\t{ref}\t{token}\tinsert at {q} after "{body[max(0,q-25):q]}"')
            i += 1
        # apply from the end
        for k_, (pos, old, new) in sorted(enumerate(edits), key=lambda x: (-x[1][0], -x[0])):
            if old:
                assert body[pos:pos + len(old)] == old, (piece, pos, old)
                body = body[:pos] + new + body[pos + len(old):]
            else:
                body = body[:pos] + new + body[pos:]
        head = text[:m.start()]
        if HEADER_NOTE not in head:
            head = head.rstrip('\n') + '\n\n' + HEADER_NOTE + '\n\n'
        if write:
            open(rpath, 'w', encoding='utf8', newline='').write(head + text[m.start():start] + body + text[end:])
    print('\n'.join(log))

if __name__ == '__main__':
    main()
