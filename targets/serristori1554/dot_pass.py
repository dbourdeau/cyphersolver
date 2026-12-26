"""Replay checked marks on 193v and compare selected word frames with key permutations.

Run with python3 -B dot_pass.py [--write] in the target folder. The base replay
and its language score stay separate. All locations count figures from 1 in the
written row, even if its first digit ends a unit begun on the previous row.
"""
from itertools import permutations
from pathlib import Path
import hashlib
import re
import sys
import unicodedata

import replay
from decoder import load_key, text_of

D = replay.ROOT
sys.path.insert(0, str(D.parents[1] / 'docs'))
from _check_reading import lexicon

B = load_key(D / 'key_B.txt')
MARKED = {'4': 'pu', '8': 'so', '9': 'su', '10': 'tu'}

# A dot is recorded as ^ after the group. Only these local cuts are changed.
# 03 is disputed independently and is left open in the new cut on L11.
CUTS = {
    (1, 76): '4^ 71 75 16',
    (9, 84): '10^',
    (11, 46): '409 72 708',
    (11, 74): '82 13 03 97 9^ 41',
    (13, 42): '4^ 30 89 205',
    (13, 80): '8^',
    (15, 19): '10^',
    (20, 64): '9^',
    (21, 72): '8^',
}



# Checked dot mark on 193r (9^ = su on L11, already in CHECKS below) plus the two key_B
# polyphone choices for 17 = da (a|da in key_B.txt) on L14 (Giordano) and L18 (da).
# L20 (10^ on efetuassi) stays unmarked: blind inspection placed the dot on the preceding 6.
CUTS_193R = {
    (11, 74): '9^',
    (14, 28): '17=da',
    (18, 27): '17=da',
}

def read_codes(codes, marked=MARKED):
    result = []
    for sign in codes.split():
        if '=' in sign:
            code, value = sign.split('=', 1)
            assert value in B[code].split('|'), (code, value)
            result.append((code, value))
            continue
        code = sign.rstrip('^')
        if sign.endswith('^'):
            value = marked[code]
        elif code in {'03', '409', '708'}:
            value = None
        else:
            value = B[code]
            assert '|' not in value, (code, value)
        result.append((code, value))
    return result


def sources():
    def read(file):
        return dict(s.replace('y', '9').split() for s in (D/file).read_text(encoding='utf-8').splitlines()
                    if s.strip() and not s.startswith('#'))
    data = read('transcription.txt')
    data.update({'1552:' + k: v for k,v in read('gloss_1552.txt').items()})
    return data


def revised():
    data = sources()
    rows, old, offsets = [], [], {}
    stream = ''
    for label, units in replay.decipher():
        if label.startswith('193v:'):
            offsets[int(label[-2:])] = len(stream)
            stream += data[label]
            old.extend(units)
    # Replace spans only between existing unit boundaries, downstream first.
    positions = {0:0}
    pos = 0
    for i, (code, _) in enumerate(old, 1):
        pos += len(code)
        positions[pos] = i
    assert ''.join(c for c,_ in old) == stream
    # Apply the gloss reading consistently, even at damaged passages.
    # Do not let the language model select this alternative occurrence by occurrence.
    assert 'lo' in B['96'].split('|')
    new = [(c, 'lo' if c=='96' else v) for c,v in old]
    upper = len(stream)
    for (line, start), codes in sorted(CUTS.items(), reverse=True):
        a = offsets[line] + start - 1
        repl = read_codes(codes)
        digits = ''.join(c for c,_ in repl)
        b = a + len(digits)
        assert b <= upper and digits == stream[a:b], (line, start, digits)
        new[positions[a]:positions[b]] = repl
        upper = a
    assert ''.join(c for c,_ in new) == stream
    i = pos = 0
    for line in offsets:
        end = offsets.get(line+1, len(stream))
        units = []
        while pos < end:
            units.append(new[i])
            pos += len(new[i][0])
            i += 1
        rows.append((f'193v:L{line:02}', units))
    return rows


def validate_pairs(rows, path):
    # Use the original validator's convention of separating the alternatives
    # of polyphonic units. The only replaced leaf is the verso.
    verso = dict(rows)
    lines = ['# model: it-cinquecento', '# source: all five folios, with revised 193v']
    for label, original in replay.decipher():
        for code, value in verso.get(label, original):
            sign = f'{code}={value}' if '|' in B.get(code,'') else code
            lines.append(f"{sign}\t{value if value is not None else '?'}")
    path.write_text('\n'.join(lines)+'\n',encoding='utf-8')


def mechanical():
    return [(label, [[unit] for unit in units]) for label,units in revised()]

