"""Decode Berkenrode's two letters with the values that the OTHER letters give (standard library only).

key.tsv says for every value in which letters it was found, by setting the cipher against the clear copy of the time
(see the head of key.tsv for the letter labels), and who took it. A value found only in the letter being decoded is not
used. 8 Aug 1756 is decoded, as in #4457, with the values of the two key-source letters only (1755nov = 13 Nov 1755,
1756feb = 12 Feb 1756), so its count stays that of the held-out test. 19 Oct 1755 is decoded with every value of
key.tsv (it gives none itself), including the 404 values added on 27-28 Dec 2026.

Units. 1756aug: the units of 1756aug_words.tsv, one per clear word or group of clear words of the clerk's copy (one
group may stand for a phrase, several groups for one word). 1755oct: no clear copy, so each group is a unit, except
that a run of unmarked groups 1-240 (the letter section, which spells) is one unit.

A unit is given by the key when every group in it has a value and the values match the clerk's words by rule 3 of the
written test of 25 Dec 2026 (spelling folded; a value of 4 letters or more may stand for an inflected form of its
stem; short words exact). In 1755oct a unit is given when its group has a value (there is nothing to compare with).

Doubtful shapes (? in the transcription; every shape the image allows is listed in DOUBT, as written down on 25 Dec 2026
before any decode). A doubtful group has a value only when exactly one of its shapes has one (the context rule of
26 Dec 2026); it is left out of the image-only count and shown in { } in the 1755oct reading.

    python decode.py            writes 1756aug_decryption.txt, 1755oct_decryption.txt, 1756aug_reading.md, 1755oct_reading.md,
                                1755oct_values.tsv
    python decode.py --check    exits 1 if any of them is not this output; prints the counts
"""
import re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
LETTERS = ['1756aug', '1755oct']
LETTER_SECTION = re.compile(r'n(\d+)$')
KEY_SOURCES = {'1756aug': {'1755nov', '1756feb'}}        # 8 Aug 1756: the key of the held-out test only
SINGLE_COPY = {'1755jul24', '1755jul27', '1755mar16', '1755jun05', '1755feb13'}    # letters transcribed once (shown apart in the counts)
DOUBT = {'c322': ['c322', 'c332'], 's313': ['s313', 's323'], 'd600': ['d600', '1600', 's600'],
         's11': ['s11', 's13', 's15']}


