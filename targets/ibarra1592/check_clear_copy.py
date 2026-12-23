"""Test of the key of nos. 48-50 against the period clear copy (fr. 3982 ff. 175v-176r). That copy was made from the glosses over no. 47 (../ibarra1592doria),
so it reached the text through another cipher (../ibarra1592doria/clear_copy_and_gloss.tsv).
Each text (shared part only) is decoded with the values that rest neither on the clear copy nor on no. 47, then compared letter by letter with it.
Control: the same with the values of the two-digit numbers shuffled, 200 times. Prints and writes check_clear_copy.json."""
import json
import random
import re
import unicodedata
from difflib import SequenceMatcher
import decrypt as d


def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha())
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('ss', 's').replace('rr', 'r').replace('ff', 'f')


def plain(no):
    text = ''
    for lab, toks in d.lines(no):
        if lab == 'S34':
            break
        for t in toks:
            v, layer, state = d.sign(t)
            if v and layer in ('table', 'upstream', 'sheet', 'gloss') and state != 'lost':
                text += v
    return fold(text)


def score(no, clear):
    text = plain(no)
    m = SequenceMatcher(None, text, clear, autojunk=False)
    return sum(b.size for b in m.get_matching_blocks() if b.size > 2) / len(text), len(text)


if __name__ == '__main__':
    raw = (d.HERE / 'clear_copy_fr3982.txt').read_text(encoding='utf-8').split('Ceste mesme')[0]
    raw = '\n'.join(l for l in raw.splitlines() if not l.startswith('#')).replace('[f. 176r]', '')
    clear = fold(re.sub(r'\{[^}]*\}', '', raw).replace('d. d. P.', 'duque de Parma'))
    res = {no: {'letters': score(no, clear)[1], 'match': round(score(no, clear)[0], 3)} for no in ('no48', 'no49', 'no50')}
    keep = dict(d.KEY)
    nums = [c for c in keep if c.isdigit() and len(c) > 1]
    rng = random.Random(1592)
    null = []
    for _ in range(200):
        vals = [keep[c] for c in nums]
        rng.shuffle(vals)
        d.KEY.update(zip(nums, vals))
        null.append(score('no48', clear)[0])
    d.KEY.update(keep)
    res['no48_shuffled_keys'] = {'n': 200, 'mean': round(sum(null) / 200, 3), 'max': round(max(null), 3)}
    (d.HERE / 'check_clear_copy.json').write_text(json.dumps(res, indent=1) + '\n', encoding='utf-8')
    print(res)
