# Letter 3's open places, sign by sign (prague1611; AI agent of ours, Claude Opus 5.5, 18 Dec 2026).
# For each hole of reading/letter3_words.tsv (status probable_open or open) the post-decode word is enciphered with the
# frozen table (key/key.tsv, reciprocal pairs) and compared sign by sign with the settled cipher word
# (transcriptions/cipher_settled.txt, letter 3), keeping the settled transcription's doubt marks ?(x).
# A place "turns on one doubtful sign" when the enciphered word differs from the cipher at exactly one sign, the
# lengths agree, and that sign is marked doubtful in the settled transcription; where the key already gives the word
# and only a sign is doubtful (darbey), the place is counted with them.
# Otherwise the signs as written spell another word: the encipherer's slip, which the decipherer of 1611 corrected.
# Run from the target folder: python3 scripts/open_places.py
import csv, re, unicodedata

def nfc(s): return unicodedata.normalize('NFC', s)

# table: cipher sign -> plain; plain -> first cipher sign that gives it
enc = {}
for line in open('key/key.tsv', encoding='utf-8'):
    if line.startswith('#') or line.startswith('sign') or line.startswith('code'):
        continue
    sign, val = line.rstrip('\n').split('\t')[:2]
    sign, val = nfc(sign), nfc(val)
    if len(sign) == 1 and val not in enc:
        enc[val] = sign

def encipher(word):
    w = nfc(word.lower()).replace('v', 'u').replace('j', 'i').replace('ß', 'ss')
    return [enc.get(c, '#') for c in w if c.isalpha()]

# settled letter 3 words with their doubt marks
lines = open('transcriptions/cipher_settled.txt', encoding='utf-8').read().split('== Letter 3')[1].splitlines()[1:]
toks = []
for l in lines:
    m = re.match(r'\d\d: (.*)', l)
    if not m:
        continue
    body = re.sub(r'\[clear:[^\]]*\]', ' ', m.group(1))
    toks += re.findall(r'(?:\?\([^)]*\)|\^\([^)]*\)|[^\s,.;()\[\]])+', body)

def signs(tok):
    """[(sign, doubtful_alternative or '')] from a settled token like 'k?(#)mps'."""
    out = []; i = 0; tok = nfc(tok)
    while i < len(tok):
        c = tok[i]; i += 1
        while i < len(tok) and unicodedata.category(tok[i]) == 'Mn':
            c += tok[i]; i += 1
        alt = ''
        if tok[i:i + 2] == '?(':
            j = tok.index(')', i); alt = tok[i + 2:j]; i = j + 1
        out.append((c, alt))
    return out

settled = {}
for t in toks:
    plain = re.sub(r'\?\([^)]*\)', '', nfc(t))
    settled.setdefault(plain, signs(t))

rows = list(csv.DictReader(open('reading/letter3_words.tsv', encoding='utf-8'), delimiter='\t'))
holes = [r for r in rows if r['status'] in ('probable_open', 'open')]
one_sign = []
print('n\tcipher (settled, doubts)\tkey output\tword\tsigns differing\tdoubtful there\tverdict')
for r in holes:
    word = r['reading'].strip('[]?{}')
    cw = nfc(r['cipher'])
    st = settled.get(cw)
    if r['status'] == 'open':
        print(f"{r['n']}\t{cw}\t{r['key_output']}\t{word}\t-\t-\topen (no word to encipher: code or unread)")
        continue
    e = encipher(word.replace(' ', ''))
    c = [s for s, _ in st] if st else list(cw)
    if len(e) != len(c):
        print(f"{r['n']}\t{cw}\t{r['key_output']}\t{word}\tlength {len(c)} v {len(e)}\t-\tencipherer's slip (signs added or dropped)")
        continue
    diff = [i for i in range(len(e)) if e[i] != c[i]]
    doubt = [i for i in diff if st and st[i][1]]
    shown = ''.join(s + (f'?({a})' if a else '') for s, a in st) if st else cw
    if len(diff) == 1 and doubt:
        verdict = 'turns on one doubtful sign'; one_sign.append(word)
    elif len(diff) == 0:
        verdict = 'key gives the word; a sign is doubtful'; one_sign.append(word)
    else:
        verdict = "encipherer's slip (signs read securely spell another word)"
    print(f"{r['n']}\t{shown}\t{r['key_output']}\t{word}\t{len(diff)}\t{len(doubt)}\t{verdict}")
n = len(rows) and sum(1 for r in rows if r['status'] not in ('clear', 'cont'))
read = n - len(holes)
print(f'\nholes {len(holes)}; places that turn on one doubtful sign or have the word from the key: {len(one_sign)} '
      f'({", ".join(one_sign)}); letter 3 at most {read + len(one_sign)} of {n} if every one of them were settled.')
