# For each number of class D in ../key.tsv (a value read in a decipherment of the time): every place it stands in the five
# deciphered letters, read off their alignments; whether the decipherment's word agrees with the value where the number stands
# alone; and a check of every row that settled-key.tsv cites for it. A citation T@N names the alignment of letter T (4 = No 4,
# 7 = No 7, J = 30 July 1807, A = Stuttgart A, B = Stuttgart B) and its row whose first group has index N (the first column).
# Writes d-values.tsv. Claude Code (Claude Opus 5.5) for Team CIARA, 25 Dec 2026. Standard library only: python d_values.py
import os, re, unicodedata
H = os.path.dirname(os.path.abspath(__file__))
FILES = {'4': 'no4-alignment.tsv', '7': 'no7-alignment.tsv', 'J': 'no1807-alignment.tsv',
         'A': 'no-stuttgart-A-alignment.tsv', 'B': 'no-stuttgart-B-alignment.tsv'}
# The evidence in settled-key.tsv was cut twice by the working scripts (each rows list at 120 characters, then the whole at 160
# for class D and 120 for the other classes), so its last citation can lose digits (J@4 for J@42) or all of them (A@ for A@96).
# A last citation that misses is matched on the digits left. The lists were made of the rows where the number stands alone
# marked s or l, and ../key.tsv counts rows from them ('rows 4@193 4@372 7@110 +2' = 5), so a cut list gives a count too low.
rows, order, places, sl = {}, {}, {}, {}
for t, f in FILES.items():
    order[t] = []
    for l in open(os.path.join(H, f), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        i, nums, word, mark = l.rstrip('\n').split('\t')
        ns = [int(x.rstrip('-?')) for x in nums.split()]
        rows[(t, int(i))] = (ns, word, mark); order[t].append(int(i))
        for n in dict.fromkeys(ns): places.setdefault(n, []).append((t, int(i)))
        if len(ns) == 1 and mark in ('s', 'l'): sl.setdefault(ns[0], []).append((t, int(i)))

def lab(t, i): return f"{t}@{'' if i is None else i}"

def counted(e):   # the rows ../key.tsv counts for a number: those it shows plus the '+N'; None if it gives no such list
    m = re.search(r'rows ((?:[47JAB]@\d+ ?)+)(?:\+(\d+))?$', e)
    return len(m.group(1).split()) + int(m.group(2) or 0) if m else None

def show(p):
    ns, word, mark = rows[p]
    return f"{p[0]}@{p[1]} {' '.join(map(str, ns))} '{word}' {mark}"

def bare(w):   # the decipherment's word in a row, without the alignment's notes in brackets
    return re.sub(r'\s*[(\[].*$', '', w).strip()

def fold(w, accents):
    w = w.casefold()
    return w if accents else ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')

def agrees(value, word):
    alts = [a.strip() for a in value.split('/')]
    return any(fold(bare(word), k) == fold(a, k) for a in alts for k in (True, False))

def cited(n, t, i, e, last):
    """What the cited row T@N holds, for number n with evidence e (last = the citation ends the evidence)."""
    if (t, i) in rows and n in rows[(t, i)][0]: return 'holds it', None
    if last:   # cut short: the full index begins with the digits left (none at all after a bare 'A@')
        named = {int(x) for x in re.findall(rf'\b{t}@(\d+)', e)}
        full = [j for j in order[t] if str(j).startswith('' if i is None else str(i)) and j not in named and n in rows[(t, j)][0]]
        if full: return 'cut short', ' or '.join(f'{t}@{j}' for j in full)
    if (t, i) in rows:
        k = order[t].index(i)
        if any(n in rows[(t, j)][0] for j in order[t][max(0, k - 3):k + 4]): return 'next to it', None
        if all(re.search(rf'\b{m}\b', e) for m in rows[(t, i)][0]):
            return 'cited for its own numbers', ' '.join(map(str, rows[(t, i)][0]))
    return 'does not hold it', None

key = [l.rstrip('\n').split('\t') for l in open(os.path.join(H, '..', 'key.tsv'), encoding='utf-8')]
D = [(int(r[0]), r[1]) for r in key if len(r) > 2 and r[2] == 'D']
kev = {int(r[0]): r[3] for r in key if r[0].isdigit() and len(r) > 3}
counts = [(int(r[0]), r[1], counted(r[3]), len(sl.get(int(r[0]), []))) for r in key if r[0].isdigit() and len(r) > 3 and counted(r[3]) is not None]
ev = {}
for l in open(os.path.join(H, 'settled-key.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    r = l.rstrip('\n').split('\t'); ev[int(r[0])] = r[3]

out, tally, notes = [], {}, []
alone, inside, nowhere, all_agree, some_agree, none_agree, g_only = 0, [], [], 0, [], [], []
for n, value in D:
    e = ev.get(n, '')
    found = sorted([(m.start(), m.group(1), int(m.group(2)) if m.group(2) else None) for m in re.finditer(r'\b([47JAB])@(\d+|$)', e)]
                   + [(m.start(), 'J', int(m.group(1))) for m in re.finditer(r'30 July? 1807 @(\d+)', e)])
    last = {}   # each row once, in the order first cited; a row is 'last' if it is the final citation
    for k, (_, t, i) in enumerate(found): last[(t, i)] = last.get((t, i), False) or k == len(found) - 1
    cites = [(t, i, z) for (t, i), z in last.items()]
    checks = []
    for t, i, last in cites:
        s, what = cited(n, t, i, e, last)
        tally[s] = tally.get(s, 0) + 1
        checks.append(f'{lab(t, i)} {s}' + (f' ({what})' if what else ''))
        if s != 'holds it' and s != 'next to it': notes.append(f'{n} {value}: {lab(t, i)} {s}' + (f' ({what})' if what else ''))
    ps = places.get(n, [])
    text = [p for p in ps if rows[p][2] != 'X']
    lone = [p for p in text if len(rows[p][0]) == 1]
    ok = [p for p in lone if agrees(value, rows[p][1])]
    if lone:
        alone += 1
        if len(ok) == len(lone): all_agree += 1
        elif ok: some_agree.append(f'{n} {value}')
        else: none_agree.append(f'{n} {value} (' + '; '.join(show(p) for p in lone) + ')')
    elif text: inside.append(f'{n} {value}')
    else: nowhere.append(f'{n} {value}')
    if text and all(rows[p][2] == 'g' for p in text): g_only.append(f'{n} {value}')
    c = counted(kev.get(n, ''))
    out.append(f"{n}\t{value}\t{len(text)}\t{len(lone)}\t{len(ok)}\t{len(sl.get(n, []))}\t{'' if c is None else c}\t"
               + '; '.join(show(p) for p in ps) + '\t' + '; '.join(checks) + f'\t{e}')

with open(os.path.join(H, 'd-values.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write("# The numbers of class D in ../key.tsv, each with every place it stands in the five deciphered letters (written by d_values.py).\n")
    f.write("# A place is letter@index of the row's first group (4 = No 4, 7 = No 7, J = 30 July 1807, A = Stuttgart A, B = Stuttgart B),\n")
    f.write("# then the row's numbers, the decipherment's word there and the row's mark (s, l, g; X = not text; see the alignment headers).\n")
    f.write("# text rows = rows not marked X that hold the number; alone = those where it is the only number; agree = those of them whose\n")
    f.write("# word is the value in ../key.tsv (or one of its forms split by '/'), capitals and accents set aside. s or l = the rows where it\n")
    f.write("# stands alone marked s or l, which is what the evidence lists were made of; key.tsv rows = the rows ../key.tsv counts (those\n")
    f.write("# it shows plus the '+N'), empty where it gives no such list. Fewer there than under s or l: the list in settled-key.tsv was cut\n")
    f.write("# short (105, 174, 381, 660, 1179), or a row was corrected after the key was settled (226: J@62, 25 Dec). See README.md.\n")
    f.write("# cited rows = the rows named in the evidence, and what each holds; evidence = settled-key.tsv, column 4, as written there.\n")
    f.write('number\tvalue (key.tsv)\ttext rows\talone\tagree\ts or l\tkey.tsv rows\tevery place in the five letters\tcited rows\tevidence (settled-key.tsv)\n')
    f.write('\n'.join(out) + '\n')

print(f'{len(D)} numbers of class D. {alone} stand alone in at least one row of text, {len(inside)} only inside rows of two or more '
      f'numbers, {len(nowhere)} in no row of text' + (': ' + ', '.join(nowhere) if nowhere else '') + '.')
print(f'Where a number stands alone, the decipherment\'s word is its value in every such row for {all_agree}, in some rows only for '
      f'{len(some_agree)}, in none for {len(none_agree)}.')
for x in none_agree: print('   no row agrees:', x)
print(f'Only inside rows of two or more numbers ({len(inside)}): ' + ', '.join(inside))
print(f'Only in rows marked g ({len(g_only)}): ' + ', '.join(g_only))
print('Rows cited in settled-key.tsv: ' + ', '.join(f'{v} {k}' for k, v in sorted(tally.items(), key=lambda x: -x[1])) + '.')
for x in notes: print('  ', x)
fewer = [x for x in counts if x[2] < x[3]]; more = [x for x in counts if x[2] > x[3]]
print(f"key.tsv counts rows for {len(counts)} numbers (the rows it shows plus '+N'). Against the rows where the number stands alone "
      f"marked s or l, that count is the same for {len(counts) - len(fewer) - len(more)}, lower for {len(fewer)} "
      f"({sum(b - a for _, _, a, b in fewer)} rows in all), higher for {len(more)}.")
for n, v, a, b in sorted(fewer, key=lambda x: x[2] - x[3]): print(f'   {n} {v}: {a} counted, {b} rows')
for n, v, a, b in more: print(f'   {n} {v}: {a} counted, {b} rows (higher)')
