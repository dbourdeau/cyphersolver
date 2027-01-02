"""Rebuild all copies, strict readings and whole-wire denominators. No network."""
from pathlib import Path
import hashlib
import json
import re
import sys

D = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.json', transcription='texts/*/tape.txt', reading='texts/*/division.txt')


def read(p):
    return p.read_text(encoding='utf-8')


key = json.loads(read(D/'key.json'))
docs = sorted((D/'texts').iterdir(), key=lambda n: int(n.name[1:]))
letters = key['letters']
table = {**letters, **dict.fromkeys(key['dividers'], '/')}
assert set(letters).isdisjoint(key['dividers'])


def copies(n):
    pages = {}
    for line in read(n/'tape.txt').splitlines():
        if line.startswith('@'):
            name = line[1:]
            assert name not in pages
            pages[name] = []
        elif not line.startswith('#'):
            for g in line.split():
                assert re.fullmatch(r'[0-9?]{4}', g)
                pages[name].append(g)
    return pages


def primary(n):
    return [p for g in next(iter(copies(n).values())) for p in (g[:2], g[2:])]


def segments(n):
    for v in read(n/'division.txt').split():
        if v in ('.', ','):
            yield '', 'punctuation', v
        elif v.strip('/') == '':
            yield v, 'divider', ''
        elif '=' in v:
            raw, proposal = v.split('=')
            yield raw.lower().strip('_'), 'hole', '[?'+proposal+']' if proposal else '[…]'
        elif v.startswith('~'):
            yield v[1:].lower(), 'excluded', '['+v[1:]+']'
        else:
            assert len(v) > 1 and v.isalpha()
            yield v.lower(), 'literal', v


def audit(write=False):
    def check(path, rows):
        text = '\n'.join(rows)+'\n'
        if write:
            path.write_text(text, encoding='utf-8')
        else:
            assert read(path) == text, path
    ledger = ['doc\tfirst_pair\tlast_pair\tstatus\tpairs\tmechanical\treading']
    validation = ['# model: ru-caw', '# source: all primary pairs in decode.tsv, including gaps and dividers']
    counts = {}
    for n in docs:
        grid = ['page\tgroup\tciphertext\tfirst\tsecond\tmechanical']
        for label, groups in copies(n).items():
            for i, g in enumerate(groups, 1):
                a, b = [table.get(p, '['+p+']') for p in (g[:2], g[2:])]
                grid.append('\t'.join([label, str(i), g, a, b, a+b]))
        check(n/'decode.tsv', grid)
        pairs = primary(n)
        raw = ''.join(table.get(p, '?') for p in pairs)
        validation.extend(p+'\t'+letters.get(p, '?') for p in pairs)
        validation.append('end\t?')
        words, exact, pos, held, chars = 0, 0, 0, 0, 0
        ru = []
        test = key['test']
        for src, status, shown in segments(n):
            end = pos+len(src)
            assert raw[pos:end] == src, (n.name, pos, src, raw[pos:pos+22])
            if status not in ('punctuation', 'divider'):
                words += 1
                if status == 'literal':
                    exact += 1
                    chars += len(src)
                    held += n.name == test['document'] and pos >= (test['first_group']-1)*2
                span = [str(pos+1), str(end)] if src else ['-', '-']
                ledger.append('\t'.join([n.name, *span, status, ' '.join(pairs[pos:end]) or '-', src or '-', shown]))
            if shown:
                ru.append(shown)
            pos = end
        assert pos == len(raw)
        line = re.sub(r' +([,.])',r'\1',' '.join(ru)).replace('. ','.\n')
        en = read(n/'en.txt').strip()
        for mark in ('[…]', '[?', '['):
            assert en.count(mark) == line.count(mark), (n.name,mark,line,en)
        clear = ['⟨'+s[2:]+'⟩' for s in read(n/'tape.txt').splitlines() if s.startswith('# ')][1:]
        assert len(clear) == 2
        for lang, text in [('reading',line),('translation',en)]:
            check(n/(lang+'.txt'), [clear[0],text,clear[1]])
        print(n.name, len(pairs)//2, 'groups,', sum(c.isalpha() for c in raw), 'letters,',
              raw.count('/'), 'dividers,', raw.count('?'), 'open pairs,', exact, 'of', words,
              'estimated words,', words-exact, 'holes,', chars, 'strict letters,', held, 'withheld words')
        counts[n.name] = exact, words
    check(D/'words.tsv', ledger)
    check(D/'validation.tsv', validation)
    if not write:
        o = json.loads(read(D/'profile.json'))['outcome']
        assert set(counts) == {t['doc'] for t in o['texts']}
        for t in o['texts']:
            a,b = counts[t['doc']]
            assert (b,b-a,round(a/b,6)) == (t['cipher_words'],t['holes'],t['read_share'])
        all_a,all_b = map(sum,zip(*counts.values()))
        assert (all_a,all_b) == (44,85)
        counted = [counts[t['doc']] for t in o['texts'] if t.get('state') != 'decoded, not read']
        a,b = map(sum,zip(*counted)) if counted else (all_a,all_b)
        assert round(a/b,6) == o['fraction_read']
        for row in read(D/'SHA256SUMS.txt').splitlines():
            digest, name = row.split('  ',1)
            assert hashlib.sha256((D/name).read_bytes().replace(b'\r',b'')).hexdigest() == digest, name


# docs/_replay.py folds Latin letters only. Use an injective two-letter code.
def latin(c):
    i = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'.index(c)
    return 'ab'[i//16]+'abcdefghklmnopqr'[i%16]


def mechanical():
    return [(n.name, [[(p, latin(letters[p]) if p in letters else None)
                       for p in primary(n) if p not in key['dividers']]]) for n in docs]


def reading():
    audit()
    return {n.name:' '.join(''.join(map(latin,src)) if status=='literal' else
                            ''.join('#' if c=='?' else '##' for c in src)
                            for src,status,_ in segments(n) if status in ('literal','hole','excluded') and src)
            for n in docs}


if __name__ == '__main__':
    audit('--write' in sys.argv)
