"""Recount ff. 252r-259r from literal.tsv and compare with the plain copy. python count.py"""
import collections, difflib, pathlib, random, re, unicodedata

HERE = pathlib.Path(__file__).resolve().parent


def words():
    out, carry, signs, backwards = [], False, 0, collections.Counter()
    for row in (HERE / 'literal.tsv').read_text(encoding='utf8').splitlines()[1:]:
        folio, line, _, text = row.split('\t')
        signs += sum(len(re.sub(r'[^a-zſüV]', '', x)) for x in [re.sub(r'\{[^}]*\}', '', re.sub(r'\((?!V\)|en\))[^)]*\)', '', text))])
        text = re.sub(r'\((?!V\)|en\))[^)]*\)', ' ', text)        # ordinary writing
        text = re.sub(r'\{[^}]*\}', ' ', text)                    # struck by the writer
        text = re.sub(r'(?<=[a-zſ\]])\s+(?=[<a-zſ])', '/', text)
        for part in [y for x in re.split(r'(//|/|\+)', text) for y in x.split()]:
            if part == '//':
                carry = True
            elif part and part not in '/+':
                w = part[1:][::-1] if part.startswith('<') else part
                if part.startswith('<') and '?' in part:
                    w = '[?' + re.sub(r'[^a-zſ]', '', part)[::-1] + ']'
                if carry and out:
                    out[-1] += w
                else:
                    out.append(w)
                    backwards[folio] += part.startswith('<')
                carry = False
    return out, signs, backwards


def fold(w):
    w = unicodedata.normalize('NFD', w.lower().replace('ß', 'ss').replace('ſ', 's'))
    w = re.sub('[^a-z]', '', w).replace('y', 'i').replace('j', 'i').replace('v', 'u').replace('th', 't').replace('dt', 't')
    w = w.replace('ck', 'k').replace('tz', 'z').replace('d', 't').replace('p', 'b').replace('uo', 'u').replace('ue', 'u').replace('ie', 'i').replace('ae', 'a').replace('oe', 'o')
    return re.sub(r'(.)\1+', r'\1', w)


def plain():
    t = (HERE / 'plain-copy.md').read_text(encoding='utf8').split('```')[1]
    t = t[t.index('[= 252r'):] if '[= 252r' in t else t
    t = re.sub(r'\[[^\]?][^\]]*\]|==[^\n]*|\{[^}]*\}|\([^)]*\)', ' ', t)
    t = re.sub(r',,\s*/?\s*(==.*\n)?', '', t)
    return [f for f in (fold(x) for x in re.split(r'[\s/.,;:]+', t)) if f]


if __name__ == '__main__':
    w, signs, back = words()
    doubt = [x for x in w if '?' in x]
    print(len(w), 'words;', signs, 'letter signs;', 'backwards', dict(back), sum(back.values()))
    print('doubtful', len(doubt), doubt, f'{(len(w) - len(doubt)) / len(w):.4f}')
    print('with the 37 slips as holes too', f'{(len(w) - len(doubt) - 37) / len(w):.4f}')
    a, b = [fold(x) for x in w], plain()
    same = lambda y: sum(m.size for m in difflib.SequenceMatcher(None, a, y, False).get_matching_blocks())
    print('plain copy', len(b), 'words; same word in order', same(b), f'{same(b) / len(a):.3f}')
    r = random.Random(1)
    best = []
    for _ in range(5):
        c = b[:]
        r.shuffle(c)
        best.append(same(c))
    print('plain copy in random order, 5 runs', best)
