"""Adapter for docs/_replay.py: the Spain nunciature 'cifra ordinaria' (../ormanetto1573/dec_aj.py KEY and CODES)
applied to A. Devadas's token list of R118 (texts/R118_tokens_decode.md, the dec118.py LINES), against
texts/R118_decryption.md.

The decode rule is dec118.py's tok_letter(): a two-figure token opening with 0 is the dotted zero + digit ('0.d');
any other token is looked up as written (a dotted digit 'd.', a pair 'd0', '7:'); a token in [ ] is a code group,
named by dec118.py's own list (15, 19 = numbers, 3 = et, 5.2.2 = qua) or else dec_aj.CODES. The last line (six
nulls) gives nothing and is left out on both sides, as is the reading's "+ six null signs" note. The reading is the
italic Italian of R118_decryption.md. The letter is one run; words are counted over the reading (the word-end
stroke is not written everywhere: 'scriuecon', 'dela').
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': '../ormanetto1573/dec_aj.py (KEY, CODES) + dec118.py code names',
           'transcription': 'texts/R118_tokens_decode.md', 'reading': 'texts/R118_decryption.md'}


def _dec():
    sys.path.insert(0, HERE)
    try:
        import dec118
    finally:
        sys.path.pop(0)
    return dec118


def mechanical():
    d = _dec()
    names = {'15': '15', '19': '19', '3': 'et', '5.2.2': 'qua'}
    word = []
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        m = re.match(r'(?:ok|DIFF)\s+(.*?)\s+->', line)
        if not m:
            continue
        toks = m.group(1)
        if toks.replace(' ', '') == '2007500930' + '2.':     # the six final nulls
            continue
        for t in toks.replace('|', ' ').split():
            if t.startswith('['):
                c = t.strip('[]')
                word.append((t, names.get(c) or d.D.CODES.get(c)))
            else:
                word.append((t, d.tok_letter(t)))
    return [('R118', [word])]


def reading():
    text = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    return {'R118': text.split('*')[1]}
