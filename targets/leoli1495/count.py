"""leoli1495: apply key.tsv to transcription.txt, compare with the reading in reading_words.tsv, count words and units.
Run: python3 targets/leoli1495/count.py   (writes decryption.txt; prints the counts quoted in NOTES.md and profile.json)

Rules (README Conventions, "Only sure words count as read", "The decryption is the unedited output of the key"):
- tokens: "4 o" and "9 o" are one sign (q = n); "V I" is one sign (Y = s); 13 14 15 16 17 21 33 written as two digits are
  one sign each; a prime (9') is dropped; a sign marked ? is doubtful; <...> is a code sign (one word); <F.> is clear text.
- words: separated by "/" and by clear text {..}; a word continues across a line end marked "=" or "-".
- a cipher word is READ when the key gives every sign a value, no sign is doubtful, and the reading in reading_words.tsv
  is the key's output with nothing in [ ] (u/v and i/j folded). Anything supplied, corrected, chosen or taken from context
  is in [ ] and makes the word a hole. Code signs are holes.
- units: the signs of the read words (a word read in part gives no units)."""
import os, re, csv, json
HERE = os.path.dirname(os.path.abspath(__file__))
H = lambda f: os.path.join(HERE, f)
MERGE = [('4', 'o', 'q'), ('9', 'o', 'q'), ('V', 'I', 'Y'), ('1', '4', '14'), ('1', '5', '15'), ('1', '6', '16'), ('1', '7', '17'),
         ('1', '3', '13'), ('2', '1', '21'), ('3', '3', '33')]

def key():
    k = {}
    for r in csv.reader(open(H('key.tsv'), encoding='utf-8'), delimiter='\t'):
        if not r or r[0].startswith('#') or r[0] == 'sign': continue
        if r[1]: k[r[0]] = r[1]
    return k

def words():
    """-> list of (line, [raw tokens]) for cipher words and code signs, in order."""
    out, cur, curlab = [], [], None
    for ln in open(H('transcription.txt'), encoding='utf-8'):
        if ln.startswith('#') or not ln.strip(): continue
        lab, body = ln.split(':', 1)
        toks = re.findall(r'\{.*?\}|<.*?>|\S+', body)
        for t in toks:
            if t.startswith('{') or t == '/' or (t.startswith('<') and t != '<F.>'):
                if cur: out.append((curlab, cur)); cur = []
                if t.startswith('<'): out.append((lab, [t]))
            elif t == '<F.>':
                if cur: out.append((curlab, cur)); cur = []
            elif t in ('=', '-'): pass
            else:
                if not cur: curlab = lab
                cur.append(t)
        if toks and toks[-1] not in ('=', '-') and cur:
            out.append((curlab, cur)); cur = []
    if cur: out.append((curlab, cur))
    return out

def tokenize(raw):
    w = [s.replace("'", '') for s in raw]; out = []; i = 0
    while i < len(w):
        a = w[i].rstrip('?')
        b = w[i + 1].rstrip('?') if i + 1 < len(w) else None
        for x, y, z in MERGE:
            if a == x and b == y:
                out.append(z + ('?' if w[i].endswith('?') or w[i + 1].endswith('?') else '')); i += 2; break
        else:
            out.append(w[i]); i += 1
    return out

def fold(s):
    return re.sub(r'[^a-z\[\]]', '', s.lower().replace('v', 'u').replace('j', 'i'))

if __name__ == '__main__':
    K = key(); W = words()
    R = list(csv.DictReader(open(H('reading_words.tsv'), encoding='utf-8'), delimiter='\t'))
    assert len(R) == len(W), (len(R), len(W))
    dec_lines, n_read = {}, 0; u_tot = u_read = c_words = 0; rows = []
    for i, ((lab, raw), r) in enumerate(zip(W, R), 1):
        if raw[0].startswith('<'):
            out, units, ok = '[' + raw[0] + ']', 1, False
        else:
            t = tokenize(raw); units = len(t)
            vals = [K.get(s.rstrip('?')) for s in t]
            out = ''.join((v if v and not s.endswith('?') else ('·' if not v else v + '?')) for s, v in zip(t, vals))
            ok = all(vals) and not any(s.endswith('?') for s in t)
            c_words += 1
        assert r['line'] == lab and r['key_output'] == out, (i, lab, out, r)
        read = ok and '[' not in r['reading'] and fold(r['reading']) == fold(out)
        n_read += read; u_tot += units; u_read += units if read else 0
        dec_lines.setdefault(lab, []).append(out)
        rows.append((i, lab, read))
    with open(H('decryption.txt'), 'w', encoding='utf-8') as f:
        f.write('# key.tsv applied to transcription.txt word by word, unedited (count.py). · = sign without a value; x? = value of a doubtful sign; [<..>] = code sign.\n')
        for lab, ws in dec_lines.items(): f.write(f'L{lab}: ' + ' '.join(ws) + '\n')
    n = len(W)
    res = dict(words=n, cipher_words=c_words, code_signs=n - c_words, read=n_read, holes=n - n_read, share=round(n_read / n, 3),
               units=u_tot, units_in_read_words=u_read)
    json.dump(res, open(H('counts.json'), 'w'), indent=1)
    print(f"leoli1495: {n_read} of {n} cipher words read ({100*n_read/n:.1f}%; {c_words} letter-cipher words and {n-c_words} code signs), "
          f"{n-n_read} holes; units in read words {u_read} of {u_tot} ({100*u_read/u_tot:.1f}%)")