def rows(name):
    return [l.rstrip('\n').split('\t') for l in (HERE / name).read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')]


def key_rows(letter):
    """[(group, value, letters, source)] usable for `letter`: found in at least one letter other than `letter`
    (for 1756aug: in one of its KEY_SOURCES)."""
    out = []
    for g, v, found, src in rows('key.tsv')[1:]:
        f = set(found.split())
        if (f & KEY_SOURCES[letter]) if letter in KEY_SOURCES else (f - {letter}):
            out.append((g, v, f, src))
    return out


def key(letter):
    """group -> value, from the rows found in at least one letter other than `letter`."""
    return {g: v for g, v, _, _ in key_rows(letter)}


def transcription(letter):
    """[(line label, [group as written])]; '-' after a group = inflected form, '?' = doubtful shape."""
    out, side, n = [], '', 0
    for l in (HERE / f'{letter}_transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('# scan'):
            side, n = l[7:].strip(), 0
        elif l.strip() and not l.startswith('#'):
            n += 1
            out.append((f'{side}.{n:02d}', l.split()))
    return out


def bare(g):
    return g.replace('?', '').rstrip('-')


def groups(letter):
    return [g for _, line in transcription(letter) for g in line]


def is_letter(g):
    m = LETTER_SECTION.match(bare(g))
    return bool(m) and int(m.group(1)) <= 240


# ---- rule 3 of the 25 Dec test (code of PROTOCOL_A2_test.md, unchanged) ----
def norm(w):
    w = ''.join(ch for ch in unicodedata.normalize('NFKD', w) if not unicodedata.combining(ch))
    w = w.lower().replace('ij', 'y').replace('ÿ', 'y')
    w = re.sub('[^a-z0-9]', '', w)
    w = w.replace('ae', 'a').replace('ph', 'f').replace('th', 't').replace('ck', 'k')
    w = w.replace('c', 'k').replace('f', 'v').replace('s', 'z')
    w = re.sub(r'(.)\1+', r'\1', w)
    w = re.sub(r'dt$', 't', w); w = re.sub(r'd$', 't', w)
    return w


def alternatives(v):
    out = []
    for a in v.split('/'):
        a = a.strip()
        if '(' in a:
            out += [re.sub(r'\s*\([^)]*\)\s*', ' ', a).strip(), re.sub(r'[()]', '', a).strip()]
        elif a:
            out.append(a)
    return out


def stem(p):
    for e in ('en', 'n', 'e', 't'):
        if p.endswith(e) and len(p) - len(e) >= 3:
            return p[:-len(e)]
    return p


def word_match(p, w):
    if p == w:
        return True
    if len(p) < 4:
        return False
    s = stem(p)
    return w.startswith(s) or w.startswith('ge' + s) or p in w


def given(values, clear):
    """values: one value per group; clear: the clerk's words. True when the joined values match the joined words."""
    if not clear or any(v is None for v in values):
        return False
    w = norm(''.join(clear.split()))
    for combo in combos([alternatives(v) for v in values]):
        p = norm(''.join(''.join(a.replace('-', '').split()) for a in combo))
        if p and word_match(p, w):
            return True
    return False


def combos(lists):
    if not lists:
        yield []
        return
    for a in lists[0]:
        for rest in combos(lists[1:]):
            yield [a] + rest


def units(letter):
    """[(group indices, clerk's words or '')]"""
    if letter == '1756aug':
        return [([int(x) for x in g.split()] if g != '-' else [], c) for g, c in rows('1756aug_words.tsv')[1:]]
    g, out = groups(letter), []
    for i, x in enumerate(g):
        if is_letter(x) and out and out[-1][0] and is_letter(g[out[-1][0][-1]]) and out[-1][0][-1] == i - 1:
            out[-1][0].append(i)
        else:
            out.append(([i], ''))
    return out


def value(g, K):
    """The key's value; for a doubtful shape, the value of the only shape that has one (else None)."""
    if is_letter(g):
        return None
    if '?' in g:
        vals = {K[x] for x in DOUBT[bare(g)] if x in K}
        return vals.pop() if len(vals) == 1 else None
    return K.get(bare(g))


def judged(letter):
    """[(indices, clerk words, values, state)]; state: given | other (all valued, the clerk has another word) |
    open (a group without value) | added (clerk's word with no group)"""
    K, g, out = key(letter), groups(letter), []
    for idx, clear in units(letter):
        vals = [value(g[i], K) for i in idx]
        if not idx:
            st = 'added'
        elif letter == '1755oct':
            st = 'given' if all(v is not None for v in vals) else 'open'
        elif given(vals, clear):
            st = 'given'
        elif all(v is not None for v in vals):
            st = 'other'
        else:
            st = 'open'
        out.append((idx, clear, vals, st))
    return out


def decryption(letter):
    K = key(letter)
    return ''.join(f'{lab}\t' + '  '.join(f'{x}={value(x, K) or "[?]"}' for x in line) + '\n'
                   for lab, line in transcription(letter))


def shown(v):
    return alternatives(v)[0]


def reading(letter):
    """The reading: a unit given by the key in the key's form; any other unit in [ ]: the clerk's words (1756aug) or
    [...] (1755oct, no clear copy). A clerk's word with no group is in { }."""
    words = []
    for idx, clear, vals, st in judged(letter):
        if st == 'given':
            words.append(' '.join(shown(v) for v in vals))
        elif st == 'added':
            words.append('{' + clear + '}')
        elif letter == '1756aug':
            words.append('[' + clear + ']')
        else:
            words.append('[...]')
    return words


HEAD = {
    '1756aug': '# Berkenrode, Compiègne, 8 August 1756 (1.10.29 inv. 4266, scans 15 right, 16 left). Written by decode.py.\n'
               '# Plain words: given by the values of the letters of 13 Nov 1755 and 12 Feb 1756, in the key\'s form (stem, code spelling).\n'
               '# [words]: not given by those values; the words are the clerk\'s, from the clear copy of the time (1756aug_clear_copy.txt).\n'
               '# {words}: in the clerk\'s copy with no group in the cipher. The letter is read in full through that copy.\n',
    '1755oct': '# Berkenrode to Steyn, 19 October 1755 (1.10.29 inv. 4241, scans 5 right, 6 left). Written by decode.py.\n'
               '# No clear copy is known; this is a decode, not a reading. Lines as in 1755oct_transcription.txt (a unit stands on the line of its first group).\n'
               '# Plain words: given by the values of the other letters (key.tsv), in the key\'s form (stem, code spelling).\n'
               '# {word}: a doubtful shape that the context rule of 26 Dec 2026 settles (only one shape the image allows has a value); not in the image-only count.\n'
               '# [...]: a word group with no value. [nL]: a run of n letter-section groups (a spelled name or word), open. [?]: a doubtful shape with no value.\n'
               '# Who took each value: 1755oct_values.tsv.\n',
}


def reading_1755oct():
    """Line by line, with the marks of HEAD['1755oct']."""
    K, g, lines = key('1755oct'), groups('1755oct'), transcription('1755oct')
    line_of = [lab for lab, line in lines for _ in line]
    out, side = {}, None
    for idx, clear, vals, st in judged('1755oct'):
        first = g[idx[0]]
        if is_letter(first):
            w = f'[{len(idx)}L]'
        elif st == 'given':
            w = '{' + shown(vals[0]) + '}' if '?' in first else shown(vals[0])
        else:
            w = '[?]' if '?' in first else '[...]'
        out.setdefault(line_of[idx[0]], []).append(w)
    text = []
    for lab, _ in lines:
        s, n = lab.split('.')
        if s != side:
            text.append(f'\n## scan {s}\n')
            side = s
        text.append(f'{n}  ' + ' '.join(out.get(lab, [])))
    return '\n'.join(text) + '\n'


def reading_text(letter):
    if letter == '1755oct':
        return HEAD[letter] + reading_1755oct()
    w = reading(letter)
    return HEAD[letter] + '\n' + '\n'.join(' '.join(w[i:i + 14]) for i in range(0, len(w), 14)) + '\n'


def values_1755oct():
    """scan, line, group, value, who took it, tier (one row per group)."""
    src = {g: (s, f) for g, v, f, s in key_rows('1755oct')}
    K = key('1755oct')
    out = ['scan\tline\tgroup\tvalue\tsource\ttier']
    for lab, line in transcription('1755oct'):
        sd, n = lab.split('.')
        for x in line:
            v = value(x, K)
            if is_letter(x):
                row = ('', '', 'letter section')
            elif v is None:
                row = ('', '', 'doubtful shape, no value' if '?' in x else 'no value')
            else:
                b = bare(x) if bare(x) in src else [y for y in DOUBT.get(bare(x), []) if y in src][0]
                s, f = src[b]
                tier = 'context (doubtful shape, one shape valued)' if '?' in x else \
                       ('single-copy letter' if f <= SINGLE_COPY else 'image')
                row = (shown(v), s, tier)
            out.append('\t'.join((sd, str(int(n)), x) + row))
    return '\n'.join(out) + '\n'


def counts(letter):
    J = judged(letter)
    c = {k: sum(1 for j in J if j[3] == k) for k in ('given', 'other', 'open', 'added')}
    cw = {k: sum(len(j[1].split()) for j in J if j[3] == k) for k in c}
    ng = len(groups(letter))
    valued = sum(1 for x in groups(letter) if value(x, key(letter)) is not None)
    doubt = sum(1 for j in J if j[3] == 'given' and any('?' in groups(letter)[i] for i in j[0]))
    return c, cw, ng, valued, doubt


def tiers_1755oct():
    rows_ = [l.split('\t') for l in values_1755oct().splitlines()[1:]]
    t = {}
    for r in rows_:
        t[r[5]] = t.get(r[5], 0) + 1
    return t


def main():
    files = {}
    for x in LETTERS:
        files[f'{x}_decryption.txt'] = f'# group=value with the values of the other letters (decode.py); [?] = no value\n' + decryption(x)
        files[f'{x}_reading.md'] = reading_text(x)
    files['1755oct_values.tsv'] = values_1755oct()
    ok = True
    for name, text in files.items():
        if '--check' in sys.argv:
            same = (HERE / name).read_text(encoding='utf-8') == text
            print(f'{name}: matches decode.py output: {same}')
            ok &= same
        else:
            (HERE / name).write_text(text, encoding='utf-8')
    for x in LETTERS:
        c, cw, ng, valued, doubt = counts(x)
        print(f'{x}: {ng} groups, {valued} with a value; units {c}; clerk\'s words per state {cw}; given units resting on a doubtful group: {doubt}')
    t = tiers_1755oct()
    n = len(groups('1755oct'))
    img = t.get('image', 0) + t.get('single-copy letter', 0)
    ctx = img + t.get('context (doubtful shape, one shape valued)', 0)
    print(f'1755oct by group: image only {img} of {n} ({img / n:.1%}); with context {ctx} ({ctx / n:.1%}); '
          f'without the values of single-copy letters {t.get("image", 0)} ({t.get("image", 0) / n:.1%}); {t}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
