"""Word counts for the letters in key A2 (Pisan envoys in Rome, 1495): the Rome letter ff. 81-83 (P2-P4) and Borgundio Leoli's letter of August 1495 (P9).
Run: python3 targets/pisa1495/count.py   (from the repository root, or from this folder)
Writes words.tsv (every cipher word: signs, key output, clerk's gloss, status, read or not, why) and decryption.txt
(the keys applied to the transcriptions, unedited), and prints the word counts that NOTES.md and profile.json quote."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pisagloss as G
H = lambda f: os.path.join(HERE, f)
K = G.read_key(H('key.tsv'))
DOCS = ['rome1495', 'leoli1495aug']
PAGES = [('rome1495', p, f'transcription_{p}.txt', K, None) for p in ('P2', 'P3L', 'P3R', 'P4')] + [('leoli1495aug', 'P9', 'transcription_P9.txt', K, None)]
DEC_HEADER = "# Key A2 (key.tsv) applied to transcription_P2, P3L, P3R, P4 and P9, word by word, unedited (pisagloss.decode).\n# . = sign without a value or doubtful on the image; [<...>] = code word without a value. The clerk's glosses are not used here.\n"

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
    n, k = len(rs), sum(r['read'] for r in rs)
    st = {}
    for r in rs: st[r['status']] = st.get(r['status'], 0) + 1
    full = lambda r: '.' not in r['decoded'] and '[' not in r['decoded']
    agree = sum(1 for r in rs if r['status'] == 'AGREE'); glossed = sum(1 for r in rs if r['status'] in ('AGREE', 'GLOSS-KEYDIFF') and full(r))
    res[doc] = dict(units=sum(r['units'] for r in rs), cipher_words=n, read=k, holes=n - k, share=round(k / n, 3), statuses=st, key_full_legible_gloss=glossed, key_agrees=agree)
    print(f"{doc}: {k} of {n} cipher words read ({100*k/n:.1f}%), {n-k} holes; statuses {st}; "
          f"key agrees with a fully legible gloss in {agree} of {glossed} words where the key gives every sign")
if missing: print('WARNING no decision for', missing)
if unused: print('WARNING unused decisions', unused)
json.dump(res, open(H('counts.json'), 'w'), indent=1)

# ---- P1 (f. 80, Leoli and Griffo; no period decipherment): decode coverage only, not a reading
p1 = G.words('P1', H('transcription_P1.txt'), K)
units = sum(r['units'] for r in p1)
def unit_ok(tok):
    b = tok[:-1] if tok.endswith('?') and len(tok) > 1 else tok
    return not tok.endswith('?') and tok != '?' and b in K
ok_units = sum(sum(1 for t in r['signs'].split() if unit_ok(t)) for r in p1 if True)
codes = sum(1 for r in p1 for t in r['signs'].split() if t.startswith('<'))
full = sum(1 for r in p1 if r['status'] == 'KEYONLY')
with open(H('decryption_P1.txt'), 'w', encoding='utf-8') as f:
    f.write("# Key A2 (key.tsv) applied to transcription_P1.txt, group by group, unedited. . = sign without a value (x, #, oo, R, Phi and others); [<..>] = code word.\n")
    cur = None
    for r in p1:
        if r['line'] != cur:
            if cur: f.write('\n')
            f.write(r['line'] + ':'); cur = r['line']
        f.write(' ' + r['decoded'])
    f.write('\n')
print(f"P1: decoded, not read: {full} of {len(p1)} groups have every sign valued by key A2; units with a value {ok_units} of {units} ({codes} code-word units, none valued)")
res['p1'] = dict(groups=len(p1), groups_all_valued=full, units=units, units_valued=ok_units, code_units=codes)
json.dump(res, open(H('counts.json'), 'w'), indent=1)
