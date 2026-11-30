"""Apply the frozen key (verification/key_v1.tsv) to the frozen transcription
(verification/transcription_v1.txt), line by line. Unedited output of the key:
'?' = a sign with no value in the key; ',' = the writer's comma after each word;
'=' = line-end hyphen; numbers (#25) and paragraph marks are in clear.
Tokenizer as in the work folder: a run of small o's is split at the gaps,
and a group of 1/2/3 o's is the sign o1/o2/o3.
Usage: python dudout/decode.py > dudout/decryption_v1.txt   (from targets/becker1865)"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, '..', 'verification')
TOK = re.compile(r'§\d|#\d+|o+|[A-Za-np-z0-9+\-.@]"?|,|=| ')
key = {}
for l in open(os.path.join(V, 'key_v1.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    c, v = l.rstrip('\n').split('\t')
    key[c] = v
for l in open(os.path.join(V, 'transcription_v1.txt'), encoding='utf-8'):
    m = re.match(r'^([RV]\d\d): (.*)$', l.rstrip('\n'))
    if not m:
        continue
    k, v = m.groups()
    out = []
    for t in TOK.finditer(v):
        x = t.group(0)
        if x == ' ':
            continue
        if re.fullmatch(r'o+', x):
            x = 'o%d' % len(x)
            out.append(key.get(x, '?'))
        elif x.startswith('§'):
            out.append(x + ' ')
        elif x.startswith('#'):
            out.append(x[1:])
        elif x in ',=':
            out.append(x + (' ' if x == ',' else ''))
        else:
            out.append(key.get(x, '?'))
    tag = 'held-out' if k[0] == 'V' and int(k[1:]) <= 10 else 'training'
    print('%s [%s]: %s' % (k, tag, ''.join(out).rstrip()))
