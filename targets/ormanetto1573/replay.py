"""Adapter for docs/_replay.py: the Spain nunciature 'cifra ordinaria' (dec_aj.py, A. Devadas's key) applied to the
image-corrected r116_cipher_v2.txt, against texts/R116_reading.md, one run per passage (A = f. 303r, B = f. 304r).

The decode rule is dec_aj.py's decode(): the zero rule (an undotted 0 closes the digit before it, a dotted 0 opens the
digit after it), the word-end stroke (2, 4 or 5 + 1), the code groups of its CODES matched before letters, and KEY for
every other sign; a sign KEY does not list (a lone undotted 1) has no value. Two rules of the key that NOTES states
(section 'The key') and dec_aj.py does not carry are applied: the lone 3, a word by itself, is 'et' (KEY gives 'i'),
and the dotted groups 5̇2̇2 / 7̇2̇2 are 'qua' / 'qui' (written '5.2.2', '7.2.2' as dec_aj.py writes codes); 3̇22 is
'Italia' only after 47/93 'tutta', and in 'sia [3̇22] alterarla', where NOTES leaves it open, it has no value. The final
nulls of passage A (r s d b t), which the reading leaves out, are left out here too. dec_aj.py's code matcher also
fires inside two words (par[tutta]cular); the reading marks both words [?word], so they compare as marked. In the
reading `[…]` is an open code (32, 2̇88, 53, and 3̇22 where Italia does not fit) and a hole; `[?word]` marks a
single-context code value, a guess or a word resting on a writer's slip corrected on the scan, and counts as a mark;
`[S.S.ta]` is the code word. The word-end stroke is not written everywhere, so words are counted over the reading.
"""
import os, re, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'dec_aj.py (KEY, CODES) + NOTES qua/qui and lone 3 = et', 'transcription': 'r116_cipher_v2.txt',
           'reading': 'texts/R116_reading.md'}
NULLS = 'rsdbt'


def _dec():
    spec = importlib.util.spec_from_file_location('ormanetto_dec_aj', os.path.join(HERE, 'dec_aj.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.CODES.update({'5.2.2': 'qua', '7.2.2': 'qui'})          # NOTES, 'The key': dotted 5̇2̇2 / 7̇2̇2 = qua / qui
    return mod


def mechanical():
    d = _dec()
    src = open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8').read()
    parts = [p for p in re.split(r'^#.*$', src, flags=re.M) if p.strip()]
    out = []
    for label, part in zip('AB', parts):
        pairs = []
        d.decode(d.parse(part), pairs)
        words, cur = [], []
        for sig, val in pairs:
            if val == ' ':
                if cur:
                    words.append(cur); cur = []
                continue
            if val.startswith('<'):
                v = None
            elif val.startswith('['):
                v = val[1:-1]
            else:
                v = val
            cur.append((sig, v))
        if cur:
            words.append(cur)
        units = []
        for k, w in enumerate(words):
            if len(w) == 1 and w[0][0] == '3':                    # the lone 3 is et
                w = [('3', 'et')]
            if w[0] == ('3.22', 'Italia') and not (k and words[k - 1][-1][1] == 'tutta'):
                w = [('3.22', None)] + w[1:]                      # Italia only after tutta (NOTES): else open
            units.extend(w)
        if label == 'A' and ''.join(v or '' for _, v in units[-len(NULLS):]) == NULLS:
            units = units[:-len(NULLS)]                           # the final nulls
        out.append((label, [units]))
    return out


def reading():
    t = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    t = t.split('## Reading', 1)[1].split('## Notes')[0]
    paras = [p for p in re.split(r'\n\s*\n', t.strip()) if p.strip()]
    out = {}
    for label, p in zip('AB', paras):
        p = re.sub(r'\[\s*…\s*\]', ' # ', p)
        p = p.replace('…', ' ')
        out[label] = ' '.join(p.split())
    return out
