"""gen_decryption.py vocab.json K transcription.txt align.tsv -> sortie brute de la clé, ligne à ligne.
Pour chaque ligne de la transcription : 'T  ' la ligne telle que transcrite ; 'K  ' la même ligne où chaque mot classé
code par l'alignement (align.py) est remplacé par le mot du vocabulaire Slater de rang n − K (n = rang du mot de code ;
flexion du mot de code reportée après '+'), en majuscules ; '#n?' quand le rang n'est pas dans l'index ; mots clairs inchangés."""
import sys, re, json, os
v = {int(k): w for k, w in json.load(open(sys.argv[1])).items()}
pp = next((q for q in (os.path.join(os.path.dirname(sys.argv[1]) or '.', n) for n in ('slater1890_patch.json', 'vocab_patch.json')) if os.path.exists(q)), '')
if os.path.exists(pp): v.update({int(k): w for k, w in json.load(open(pp)).items()})
K = int(sys.argv[2]); r = {}
for n, w in sorted(v.items()): r.setdefault(w, n)
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[4]) if l.strip()]
rows = [x for x in rows if x[4] != 'reading-only']
i = 0
print(f'# Key output: Slater 1890 vocabulary, plain = code rank - {K} (mod 25000). Code words in CAPITALS, clear words as written.')
for line in open(sys.argv[3]).read().splitlines():
    toks = re.findall(r"[A-Za-z][A-Za-z'\-]*", line)
    if not toks: print(line); continue
    out = line
    parts = []
    for t in toks:
        row = rows[i]; i += 1
        assert row[0] == t, (row, t)
        cls = row[4]
        if cls in ('code', '?') or (cls == 'del' and row[2]):
            tl = t.lower(); n = r.get(tl); suf = ''
            if n is None:
                for s in ('s', 'es', 'ed', 'ing', 'ly'):
                    if tl.endswith(s) and tl[:-len(s)] in r: n = r[tl[:-len(s)]]; suf = s; break
            if n is None: parts.append(f'[{t}:#?]')
            else:
                p = (n - K) % 25000
                parts.append((v.get(p, f'#{p}?').upper()) + ('+' + suf if suf else ''))
        else: parts.append(t)
    print('T  ' + line); print('K  ' + ' '.join(parts))
assert i == len(rows), (i, len(rows))
