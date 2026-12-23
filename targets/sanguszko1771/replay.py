"""Adapter for docs/_replay.py: key/key_v2.json applied to transcription/R7523_settled_v2.txt, against
reading/reading_lines.txt (the reading in the cipher's spelling).

One sign token is one unit; carets and struck-through signs ('?') are left out, and the first choice of a doubtful
{a/b} is used, as in scripts/reading_count.py. The colons and dots ([n22], [n23]) and the signs seen once have no key
value. The cipher runs on without word division, so words are counted over the reading; each cipher line is compared
with its reading line. A bracketed word in the reading is a hole in the strict count.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key/key_v2.json', 'transcription': 'transcription/R7523_settled_v2.txt',
           'reading': 'reading/reading_lines.txt'}
TOK = re.compile(r'\{[^}]*\}|\[[^\]]*\]|[^.\s]')


def mechanical():
    key = json.load(open(os.path.join(HERE, 'key', 'key_v2.json'), encoding='utf8'))['key']
    out = []
    for l in open(os.path.join(HERE, 'transcription', 'R7523_settled_v2.txt'), encoding='utf8'):
        if l.startswith('#') or ':' not in l: continue
        lid, body = l.split(':', 1)
        toks = [t[1:-1].split('/')[0] if t.startswith('{') else t for t in TOK.findall(body)]
        out.append((lid.split()[-1], [[(t, key.get(t)) for t in toks if t not in ('[^]', '?')]]))
    return out


def reading():
    out = {}
    for l in open(os.path.join(HERE, 'reading', 'reading_lines.txt'), encoding='utf8'):
        if l.startswith('#') or ':' not in l: continue
        lid, txt = l.split(':', 1)
        out[lid.strip()] = txt.replace('-', ' ')
    return out
