"""Rebuild the gloss table, replay every field and measure the marked texts."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
DOCS = {'61-II': 'validation.tsv', '109': '109-validation.tsv', '162': '162-validation.tsv'}
RADIO_139 = ('8530-14', '8530-lwow')
RADIO_140 = ('9546', '9546-lwow')
NEW_WIRES = (*RADIO_140, '9562', '9563', '9579')
WITNESSES = ('8530-37', '8530-38', '61-II-3arm')
NEW = {'88': {71, 286}, '126': {173}}
ADDED = {*NEW, '9559', '8533-14', '8533-5', *RADIO_139, *NEW_WIRES}
DOCS.update({d: None for d in sorted(ADDED - set(NEW_WIRES))} | {d: None for d in NEW_WIRES})
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv, key_additions.tsv', transcription=', '.join(d+'.txt' for d in DOCS),
               reading=', '.join(d+'-ru.md' for d in DOCS))
EXCLUDED_SUMS = {'profile.json', 'NOTES.md', 'PRIOR_ART.md', 'SHA256SUMS.txt'}
# As in trud1920 via kwadrat1921, adapt Russian to the ASCII replay.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split(),
                 strict=True))


def text(name):
    return (HERE/name).read_text(encoding='utf-8')


def rows(name):
    for line in text(name).splitlines():
        if line and not line.startswith('#'):
            yield line.split()


def votes(name):
    for loc, *pairs, eq, letters in rows(name):
        assert eq == '=' and loc.startswith('3.90.') == (name == 'control.txt')
        for pair, letter in zip(pairs, letters, strict=True):
            if letter != '?' and pair.isdigit():
                yield pair, letter


def rebuild():
    counts = defaultdict(Counter)
    for pair, letter in votes('gloss.txt'):
        counts[pair][letter] += 1
    yield 'token\tvalue\tgrade\tobservations'
    for p, c in sorted(counts.items()):
        letter, n = c.most_common(1)[0]
        # The two tentative ф marks belong to the separator 14 20.
        value = letter if p != '14' and n >= 2 and n*2 > sum(c.values()) else '?'
        detail = ','.join(f'{v}={k}' for v, k in c.most_common())
        yield '\t'.join((p, value, 'C' if value != '?' else '-', detail))


def base25():
    return {p: v for p, v, *_ in list(rows('key.tsv'))[1:] if v != '?'}


def additions():
    raw_lines = [l.split('\t') for l in text('key_additions.tsv').splitlines() if l and not l.startswith('#')]
    assert raw_lines[0] == ['token', 'value', 'grade', 'observations', 'attested'], raw_lines[0]
    base_map = {r[0]: r for r in [l.split('\t') for l in text('key.tsv').splitlines()[1:]]}
    out = {}
    for p, v, g, obs, att in raw_lines[1:]:
        assert p in base_map and base_map[p][1] == '?' and base_map[p][3] == obs, (p, base_map.get(p), obs)
        assert g == 'C' and v != '?' and att.strip(), (p, v, g, att)
        out[p] = v
    assert len(out) == 5
    return out


def key():
    return {**base25(), **additions()}


def groups(doc):
    parts = [[]]
    refs = []
    for line in text(doc+'.txt').splitlines():
        if line.startswith('# nr ') and line.endswith('/op'):
            refs.append(line[2:])
            parts.append([])
        elif line.startswith('# break:'):
            assert doc in ('162', '9559', '9563', '61-II-3arm')
            parts.append([])
        elif line and not line.startswith('#'):
            parts[-1].extend(line.split())
    assert refs == (['nr 141/op', 'nr 101/op'] if doc == '109' else [])
    expected_lens = {
        '61-I':[186], '61-II':[100], '61-II-3arm':[82,39], '109':[11,25,12], '162':[108,24,5,6,25],
        '9559':[9,15,162,291,160,38,208,50], '8533-14':[61], '8533-5':[60],
        '88':[100], '126':[67], '8530-14':[105], '8530-lwow':[105], '8530-37':[105], '8530-38':[105],
        '9546':[32], '9546-lwow':[32], '9562':[55], '9563':[30,33], '9579':[45],
    }
    assert list(map(len, parts)) == expected_lens[doc], (doc, list(map(len, parts)))
    fields = [g for part in parts for g in part]
    short = {i:g for i,g in enumerate(fields,1) if len(g) != 5}
    if doc == '8530-37':
        assert short == {5:'4052'}
    elif doc == '126':
        assert short == {67:'971'} and fields[33:35] == ['71499']*2
    elif doc == '9559':
        assert sum(map(len, fields)) == 4640
    else:
        assert short == ({1:'8532', 132:'82'} if doc == '162' else {})
    assert all(re.fullmatch('[0-9?]+', g) for g in fields), (doc, [g for g in fields if not re.fullmatch('[0-9?]+', g)])
    return parts


SINGLES = {0: (3,176), 2: (1,), 3: (1,)}
MASK_162 = {1: [(119,120),(141,144),(149,156),(213,220),(247,250),(263,271)],
            2: [(22,25),(35,42)], 4: [(1,3)], 5: [(1,5),(16,63)]}


def unpaired(digits, known):
    best, widths = [0.0], [0]
    for end in range(1, len(digits)+1):
        single = best[-1] - 2.5
        pair = best[-2] + (1.0 if digits[end-2:end] in known else -0.3) if end >= 2 else -float('inf')
        best.append(max(single, pair))
        widths.append(2 if pair >= single else 1)
    end = len(digits)
    singles = set()
    while end:
        if widths[end] == 1:
            singles.add(end)
        end -= widths[end]
    return singles


def domain_singles(digits, known):
    """Reward assigned pairs, debit four per isolated digit. No letter scores."""
    best = {(0, 0): (0, ())}
    n = len(digits)
    for i in range(n):
        for count in range(4):
            if (i, count) not in best:
                continue
            score, pos = best[i, count]
            for end, single, change in [(i+2, False, int(digits[i:i+2] in known)), (i+1, True, -4)]:
                key_st = end, count + single
                if end <= n and key_st[1] <= 3 and score + change > best.get(key_st, (-999,))[0]:
                    best[key_st] = score + change, pos + ((end,) if single else ())
    choices = [best[i, j] for i in (n, n-1) for j in range(4) if (i, j) in best]
    return set(max(choices, key=lambda x: x[0])[1])


def units(doc, variant=None):
    """Yield source field, pair, literal value and function. No pairing across clear matter."""
    k = key()
    b25 = base25()
    field = 0
    for seg, part in enumerate(groups(doc)):
        if seg and doc in ('9559', '9563', '61-II-3arm'):
            yield field, 'boundary', None, 'break'
        elif seg and doc == '162':
            yield field, '2????' if seg == 4 else 'break', None, 'break'
        elif seg:
            yield field, ('141/op', '101/op')[seg-1], None, 'clear'
        if variant and doc == '109' and seg == 1:
            assert part[23] == '52274'
            part[23] = variant
        nfields = len(part)
        if doc == '162' and seg == 3:
            assert part[-1] == '2????'
            part = part[:-1]
        if doc == '162' and variant == 'alternate':
            if seg == 1:
                assert part[16] == '66401'
                part[16] = '66407'
            if seg == 4:
                assert part[10] == '50144'
                part[10] = '50444'
        if doc == '8533-14' and variant:
            assert part[17] == '58259'
            part[17] = variant
        if doc == '8530-37':
            part[4] = '40?52'
        digits = ''.join(part)
        singles = SINGLES.get(seg, ()) if doc == '162' and variant != 'straight' else ()
        if doc in NEW and variant is None:
            # Keep frozen pair boundaries from the original 25-pair domain fit.
            singles = domain_singles(digits, set(b25))
            assert singles == NEW[doc]
        elif doc in NEW_WIRES or doc == '61-II-3arm':
            singles = unpaired(digits, set(k)) if variant != 'straight' else ()
        elif (doc in ADDED or doc in WITNESSES) and variant != 'straight':
            singles = unpaired(digits, set(b25) | {'14'})
        if doc in RADIO_139 + ('8530-37', '8530-38') and variant != 'straight':
            assert singles == {353}
        origin = [field+j for j,g in enumerate(part,1) for _ in g]
        ps, starts = [], []
        j = 0
        while j < len(digits):
            starts.append(origin[j])
            ps.append(digits[j:j+(1 if j+1 in singles else 2)])
            j += len(ps[-1])
        stops = {j for i in range(len(ps)-1) if ps[i:i+2] == ['14','20'] for j in (i,i+1)}
        punct_1408 = {j for i in range(len(ps)-1) if doc in NEW_WIRES and ps[i:i+2] == ['14','08'] for j in (i,i+1)}
        for i, p in enumerate(ps):
            role = 'text'
            if i in stops:
                role = 'separator'
            elif i in punct_1408:
                role = 'separator?'
            elif doc in RADIO_139 + ('8530-37', '8530-38') and variant != 'straight' and i in (200,201,221,222,262):
                assert ps[200:202] == ['14','08'] and ps[222] == '20' and ps[262] == '00'
                role = 'padding' if i == 262 else 'separator?'
            elif doc in RADIO_140 and i == len(ps) - 1 and p == '00':
                role = 'padding'
            elif doc in ('9563', '9579') and i == len(ps) - 1 and p == '0':
                role = 'padding'
            elif doc in ADDED and i > max(stops, default=len(ps)) and (
                    doc.startswith('8533') or (doc == '9559' and seg == 7)):
                assert not p.strip('0')
                role = 'padding'
            elif doc == '162' and seg == 4 and i >= len(ps)-3:
                assert ps[-3:] == ['??','20','0']
                role = 'end?'
            elif len(p) == 1:
                assert doc in ADDED or doc in WITNESSES or doc == '162' or p == '0'
                role = 'single'
            elif doc == '61-II' and i >= len(ps)-2:
                assert ps[-2:] == ['?4','20']
                role = 'end?'
            yield starts[i], p, k.get(p) if role in ('text','end?','separator?') else None, role
        field += nfields


def raw(doc):
    by_field = defaultdict(list)
    for f, p, v, role in units(doc):
        by_field[f].append((p, v or '·', role))
    yield '# Pairs belong to the field where they start. · = unresolved or break. See the transcription for service text.'
    yield '# field\tgroup\tpairs\toutput\tbreaks'
    for i, g in enumerate((g for part in groups(doc) for g in part), 1):
        if not by_field[i]:
            yield f'{i}\t{g}\t-\t-\tpaired with preceding digit'
            continue
        ps, vs, roles = zip(*by_field[i])
        marks = [f'{p}={role}' for p, role in zip(ps,roles) if role != 'text']
        yield '\t'.join([str(i), g, ' '.join(ps), ''.join(vs), ' '.join(marks) or '-'])


def validation(doc, variant=None, nofig=False, body=False):
    stream = list(units(doc, variant))
    if doc == '61-II-3arm':
        # Only the 82-group Kaspij segment before the break
        brk = next(i for i, u in enumerate(stream) if u[3] == 'break')
        stream = stream[:brk]
    if body and doc == '88':
        stream[-30:] = [(f, p, None, r) for f, p, _, r in stream[-30:]]
    elif body and doc in RADIO_139:
        stream = stream[:223]
    elif body:
        stream = stream[:next(i for i,u in enumerate(stream) if u[1] == '101/op')]
    ps = [u[1] for u in stream]
    mask = set()
    if nofig and doc == '162':
        assert variant != 'straight'
        run, slot = 1, 0
        for i, (_, _, _, role) in enumerate(stream):
            if role == 'break':
                run, slot = run+1, 0
                continue
            slot += 1
            if any(lo <= slot <= hi for lo,hi in MASK_162.get(run, ())):
                mask.add(i)
    elif nofig:
        for seq in (['66 82 66 23','66 20'] if doc == '61-II' else ['66 33 66 39']):
            pat = seq.split()
            start, = [i for i in range(len(ps)) if ps[i:i+len(pat)] == pat]
            mask.update(range(start, start+len(pat)))
    yield '# source: '+doc+'.txt, key.tsv and key_additions.tsv. Use validate_ru.py for Russian.'
    for i, (_, p, v, role) in enumerate(stream):
        yield p+'\t'+('?' if i in mask or (nofig and role == 'end?') else v or '?')


def build_sums():
    lines = []
    for p in sorted(HERE.iterdir()):
        if not p.is_file() or p.name in EXCLUDED_SUMS or p.name.startswith('.'):
            continue
        digest = sha256(p.read_bytes()).hexdigest()
        lines.append(f'{digest}  {p.name}')
    return '\n'.join(lines) + '\n'


def files(build=False):
    def check(name, lines):
        data = '\n'.join(lines)+'\n'
        if build:
            (HERE/name).write_text(data, encoding='utf-8', newline='\n')
        assert text(name) == data, name
    check('key.tsv', rebuild())
    k = key()
    control = list(votes('control.txt'))
    score = sum(k.get(p) == v for p,v in control)
    print('Letter values, control matches, total', len(k), score, len(control))
    assert (len(k),score,len(control)) == (30,45,47)
    for doc in ['61-I', *DOCS, *WITNESSES]:
        check(doc+'-raw.tsv', raw(doc))
        if DOCS.get(doc):
            check(DOCS[doc], validation(doc))
    def plain(doc):
        return ''.join(v or '·' for _,_,v,_ in units(doc))
    join = plain('61-I')[-5:] + plain('61-II')[:6]
    assert join == 'направления'
    print('Across the forms', join)
    eight = '93852 27193 74856 64040 66931 54085 85997 17785 77199 37414'.replace(' ', '')[:-2]
    other = [eight[i:i+2] for i in range(0,len(eight),2)]
    closing = [p for _,p,_,role in units('162') if role == 'text'][-23:]
    closing.insert(16, '--')
    matches = sum(a == b for a,b in zip(other,closing,strict=True))
    assert other[:10] == closing[:10] and matches == 21
    december = '669315995019937111335923405085664040'
    jan = [(p,v) for _,p,v,r in units('9559') if r == 'text'][-19:]
    assert ''.join(v for p,v in jan) == 'команпортбжезинскии'
    assert jan[8][0] == '22' and ''.join(p for p,v in jan[:8]+jan[9:]) == december
    run = [p for f,p,v,r in units('9559') if 187 <= f <= 477][89:140]
    assert ''.join(k.get(p,'·') for p in run) == 'согласнополученноиинструкцииоставляузапортомтридома'
    a, b = (groups(d)[0] for d in RADIO_139)
    assert a[-2:] == b[-2:] == ['85664', '04000']
    c, d = (groups(name)[0] for name in ('8530-37', '8530-38'))
    e = [g for row in rows('9546-5.txt') for g in row]
    assert c[4] == '4052' and c[-2:] == d[-2:] == a[-2:]
    assert len(e) == 21 and e[3] == '3177' and e[-6:] == '50716 64866 33662 03171 93119 31900'.split()
    variants = [(str(i), *row) for i,row in enumerate(zip(a,b,c,d,strict=True),1)
                if len(set(row)) != 1]
    check('8530-variants.tsv', ['field\tstation14\tLwow\tp37\tpp38-39'] +
          ['\t'.join(row) for row in variants])


def segments():
    for doc in DOCS:
        reading_file = text(doc+'-ru.md')
        chunks = re.findall('⟦(.*?)⟧', reading_file, flags=re.S)
        words = [w.strip('.,!?—') for chunk in chunks for w in chunk.split() if w != "—"]
        if doc == '109':
            assert [len(c.split()) for c in chunks] == [4,12,4]
            assert re.findall(r'\bnr [0-9]+/op', reading_file) == ['nr 141/op','nr 101/op']
        roles = ('text','single','break') if doc == '162' or doc in ADDED else ('text',)
        stream = [(p,v) for _,p,v,r in units(doc) if r in roles]
        pos = 0
        for i, ((raw_word, edited), word) in enumerate(zip(rows(doc+'-words.tsv'),words,strict=True),1):
            if raw_word == '-':
                assert (doc,i,word) == ('162',8,'[с?]') or (doc == '9559' and word == '[…]')
                raw_word = ''
            span = stream[pos:pos+len(raw_word)]
            assert raw_word == ''.join(v or '·' for _,v in span), (doc,i,raw_word,span,''.join(v or '·' for _,v in span))
            assert edited == word, (doc,i,edited,word)
            if '[' not in word:
                assert raw_word.isalpha() and raw_word == word.lower(), (doc,i,word)
            pos += len(raw_word)
            yield doc, i, span, word
        assert pos == len(stream), (doc,pos,len(stream))


def mechanical():
    for doc, i, span, _ in segments():
        yield f'{doc}.{i}', [[(p,LATIN.get(v)) for p,v in span]]


def reading():
    out = {}
    for doc, i, span, word in segments():
        if word.startswith('[') and not any('а' <= c <= 'я' for c in word.lower()):
            value = '#' * max(1, sum(len(LATIN[v]) if v else 1 for _,v in span))
        else:
            value = ''.join(LATIN.get(c,c) for c in word.lower())
        out[f'{doc}.{i}'] = value
    return out


def measure(doc):
    words = [w for d,_,_,w in segments() if doc == d]
    sure = [w for w in words if '[' not in w]
    print(doc, len(sure), '/', len(words), *sure)
    return dict(cipher_words=len(words), holes=len(words)-len(sure), read_share=round(len(sure)/len(words),6))


if __name__ == '__main__':
    files('--build' in sys.argv)
    if '--sums' in sys.argv:
        (HERE/'SHA256SUMS.txt').write_text(build_sums(), encoding='utf-8', newline='\n')
        print('Updated SHA256SUMS.txt.')
    if '--build' not in sys.argv and '--sums' not in sys.argv:
        prof = json.loads(text('profile.json'))
        out = prof['outcome']
        assert out['class'] == 'read in part'
        read_in_part_sure = read_in_part_tot = 0
        for d, t in zip(prof['documents'], out['texts'], strict=True):
            doc = d['id']
            if doc.startswith('no. '):  # the messages of more_2026-12 have their own replay
                continue
            gs = [g for part in groups(doc) for g in part]
            m = measure(doc)
            assert d['length']['tokens'] == len(gs) and d['length']['distinct'] == len(set(gs)), doc
            assert t['doc'] == doc and t.items() >= m.items(), (doc, t, m)
            if doc in ('126', '9546'):
                assert d['read'] == 'read in part' and t['state'] == 'read in part'
                read_in_part_sure += m['cipher_words'] - m['holes']
                read_in_part_tot += m['cipher_words']
            else:
                assert d['read'] == 'not read' and t['state'] == 'decoded, not read'
        assert out['fraction_read'] == round(read_in_part_sure / read_in_part_tot, 6)
        assert prof['system']['distinct_symbols'] == len({
            p for doc in DOCS for _,p,_,_ in units(doc) if len(p) == 2 and p.isdigit()})
        sums_checked = set()
        for line in text('SHA256SUMS.txt').splitlines():
            if not line.strip():
                continue
            digest, name = line.split()
            assert name not in EXCLUDED_SUMS, name
            assert sha256((HERE/name).read_bytes()).hexdigest() == digest, name
            sums_checked.add(name)
        expected = {p.name for p in HERE.iterdir() if p.is_file() and p.name not in EXCLUDED_SUMS and not p.name.startswith('.')}
        assert sums_checked == expected, sums_checked ^ expected
        print(f'Counted read-in-part exact words {read_in_part_sure}/{read_in_part_tot} and {len(sums_checked)} manifest hashes verified.')
