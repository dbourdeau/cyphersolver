"""Adapter for docs/_replay.py: audited_key.json applied to body_revision3.txt, against texts/letter-body_reading.md.

The decode rule is decode_audited.py's: one sign label, one value; the labels the key gives '' (X F O K U) are nulls;
the two raised insertions (insertion7.json, insertion15.json) go in at the anchors decode_audited.py checks (before
B V CE on line 7, before J V CE on line 15). The body is one run (label "body"): the reading is prose and joins the
sixteen lines. The ciphered address is a second run (label "address"): address_audited.json carries its own labels and
values (a second transcription pass named the same signs differently), and the reading prints the address as its last
⟨ ⟩ item. The clear closing and signature are left out on both sides. In the reading, dih[u]itieme keeps the key's own
bracket (A_blotted = [u], a doubtful sign, not an emendation); any other [x] is a marked emendation. The cipher runs on
without word division, so words are counted over the reading.

Note on what this check can show: the key was inferred from this letter alone and the reading was made from its
output, so the replay shows that the prose reading changes no letter, not that the key is right.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'audited_key.json, address_audited.json',
           'transcription': 'body_revision3.txt, insertion7.json, insertion15.json, address_audited.json',
           'reading': 'texts/letter-body_reading.md'}
ANCHORS = {7: ['B', 'V', 'CE'], 15: ['J', 'V', 'CE']}       # decode_audited.py's insertion anchors


def _json(name):
    return json.load(open(os.path.join(HERE, name), encoding='utf8'))


def mechanical():
    key = _json('audited_key.json')['tokens']
    body = []
    for n, line in enumerate(open(os.path.join(HERE, 'body_revision3.txt'), encoding='utf8').read().splitlines(), 1):
        toks = line.split()
        if n in ANCHORS:
            a = ANCHORS[n]
            at = [i for i in range(len(toks) - len(a) + 1) if toks[i:i + len(a)] == a]
            assert len(at) == 1, (n, at)
            toks = toks[:at[0]] + _json('insertion%d.json' % n)['tokens'] + toks[at[0]:]
        body.extend((t, key[t]) for t in toks if key[t] != '')
    adr = _json('address_audited.json')
    address = [(t, adr['key'][t]) for line in adr['lines'] for t in line if adr['key'][t] != '']
    return [('body', [body]), ('address', [address])]


def reading():
    text = open(os.path.join(HERE, 'texts', 'letter-body_reading.md'), encoding='utf8').read()
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    text = text.split('## Reading', 1)[1]
    clear = re.findall(r'⟨([^⟩]*)⟩', text)
    return {'body': re.sub(r'⟨[^⟩]*⟩', ' ', text), 'address': clear[-1]}
