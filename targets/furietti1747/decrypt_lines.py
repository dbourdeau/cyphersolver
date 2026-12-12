"""Line-by-line decryption of a transcription with key.tsv (the rules of verification/test/v2/decode.py: '#' = the digit 4;
4d4 punctuation; 4 and 44 nulls; 5 opens a 4-digit code; other digits in pairs; struck signs dropped; first reading
of a doubt kept; groups that run over a line end are shown on the line where they start).
usage: python -I decrypt_lines.py key.tsv transcription_R8380.txt > decryption_R8380.txt"""
import csv, re, sys
def load_key(path):
    pairs, codes, punct = {}, {}, {}
    nulls = set()
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        c, w, st = r['code'], r['plaintext'], r['status']
        if st == 'unread' or not c.isdigit(): continue
        if r['section'] == 'strip': pairs[c] = w.lower()
        elif r['section'] in ('code', 'right'): codes.setdefault(c, w.upper() if st == 'sure' else w.upper() + '?')
        elif r['section'] == 'header' and w == 'NULL': nulls.add(c)
        elif r['section'] == 'header' and w != 'NULL': punct[c] = {'Due Punti': ':', 'Punto Fermo': '.', 'Principio di Capitolo': '¶'}.get(w.split('/')[0], w)
    return pairs, codes, punct, nulls
pairs, codes, punct, nulls = load_key(sys.argv[1])
lines = [l.rstrip('\n') for l in open(sys.argv[2], encoding='utf-8')]
# flatten into (line_no, char) for cipher digits; clear words break runs
stream = []   # list of runs; each run = list of (lineno, ch)
cur = []
for n, line in enumerate(lines, 1):
    if line.startswith('# page'):
        if cur: stream.append(cur); cur = []
        continue
    t = re.sub(r'\{[^}]*\}', '', line); t = re.sub(r'\(\?[^)]*\)', '', t)
    for tok in re.split(r'(\[[^\]]*\])', t):
        if tok.startswith('['):
            if cur: stream.append(cur); cur = []
            continue
        for ch in tok.replace('#', '4'):
            if ch.isdigit(): cur.append((n, ch))
if cur: stream.append(cur)
out = {n: [] for n in range(1, len(lines) + 1)}
for run in stream:
    s = ''.join(c for _, c in run); i = 0
    while i < len(s):
        ln = run[i][0]
        if s[i] == '4':
            if i + 2 < len(s) and s[i+2] == '4' and s[i+1] not in '45': g = s[i:i+3]; out[ln].append('·' if g in nulls else punct.get(g, '<' + g + '>')); i += 3
            elif i + 1 < len(s) and s[i+1] == '4': out[ln].append('·'); i += 2
            else: out[ln].append('·'); i += 1
        elif s[i] == '5':
            g = s[i:i+4]; out[ln].append(codes.get(g, '<' + g + '>')); i += 4
        else:
            g = s[i:i+2]; out[ln].append(pairs.get(g, '<' + g + '>')); i += 2
print('# ' + sys.argv[2] + ': unedited output of key.tsv, by manuscript line (L = line of the transcription file). '
      'lower case = two-digit groups; CAPITALS = code words (? = value probable: last digit in the key sheet fold); '
      '· = null (4, 44, 464, 474, 484); . : ¶ = the key\'s punctuation groups; <...> = a group with no value in the key; clear words of the original are not repeated here.')
for n, line in enumerate(lines, 1):
    if line.startswith('# page'): print(line); continue
    print(f'L{n:02d} {line}\n    = {"".join(x if len(x) == 1 or x.islower() and not x.startswith("<") else " " + x + " " for x in out[n]).strip()}')
