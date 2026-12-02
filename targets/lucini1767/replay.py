"""Adapter for docs/_replay.py: Lasry's key (decode/DOC_R120_D3314_3314.txt) with decrypt.py's corrections, applied to
cipher.txt, against the cipher passage of READING.md.

The decode rule is decrypt.py's dec(): the figures run on; 5 is a null; a group beginning with 8 has four digits, any
other two; one group, one key value. The key is the DECODE key file as decrypt.py loads it, with the five values
decrypt.py changes or adds (63 = se, 03 = chi, 8061 = qual, 8099 = zion, 8700 = anno); they are read from decrypt.py's
source, not retyped. 79 is "u|v" in the key (one sign for both) and is given as u. A group the key does not list
(8107) is an open code. The letter is in clear except its last sentence; the reading compared is that sentence, the
passage set in *italics* under "## Reading" in READING.md, where [8107] is the open code (a hole). The clear text is
left out on both sides. The null 5 falls at most word ends but not all (i-qual-i, di-quando), so words are counted
over the reading.
"""
import ast, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'decode/DOC_R120_D3314_3314.txt, decrypt.py', 'transcription': 'cipher.txt', 'reading': 'READING.md'}


def _key():
    key = {}
    for l in open(os.path.join(HERE, 'decode', 'DOC_R120_D3314_3314.txt'), encoding='utf8'):
        m = re.match(r'^([\d|]+) - (.+)$', l.strip())
        if m:
            for c in m.group(1).split('|'):
                key[c] = m.group(2)
    src = open(os.path.join(HERE, 'decrypt.py'), encoding='utf8').read()
    for node in ast.walk(ast.parse(src)):                  # key.update({...}) in decrypt.py
        if isinstance(node, ast.Call) and getattr(node.func, 'attr', '') == 'update':
            key.update(ast.literal_eval(node.args[0]))
    return key


def mechanical():
    key = _key()
    d = re.sub(r'\D', '', ''.join(l for l in open(os.path.join(HERE, 'cipher.txt'), encoding='utf8')
                                  if not l.startswith('#')))
    word, i = [], 0
    while i < len(d):
        if d[i] == '5':
            i += 1
            continue
        n = 4 if d[i] == '8' else 2
        t = d[i:i + n]; i += n
        v = key.get(t)
        if v == '<NULL>':
            continue
        word.append((t, 'u' if v == 'u|v' else v))
    return [('p4', [word])]


def reading():
    s = open(os.path.join(HERE, 'READING.md'), encoding='utf8').read()
    s = s.split('## Reading', 1)[1].split('\n## ', 1)[0]
    m = re.findall(r'(?<![*\w])\*([^*]+)\*(?!\*)', s)
    assert len(m) == 1, m                                   # the one cipher passage
    return {'p4': re.sub(r'\[\d+\]', ' # ', m[0])}
