#!/usr/bin/env python3
"""Decode the frozen transcription of the Birsen treaty copy (Rigsarkivet TKUA, unit 260610, images 254-260) with key.tsv.
Usage: python decode.py texts/a2_signs.txt > texts/a2_decryption.txt
Output, one line per manuscript line: code=value groups; ' + ' joins the groups of one cipher word (comma in the manuscript),
' | ' separates cipher words (dot in the manuscript). '?' = illegible group; <code> = code with no value (empty cell of the key);
¿ = value marked doubtful in the key; * = group marked doubtful in the transcription. No editing by sense: the reading is in
texts/a2_reading.md. The transcription is read as frozen (SHA-256 in NOTES.md); image re-readings made later are listed in NOTES.md,
not applied here."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def load_key(path=os.path.join(HERE, 'key.tsv')):
    key = {}
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln or ln.startswith('#') or ln.startswith('code\t'): continue
        f = ln.split('\t'); key[f[0]] = (f[1], f[2], f[3])   # kind, value, status
    return key
KEEP = ('?', 'TIT', '11/21', '(blanc)', '(......)', '(')
def dec(tok, key):
    t = tok.rstrip('*'); star = '*' if tok.endswith('*') else ''
    if t in KEEP: return t
    kv = key.get(t)
    if kv is None: return t + '=?' + star
    kind, val, status = kv
    if status == 'empty': return '<%s>' % t + star
    return '%s=%s%s%s' % (t, val, '¿' if status == 'doubtful' else '', star)
def decode_line(body, key):
    b = body.split('(dernière')[0].replace('/: Tit: Tit: /', ' .TIT. ').replace('11/21', '.11/21.')
    b = re.sub(r'\^([^^]*)\^', r',\1', b)          # interlinear additions kept in place
    b = re.sub(r'\[\?\]', '?', b); b = re.sub(r'\[[^\]]*\]', '', b)   # struck-through groups dropped
    words = []
    for w in b.strip().split('.'):
        toks = [t.strip() for t in re.split(r'[,\-:\s]', w) if t.strip()]
        if toks: words.append(' + '.join(dec(t, key) for t in toks))
    return ' | '.join(words)
if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('usage: python decode.py texts/a2_signs.txt > texts/a2_decryption.txt')
    key = load_key()
    for ln in open(sys.argv[1], encoding='utf-8'):
        if not ln.strip() or ln.startswith('#'): continue
        lid, body = ln.rstrip('\n').split('\t', 1)
        print('%s\t%s' % (lid, decode_line(body, key)))
