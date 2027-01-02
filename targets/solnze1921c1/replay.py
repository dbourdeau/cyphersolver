"""Replay the Russian edition, check the word ledger, then expose the docs/_replay.py interface."""
from pathlib import Path
from collections import Counter
import csv
import json
import hashlib
import re

D = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.json', transcription='texts/*/tape.txt', reading='texts/*/ru.txt')


def read(p):
    return p.read_text(encoding='utf-8')


def tsv(p):
    return list(csv.DictReader(read(p).splitlines(), delimiter='\t'))


key = json.loads(read(D/'key.json'))
ids = key['messages']
paths = {i: D/'texts'/i for i in ids}


def tape(i):
    return [x for line in read(paths[i]/'tape.txt').splitlines() if not line.startswith('#') for x in line.split()]


def suffix(g):
    return g[2:] if len(g) == 4 and g[2:].isdigit() else 'gap'


def decode(g):
    return key['map'].get(suffix(g), '?')


def body(g):
    return g[:-2] if g[-2:] in (['3399', '33'], ['3399', '34']) else g


def clean(g):
    g = body(g)
    return [a[2:] for a, b in zip(g, g[1:]) if len(a) == len(b) == 4 and (a+b).isdigit()]


def check_key():
    word, rows = key['keyword'], key['rows']
    if '?' in key['map'].values():
        assert rows[0] == rows[1] == rows[2] == rows[4] == word[0]+word[:0:-1]
        assert rows[3] == 'хяюы?ьщшчц'
        assert rows[5:] == ['лфутсрпонм']*2 + ['акизжедгвб']*3
    else:
        abc = key['alphabet']
        for a in range(10):
            j = abc.index(word[a-1])
            run = (abc*2)[j:j+10]
            assert rows[a] == run[-1]+run[:-1]
    assert key['map'] == {f'{j:02}': v for j, v in enumerate(''.join(rows))}
    training = {i:tape(i) for i in key['training']}
    for file in D.glob('*_collation.tsv'):
        i=file.name.split('_')[0]
        pairs=tsv(file)
        assert [int(r['slot']) for r in pairs]==list(range(1,len(tape(i))+1))
        for row in pairs:
            for witness in ['NARA','CAW']:
                assert row[witness+'_letter']==decode(row[witness])
        base=[r['NARA'] for r in pairs]
        if '27?1' in base:
            # The Warsaw reading entered the edition after the training counts froze.
            assert base[31]=='27?1' and pairs[31]['CAW']=='2701'
            training[i]=base.copy()
            base[31]=pairs[31]['CAW']
        assert base==tape(i)
    counts = Counter(p for i in key['training'] for p in clean(training[i]))
    cells = tsv(D/'cells.tsv')
    assert {r['AB']:r['sealed'] for r in cells} == key['map']
    assert all(int(r['train_N']) == counts[r['AB']] for r in cells)
    if (D/'receptions.tsv').exists():
        pairs = tsv(D/'receptions.tsv')
        assert [r['US'] for r in pairs] == tape('V02')
        for r in pairs:
            assert decode(r['US']) == r['US literal']
            assert decode(r['Polish consensus']) == r['PL literal']
        both = [r for r in pairs if '?' not in (r['US literal'], r['PL literal'])]
        assert (len(both), sum(r['US literal']==r['PL literal'] for r in both)) == (119, 111)
    for file in sorted(D.glob('*_receptions.tsv')):
        i = file.name.split('_')[0]
        rows = tsv(file)
        prim = [r for r in rows if r['primary_slot'] != '-']
        assert [int(r['primary_slot']) for r in prim] == list(range(1, len(tape(i)) + 1))
        col1, col2 = list(rows[0].keys())[1], list(rows[0].keys())[4]
        assert [r[col1] for r in prim] == tape(i)
        for r in rows:
            if r[col1] != '-':
                assert r['primary_letter'] == decode(r[col1])
            if r[col2] != '-':
                assert r['secondary_letter'] == decode(r[col2])
    return counts


