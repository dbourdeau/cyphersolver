"""Word counts for the letters of the Pisan envoys in Rome in key A (the joined key, key.tsv) and key B1 (key_B1.tsv):
  rome1495     the Rome letter of 22(?) November 1495, ff. 81-83 (P2, P3L, P3R, P4), key A
  leoli1495aug Borgondio Leoli's letter of August 1495, f. 250 (P9), key A
  rome1496     the letter of 1 March 1496, ff. 230r-231v: key B1, then key A from 'per piu cautela //' (f. 231r lower L01 group 4)
  P1           f. 80, Leoli and Griffi, Rome, end of January 1495: no period decipherment; decoded, not read
Run: python3 targets/pisa1495/count.py   (from the repository root, or from this folder). Run build_key.py first if a source
table in keys_source/ changes.
Writes words.tsv (every cipher word: signs, key output, clerk's gloss, status, read or not, why), decryption.txt (the keys
applied to the transcriptions, unedited), decryption_P1.txt and decryption_P1_context.txt, counts.json, and prints the
figures that NOTES.md and profile.json quote."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pisagloss as G
H = lambda f: os.path.join(HERE, f)
KA = G.read_key(H('key.tsv')); KB1 = G.read_key(H('key_B1.tsv'))
DOCS = ['rome1495', 'leoli1495aug', 'rome1496']
PAGES = [('rome1495', p, f'transcription_{p}.txt', KA, None) for p in ('P2', 'P3L', 'P3R', 'P4')] + \
        [('leoli1495aug', 'P9', 'transcription_P9.txt', KA, None),
         ('rome1496', 'f230r', 'transcription_f230r.txt', KB1, None), ('rome1496', 'f230v', 'transcription_f230v.txt', KB1, None),
         ('rome1496', 'f231r_up', 'transcription_f231r_upper.txt', KB1, None),
         ('rome1496', 'f231r_low', 'transcription_f231r_lower.txt', (KB1, KA), ('L01', 3)),
         ('rome1496', 'f231v', 'transcription_f231v.txt', KA, None)]
DEC_HEADER = ("# Key A (key.tsv) applied to transcription_P2, P3L, P3R, P4, P9 and f. 231r lower (from L01 group 4) and f. 231v; key B1\n"
              "# (key_B1.tsv) to ff. 230r-231r down to 'per piu cautela //'. Word by word, unedited (pisagloss.decode).\n"
              "# . = sign without a value or doubtful on the image; [<...>] = code word without a value; <...> = code word with a value.\n"
              "# The clerk's glosses are not used here.\n")

rows = []
for doc, page, fn, keys, switch in PAGES:
    for r in G.words(page, H(fn), keys, switch):
        r['doc'] = doc; rows.append(r)
missing, unused = G.judge(rows, H('judgements.tsv'))
G.write_words(rows, H('words.tsv'))
G.write_decryption(rows, H('decryption.txt'), DEC_HEADER)
res = {}
for doc in DOCS:
    rs = [r for r in rows if r['doc'] == doc]
    n, k, kg = len(rs), sum(r['read'] for r in rs), sum(r['read_with_gloss'] for r in rs)
    st = {}
    for r in rs: st[r['status']] = st.get(r['status'], 0) + 1
    res[doc] = dict(units=sum(r['units'] for r in rs), cipher_words=n, read=k, holes=n - k, share=round(k / n, 3),
                    read_with_gloss=kg, share_with_gloss=round(kg / n, 3), statuses=st)
    print(f"{doc}: {k} of {n} cipher words read, the key giving the whole word ({100*k/n:.1f}%), {n-k} holes; "
          f"with the clerk's gloss {kg} ({100*kg/n:.1f}%); statuses {st}")
if missing: print('WARNING no decision for', missing)
if unused: print('WARNING decisions not used', sorted(unused))

# ---- P1 (f. 80): no period decipherment. Decode coverage with key A (strict: image + key), then the context test.
# Context values (a second figure, never the first): signs that stand under no gloss in any letter, given the value that
# the words of f. 80 itself suggest (as M. V. Prizmic read them); doubtful signs take the reading the context allows when only
# one value makes sense, and stay open when two do. See NOTES.md, 'f. 80'.
CONTEXT = {'9_': 'e', '‡': 'o', 'oo': 'u', 'x': 'i', '2a': 'nn', 'y°': 'i', 'm': 'bb', 'p-': 'rr', 'f': 'tt', 'Z': 'mm', 'z': 'z'}
CONTEXT_DOUBT = {('L01', 9): {'‡?': ''},            # heavy sign: ink blot (conpagni e); with ‡ = o the group gives no word
                 ('L03', 8): {'8?': 'n'},           # 8 or B: con / cof -> 8
                 ('L07', 6): {'2o?': 'a'}}          # blotted 2o: aprite (2 = e gives eprite)
                 # L04 group 8, δ? (note / none): both make sense -> stays open
def p1_decode(key, ctx=False):
    out = []
    for r in G.words('P1', H('transcription_P1.txt'), key):
        parts, ok, toks = [], True, []
        for t in r['signs'].split():          # rejoin code words that contain spaces (<gni. nami>)
            if toks and toks[-1].startswith('<') and not toks[-1].endswith('>'): toks[-1] += ' ' + t
            else: toks.append(t)
        for t in toks:
            if t.startswith('<'):
                parts.append('[' + t + ']'); ok = False; continue
            d = CONTEXT_DOUBT.get((r['line'], r['group']), {}) if ctx else {}
            if t in d: parts.append(d[t]); continue
            base = t[:-1] if t.endswith('?') and len(t) > 1 else t
            v = key.get(base) if not t.endswith('?') and t != '?' else None
            if v is None and ctx and not t.endswith('?'): v = CONTEXT.get(base)
            if v is None: parts.append('.'); ok = False
            else: parts.append(v)
        out.append(dict(line=r['line'], group=r['group'], signs=r['signs'], decoded=''.join(parts), full=ok,
                        units=len(toks), valued=sum(1 for p in parts if p not in ('.',) and not p.startswith('['))))
    return out
def write_p1(path, groups, head):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(head); cur = None
        for g in groups:
            if g['line'] != cur:
                if cur: f.write('\n')
                f.write(g['line'] + ':'); cur = g['line']
            f.write(' ' + g['decoded'])
        f.write('\n')
for name, ctx, fn, head in (
        ('p1', False, 'decryption_P1.txt', "# Key A (key.tsv) applied to transcription_P1.txt (f. 80), group by group, unedited. . = sign without a value in key A\n"
                                           "# (‡, 9_, oo, x, 2a, y°, m, p-, f, Z, z) or doubtful on the image; [<..>] = code word. Not a reading: see NOTES.md.\n"),
        ('p1_context', True, 'decryption_P1_context.txt', "# Context test for f. 80 (a second figure, not the decryption): key A, plus the signs that stand under no gloss given the\n"
                                                          "# values the words of f. 80 suggest (count.py CONTEXT). . = still no value; [<..>] = code word, not read.\n")):
    gs = p1_decode(KA, ctx)
    write_p1(H(fn), gs, head)
    sig = [g for g in gs if not g['signs'].startswith('<') and g['signs'] != 'ꝗꝗ']
    res[name] = dict(groups=len(gs), groups_all_valued=sum(g['full'] for g in gs), letter_groups=len(sig),
                     units=sum(g['units'] for g in gs), units_valued=sum(g['valued'] for g in gs))
    print(f"{name}: {res[name]['groups_all_valued']} of {len(gs)} groups have every sign valued "
          f"({len(sig)} groups are letter signs, the rest code words); {res[name]['units_valued']} of {res[name]['units']} units valued")
json.dump(res, open(H('counts.json'), 'w'), indent=1, ensure_ascii=False)
