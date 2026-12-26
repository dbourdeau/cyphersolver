"""Word counts for the letter of the Pisan envoys in Rome, 1 March 1496 (ff. 230r-231v): key B1, then key B2 from 'per piu cautela //'.
Run: python3 targets/pisa1496/count.py   (from the repository root, or from this folder)
Writes words.tsv (every cipher word: signs, key output, clerk's gloss, status, read or not, why) and decryption.txt
(the keys applied to the transcriptions, unedited), and prints the word counts that NOTES.md and profile.json quote."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pisagloss as G
H = lambda f: os.path.join(HERE, f)
K1 = G.read_key(H('key_B1.tsv')); K2 = G.read_key(H('key_B2.tsv'))
DOCS = ['rome1496']
PAGES = [('rome1496', 'f230r', 'transcription_f230r.txt', K1, None), ('rome1496', 'f230v', 'transcription_f230v.txt', K1, None),
         ('rome1496', 'f231r_up', 'transcription_f231r_upper.txt', K1, None),
         ('rome1496', 'f231r_low', 'transcription_f231r_lower.txt', (K1, K2), ('L01', 3)),
         ('rome1496', 'f231v', 'transcription_f231v.txt', K2, None)]
DEC_HEADER = "# Keys B1 and B2 applied to the transcriptions, word by word, unedited (pisagloss.decode); B2 from the 4th group of f. 231r lower L01.\n# . = sign without a value or doubtful on the image; [<...>] = code word without a value; <...> = code word with a value. The clerk's glosses are not used here.\n"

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