def render(i, counts):
    tape_lines = read(paths[i]/'tape.txt').splitlines()
    head, end = ('⟨'+line[2:]+'⟩' for line in [tape_lines[0],tape_lines[-1]])
    g = tape(i)
    plain = ''.join(map(decode, g))
    grid = ['slot\tgroup\tsuffix\tletter\ttraining']
    for k, x in enumerate(g, 1):
        p = suffix(x)
        grid.append(f'{k}\t{x}\t{p}\t{decode(x)}\t{counts[p]}')
    entries, words = [], []
    pos = 0
    for row in tsv(paths[i]/'division.tsv'):
        token, proposed = row['segment'], row['reading']
        raw = token.lstrip('~')
        stop = pos+len(raw)
        assert plain[pos:stop] == raw, (i, pos+1, token)
        fields = g[pos:stop]
        low = min(counts[suffix(x)] for x in fields)
        if proposed == '!':
            assert fields == ['3399', '33'] or fields == ['3399', '34']
            kind, shown = 'trailer', ''
        elif token.startswith('~'):
            assert proposed.startswith('?')
            kind = 'uncertain'
            guess = proposed[1:].rstrip('.,?')
            shown = ('[?'+guess.replace('_',' ')+']' if guess else '[…]') + proposed[len(guess)+1:]
        else:
            assert proposed.rstrip('.,?').lower() == raw
            if raw in ('тчк','нр','зпт'):
                kind = 'service'
                shown = {'тчк':'.','нр':'№','зпт':','}[raw]
            elif len(raw) < 3:
                kind, shown = 'short', '{'+proposed.rstrip('.,?')+'}'+proposed[len(raw):]
            else:
                assert all(len(x)==4 and x.isdigit() for x in fields) and '?' not in raw
                kind = 'strict' if low >= 2 else 'rare'
                shown = proposed if kind=='strict' else '{'+proposed.rstrip('.,?')+'}'+proposed[len(raw):]
        entries.append((i, pos+1, stop, raw, low, kind, shown or '-'))
        pos = stop
        words.append(shown)
    assert pos==len(g)
    ru = re.sub(r' +([.,])',r'\1',' '.join(words).strip()).replace('..','.')
    en = read(paths[i]/'en.txt').splitlines()
    assert en[0] == head and en[-1] == end
    for sym in ('[…]', '[?'):
        assert ru.count(sym) == '\n'.join(en[1:-1]).count(sym), (i, sym, ru, en)
    return entries, [head,'',ru,'',end], grid


def audit(write=False):
    def emit(p, lines):
        text = '\n'.join(lines)+'\n'
        if write:
            p.write_text(text,encoding='utf-8')
        else:
            assert read(p)==text, p
    counts = check_key()
    ledger = ['doc\tfirst\tlast\tmechanical\tmin_training\tstatus\treading']
    val = ['# model: ru-caw','# source: every aligned field in the edition, in key.json order']
    totals = {}
    tests = json.loads(read(D/'transfer.json'))
    for i in ids:
        entries, ru, grid = render(i, counts)
        emit(paths[i]/'ru.txt', ru)
        emit(paths[i]/'decode.tsv', grid)
        val.extend(suffix(g)+'\t'+decode(g) for g in tape(i))
        val.append('end\t?')
        ledger.extend('\t'.join(map(str,row)) for row in entries)
        n = Counter(row[5] for row in entries)
        credited = n['strict']
        all_words = len(entries)-n['trailer']-n['service']
        totals[i] = credited,all_words,credited+n['rare']
        if i in tests:
            assert tests[i]['clean'] == len(clean(tape(i)))
        print(i, credited, 'strict of', all_words, 'estimated words,',all_words-credited,'holes,',credited+n['rare'],'selected literal')
    emit(D/'words.tsv', ledger)
    emit(D/'validation.tsv', val)
    unread = {r['doc'] for r in json.loads(read(D/'profile.json'))['outcome']['texts'] if r.get('state')=='decoded, not read'}
    all_a,all_b,l = map(sum,zip(*totals.values()))
    assert (all_a,all_b) == (211, 520)
    a = all_a - sum(totals[i][0] for i in unread)
    b = all_b - sum(totals[i][1] for i in unread)
    print('Whole edition',a,'/',b,'holes',b-a)
    if not write:
        o = json.loads(read(D/'profile.json'))['outcome']
        assert [r['doc'] for r in o['texts']] == ids
        expected = round(a/b,6) if b else round(all_a/all_b,6)
        assert o['fraction_read'] == expected
        for r in o['texts']:
            u,v,_ = totals[r['doc']]
            assert (v,v-u,round(u/v,6))==(r['cipher_words'],r['holes'],r['read_share'])
        for line in read(D/'SHA256SUMS.txt').splitlines():
            digest,name = line.split('  ',1)
            assert hashlib.sha256((D/name).read_bytes().replace(b'\r',b'')).hexdigest()==digest,name
    return totals


# docs/_replay.py folds to Latin. Encode Cyrillic bijectively in pairs, avoiding i/j and u/v.
def latin(c):
    n = key['alphabet'].index(c)
    return 'ab'[n//16]+'abcdefghklmnopqr'[n%16]


def mechanical():
    return [(i,[[(suffix(g),latin(decode(g)) if decode(g)!='?' else None) for g in tape(i)]]) for i in ids]


def reading():
    audit()
    result = {i:[] for i in ids}
    for r in tsv(D/'words.tsv'):
        if r['status'] in ('uncertain','trailer','service'):
            word = ''.join('#' if c=='?' else '##' for c in r['mechanical'])
        else:
            word = ''.join(latin(c) for c in r['reading'].lower() if c.isalpha())
        result[r['doc']].append(word)
    return {i:' '.join(words) for i,words in result.items()}


if __name__=='__main__':
    audit()