def revised_folio(folio, cuts):
    data = sources()
    rows, old, offsets = [], [], {}
    stream = ''
    for label, units in replay.decipher():
        if label.startswith(folio + ':'):
            offsets[int(label[-2:])] = len(stream)
            stream += data[label]
            old.extend(units)
    positions = {0: 0}
    pos = 0
    for i, (code, _) in enumerate(old, 1):
        pos += len(code)
        positions[pos] = i
    assert ''.join(c for c, _ in old) == stream
    assert 'lo' in B['96'].split('|')
    new = [(c, 'lo' if c == '96' else v) for c, v in old]
    upper = len(stream)
    for (line, start), codes in sorted(cuts.items(), reverse=True):
        a = offsets[line] + start - 1
        repl = read_codes(codes)
        digits = ''.join(c for c, _ in repl)
        b = a + len(digits)
        assert b <= upper and digits == stream[a:b], (folio, line, start, digits)
        new[positions[a]:positions[b]] = repl
        upper = a
    assert ''.join(c for c, _ in new) == stream
    i = pos = 0
    for line in offsets:
        end = offsets.get(line + 1, len(stream))
        units = []
        while pos < end:
            units.append(new[i])
            pos += len(new[i][0])
            i += 1
        rows.append((f'{folio}:L{line:02}', units))
    return rows


def revised_193r():
    return revised_folio('193r', CUTS_193R)


def mechanical_193r():
    return [(label, [[unit] for unit in units]) for label, units in revised_193r()]



# Seed readings, separate from the checks. The 4^ seed is a restoration in
# context, unlike the interlinear glosses. The first frame deliberately retains
# the failed spelling. Positions and word boundaries were selected in context.
SEEDS = [
    ('193r', 4, 58, '4^ 30 89'),
    ('193r', 9, 42, '57 42 8^ 56'),
    ('1552', 3, 5, '9^ 41'),
    ('1552', 1, 68, '10^ 45 89'),
]
CHECKS = [
    ('193v', 1, 76, '4^ 71 75 16 54 30 62'),
    ('193v', 13, 42, '4^ 30 89'),
    ('193v', 11, 37, '29 87 8^'),
    ('193v', 13, 72, '92 64 25 42 8^'),
    ('193v', 18, 80, '70 87 8^'),
    ('193v', 21, 72, '8^ 43'),
    ('193r', 11, 74, '9^ 12'),
    ('193v', 11, 82, '9^ 41'),
    ('193v', 20, 64, '9^ 41'),
    ('193r', 20, 18, '90 46 10^ 29 60 83'),
    ('193r', 24, 20, '10^ 45 89'),
    ('193v', 9, 80, '90 46 10^ 29 42 83'),
    ('193v', 15, 13, '34 65 46 10^ 29 59'),
]


