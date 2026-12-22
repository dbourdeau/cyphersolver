"""Test of both keys, cipher against cipher. No. 47 (../ibarra1592doria) is decoded with Tomokiyo's table of its own cipher and nothing else;
nos. 48-50 (shared part) with the values that rest neither on no. 47 nor on the clear copy. The two outputs are compared letter by letter.
Controls, 200 each: the values of the two-digit numbers of no. 48 shuffled; the letter values of no. 47 shuffled. Prints and writes check_no47.json."""
import importlib.util
import json
import random
from difflib import SequenceMatcher
import decrypt as d
from check_clear_copy import fold, plain
spec = importlib.util.spec_from_file_location('decrypt_doria', d.HERE.parent / 'ibarra1592doria' / 'decrypt.py')
doria = importlib.util.module_from_spec(spec)
spec.loader.exec_module(doria)


def text47():
    out = ''
    for _, toks in doria.lines('no47'):
        for t in toks:
            v, layer, state = doria.sign(t)
            if v and layer == 'table' and state != 'lost':
                out += v
    return fold(out)


def match(a, b):
    m = SequenceMatcher(None, a, b, autojunk=False)
    return sum(x.size for x in m.get_matching_blocks() if x.size > 2) / len(a)


if __name__ == '__main__':
    ref = text47()
    res = {'no47_letters_by_the_table_alone': len(ref)}
    for no in ('no48', 'no49', 'no50'):
        res[no] = round(match(plain(no), ref), 3)
    rng = random.Random(1592)
    for name, key, codes, run in (
            ('no48_shuffled', d.KEY, [c for c in d.KEY if c.isdigit() and len(c) > 1], lambda: match(plain('no48'), ref)),
            ('no47_shuffled', doria.KEY, [c for c in doria.KEY if len(c) == 1 and doria.LAYER[c] == 'table'], lambda: match(plain('no48'), text47()))):
        keep, null = dict(key), []
        for _ in range(200):
            vals = [keep[c] for c in codes]
            rng.shuffle(vals)
            key.update(zip(codes, vals))
            null.append(run())
        key.update(keep)
        res[name] = {'n': 200, 'mean': round(sum(null) / 200, 3), 'max': round(max(null), 3)}
    (d.HERE / 'check_no47.json').write_text(json.dumps(res, indent=1) + '\n', encoding='utf-8')
    print(res)