def contexts(path, pool):
    """Check the two new values outside their fitting sites against Canestrini.
    The printed text has confine rather than the cipher's confino. Count the stem,
    but also give the exact form. Count across the book including its appendices.
    """
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '0c0687a72533299d5e010e196ab04cbad34a91031f618cd764f8708bc60a749d'
    t = unicodedata.normalize('NFD', raw.decode().lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = ' ' + re.sub('[^a-z]+', ' ', re.sub(r'-\s+', '', t)).replace('v','u') + ' '
    # Fixed flanks in the written figures. Underscores stand for the
    # marked syllables. Words are not respelled to improve their frequency.
    frames = [
        ('4','193v:L13',32,'43 30 58 13 89 4^ 30 89 205','in questo _nto che'),
        ('9','193r:L11',70,'10 85 9^ 12 92 30 73 98','in _l confino'),
        ('9','193v:L20',64,'9^ 41 23 30 17 89','_o mandato'),
    ]
    data = sources()
    def count(phrase):
        if phrase.endswith('confino'):
            return t.count(' '+phrase[:-1])
        return t.count(' '+phrase+' ')
    for code, label, start, codes, phrase in frames:
        digits = codes.replace(' ','').replace('^','')
        assert data[label][start-1:].startswith(digits)
        literal = phrase.replace('_', MARKED[code])
        offset = 0
        for sign in codes.split():
            vals = [MARKED[code]] if '^' in sign else B[sign].split('|')
            # These are fixed flanks, not a search over alternative spellings.
            raw_phrase = literal.replace(' ','')
            found = [v for v in vals if raw_phrase.startswith(v,offset)]
            assert len(found)==1, (label, sign, found)
            offset += len(found[0])
        assert offset==len(raw_phrase)
        print(label,start,literal,'exact',t.count(' '+literal+' '),'test',count(literal),
              'matching swaps',sorted(v for v in pool-{MARKED[code]} if count(phrase.replace('_',v))))
    for code, value in [('4','pu'),('9','su')]:
        scores = {v:sum(bool(count(phrase.replace('_',v))) for c,_,_,_,phrase in frames if c==code)
                  for v in pool}
        actual = scores.pop(value)
        print('phrase controls',code,value,actual,'best other',max(scores.values()),
              'ties or better',sum(n>=actual for n in scores.values()),'of',len(scores))
    for phrase in ('in questo punto','in questo punto che','in sul confine','suo mandato',
                   'fino a qui','comparso qui uno','il mandato del cardinal'):
        print(phrase,t.count(' '+phrase+' '))


def fixed_values(words, data):
    # 96 from the interlinear gle lo, checked on seven other forms before
    # applying it to loghi, haverlo and the two instances of l'ordine.
    # 63 = ve (already in B) is checked away from mover.
    frames = {
        '96': ('lo', [
            ('193r',10,3,'96 6'), ('193r',14,16,'25 20 96'),
            ('193v',6,11,'18 42 96'), ('193v',8,26,'96 95'),
            ('193v',10,11,'56 12 96'), ('193v',11,31,'58 12 96'),
            ('193v',12,77,'29 51 98 96')]),
        '63': ('ve', [
            ('193v',6,43,'63 6'), ('193v',8,42,'29 63 42 86 59'),
            ('193v',18,43,'63 42 27'), ('193v',11,13,'84 29 63 13 83')]),
    }
    assert data['1552:L03'][30:38]=='51499692'
    pool = {v.replace('v','u') for vs in B.values() for v in vs.split('|')
            if v.islower() and len(v) in (1,2)}
    for code,(value,rows) in frames.items():
        forms = []
        for f,line,i,codes in rows:
            assert data[f'{f}:L{line:02}'][i-1:].startswith(codes.replace(' ',''))
            vs = ['_' if c==code else B[c] for c in codes.split()]
            assert all('|' not in v for v in vs)
            forms.append(''.join(vs).replace('v','u'))
        def scores(v):
            return [form.replace('_',v) in words for form in forms]
        target = value.replace('v','u')
        hits = sum(scores(target))
        others = {v:sum(scores(v)) for v in pool-{target}}
        print('fixed',code,value,[form.replace('_',target) for form in forms],
              hits,'of',len(forms),'best other',max(others.values()),'ties or better',
              sorted(v for v,s in others.items() if s>=hits),'of',len(others))
    print('lexical support', {w:words.get(w,0) for w in
          ('loghi','hauerlo','ordine','mouer','potrebe','potrebono','mandato')})


def controls(corpus=None):
    words = lexicon('it')
    assert words
    data = sources()
    fixed_values(words,data)
    for f,line,j,codes in SEEDS + CHECKS:
        digits = codes.replace(' ','').replace('^','')
        assert data[f'{f}:L{line:02}'][j-1:].startswith(digits), (f,line,j,codes)

    def word(row, table):
        return ''.join(v for _,v in read_codes(row[3],table))

    def score(table, selected=CHECKS):
        return sum(word(r,table) in words for r in selected)

    for r in SEEDS + CHECKS:
        w = word(r,MARKED)
        print('seed' if r in SEEDS else 'check', *r, '->', w, 'lexicon', words.get(w,0))
    values = tuple(MARKED.values())
    shuffles = [dict(zip(MARKED,p)) for p in permutations(values) if p != values]
    # Also collapse exact repeats (e.g. suo) so they cannot inflate the test.
    strict = [r for r in CHECKS if r[:3] != ('193r',24,20)]  # extra figure in one reading, 00 in another
    for label,rows in [('sites',CHECKS), ('two complete witnesses',strict),
                       ('distinct forms',list({word(r,MARKED):r for r in CHECKS}.values()))]:
        real = score(MARKED,rows)
        null = [score(k,rows) for k in shuffles]
        print(label, real, '/',len(rows), 'best other',max(null),'ties or better',
              sum(n>=real for n in null),'of', len(null))
    print('permutations tying or beating the proposed values', [k for k in shuffles if score(k)>=score(MARKED)])
    pool = set(values) | {v for value in B.values() for v in value.split('|')
                          if len(v)==2 and v.islower()}
    if corpus:
        contexts(corpus, pool)
    for code,value in MARKED.items():
        rows = [r for r in CHECKS if code+'^' in r[-1].split()]
        real = score(MARKED,rows)
        others = {v:score({**MARKED,code:v},rows) for v in pool-{value}}
        print('single swap',code,value,real,'/',len(rows),'other values matching or beating it',
              sorted(v for v,s in others.items() if s>=real),'of',len(others))


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--pairs',type=Path,help='write all five folios as pairs for docs/_validate.py')
    parser.add_argument('--corpus',type=Path,help='Canestrini, Legazioni, Internet Archive bub_gb_eAY_I94htiwC, djvu.txt')
    args = parser.parse_args()
    controls(args.corpus)
    rows = revised()
    if args.pairs:
        validate_pairs(rows, args.pairs)
    out = ''.join(f'{label} {text_of(units)}\n' for label,units in rows)
    path = D / 'marked_193v.txt'
    if args.write:
        path.write_text(out, encoding='utf-8')
    assert path.read_text(encoding='utf-8') == out
    rows_r = revised_193r()
    out_r = ''.join(f'{label} {text_of(units)}\n' for label, units in rows_r)
    path_r = D / 'marked_193r.txt'
    if args.write:
        path_r.write_text(out_r, encoding='utf-8')
    assert path_r.read_text(encoding='utf-8') == out_r
    flat = [u for _,row in rows for u in row]
    print(len(rows),'rows,',len(flat),'units,',sum(v is None for c,v in flat),'unvalued,',
          sum(len(c) for c,v in flat if v is not None),'of',sum(len(c) for c,v in flat),'figures assigned')
