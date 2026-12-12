"""Decode Brice Dudout's two blind passes of D.156 / D.164 with the 1635 sheet, through crosswalk.tsv.

usage: python decode.py <D156|D164>   (run from this tools/ folder)

Writes ../<P>_transcription_p1.txt and _p2.txt (the passes rewritten in key1635 labels, line for line) and
../<P>_decryption_p1.txt / _p2.txt (the unedited output of the sheet, one manuscript line per line).
Rules:
  - the sheet is ../../vandergalien/key1635/sheet_extensions.tsv (values used as given);
  - a pass label is rewritten to a key1635 label by ../crosswalk.tsv (scope = pass file or *);
    a label absent from the crosswalk is taken as the key1635 label of the same name;
  - R followed by a vowel token (a e i o u) is the hook with an inscribed vowel: Za Ze Zi Zo Zu (Craig Vander
    Galien's rule; Brice Dudout's rd.py applied it for a e o);
  - marks: X^I, X^T over a group cancel it (Craig's rule from D.153/154); X^8 and X^§ = number mark (the group is
    a numeral, shown as #X), except in D.164, whose pass headers describe ^8 as a looped 8 over the group: there it
    is the sheet's Duplices loop and doubles the value (Villafranca 24.13, hallandose 24.18, correspondencia 28.10);
    X^dup doubles the letter (the consonant of a syllable: xo^8 = llo, 49^8 = rre, en^8 = ell); X^_ = underlined (key1635 label Xunder);
    X< X^ X^caret Xv X: = final-vowel operators a e i u (OPERATORS.md); X^& (a raised ampersand, one of the sheet's
    Nulas) cancels the group like a raised T or I (here: embiar D.156 3.16, mudar 3.10 pass 2); other marks (^o,
    ^w, ^??) are of unknown function and leave the value, shown as {x^m};
  - standalone I, T, & are the sheet's Nulas (shown as nothing); a trailing ? (doubt) is dropped for the lookup
    and the value is shown with a trailing ?;
  - a label with no sheet value is shown as <label>.
"""
import csv, re, sys, os, unicodedata

H = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(H, '..', '..', 'vandergalien', 'key1635')
SRC = os.path.join(H, '..', '..', 'dudout', 'd156_d164')


def norm(v):
    return v


K = {}
for r in csv.DictReader(open(os.path.join(V, 'sheet_extensions.tsv'), encoding='utf-8'), delimiter='\t'):
    K[r['sign']] = r['value']
for r in csv.DictReader(open(os.path.join(V, 'nomenclator.tsv'), encoding='utf-8'), delimiter='\t'):
    K.setdefault(r['sign'], r['value'])

XW = {}
for r in csv.DictReader(open(os.path.join(H, '..', 'crosswalk.tsv'), encoding='utf-8'), delimiter='\t'):
    XW[(r['scope'], r['pass_label'])] = r['key1635_label']

NULLS = {'Ibar', 'Tedge', '&edge'}
FINAL = {'<': 'a', '^': 'e', 'caret': 'e', 'v': 'i', ':': 'u', '%': 'o'}


def lab(x, scope):
    return XW.get((scope, x), XW.get(('*', x), x))


def final(word, vowel):
    if word and word[-1] in 'aeiou':
        return word[:-1] + vowel
    return word + vowel


def parse(f):
    out = []
    for l in open(os.path.join(SRC, f), encoding='utf-8'):
        if l.startswith('#') or '\t' not in l:
            continue
        k, t = l.rstrip('\n').split('\t', 1)
        k = '.'.join(str(int(p)) for p in k.split('.'))
        clear = re.findall(r'(?:CLEAR|CLAIR)\{([^}]*)\}', t)
        t = re.sub(r'(?:CLEAR|CLAIR)\{[^}]*\}', ' |CLEAR| ', t)
        t = re.sub(r'GLOSE\{[^}]*\}', ' ', t)
        out.append((k, t.split(), clear))
    return out


def tok(t, scope):
    """one pass token -> (key1635 label form, value)"""
    doubt = '?' in t
    t = t.replace('?', '')
    if not t:
        return '?', '[?]'
    op = None
    m = re.match(r'^(.+?)(<|v|:|%)$', t)
    if m and m.group(1) in K and m.group(1) not in ('', ) and not t in K:
        t, op = m.group(1), m.group(2)
    parts = t.split('^')
    base, marks = parts[0], parts[1:]
    if base == '' and marks:
        return t, '[?]'
    b = lab(base, scope)
    if '_' in marks:
        b = b + 'under'
        marks = [x for x in marks if x != '_']
    for mk in list(marks):
        if mk in ('', 'caret'):
            op = '^'; marks.remove(mk)
    form = b + ''.join('^' + x for x in marks) + (op or '')
    if b in NULLS and not marks:
        return form, ''
    v = K.get(b)
    if v is None:
        return form, '<' + form + '>'
    if v == '∅':
        v = ''
    if any(x in ('I', 'T', '&') or x.startswith('I') for x in marks):
        return form, '{cancel ' + v + '}'
    if scope.startswith('D164'):
        marks = ['dup' if x == '8' else x for x in marks]
    if any(x in ('8', '§') for x in marks):
        return form, '#' + base
    if 'dup' in marks:
        v = (v + v[-1] if v[0] in 'aeiou' else v[0] + v) if len(v) > 1 else v + v
        marks = [x for x in marks if x != 'dup']
    other = [x for x in marks]
    if op:
        v = final(v, FINAL[op])
    if other:
        return form, '{' + v + '^' + '^'.join(other) + '}'
    return form, v + ('?' if doubt else '')


def run(P):
    for p in ('1', '2'):
        scope = f'{P}_pass{p}'
        rows = parse(f'{P}_transcription_pass{p}.txt')
        T, D = [], []
        for k, toks, clear in rows:
            labs, vals = [], []
            i = 0
            ci = 0
            while i < len(toks):
                x = toks[i]
                if x == '|CLEAR|':
                    labs.append('CLEAR{' + clear[ci] + '}'); vals.append('|CLEAR|'); ci += 1; i += 1; continue
                if lab(x.replace('?', ''), scope) == 'Z' and '^' not in x and i + 1 < len(toks) \
                        and toks[i + 1].replace('?', '').split('^')[0] in ('a', 'e', 'i', 'o', 'u'):
                    f, v = tok('Z' + toks[i + 1], scope)
                    labs.append(f); vals.append(v + ('?' if '?' in x and not v.endswith('?') else '')); i += 2; continue
                f, v = tok(x, scope)
                labs.append(f); vals.append(v); i += 1
            T.append(k + '\t' + ' '.join(labs))
            D.append(k + '\t' + ' '.join(v if v else '~' for v in vals))
        hdr = f'# {P} pass {p} (Brice Dudout, PR #1689) rewritten in key1635 labels by tools/decode.py and ../crosswalk.tsv\n'
        open(os.path.join(H, '..', f'{P}_transcription_p{p}.txt'), 'w', encoding='utf-8').write(hdr + '\n'.join(T) + '\n')
        hdr = (f'# {P} pass {p}: unedited output of the 1635 sheet (vandergalien/key1635) on {P}_transcription_p{p}.txt, '
               'one value per group (~ = null, <x> = no value, {cancel x} = cancelled group, #N = numeral, x? = doubtful sign)\n')
        open(os.path.join(H, '..', f'{P}_decryption_p{p}.txt'), 'w', encoding='utf-8').write(hdr + '\n'.join(D) + '\n')


if __name__ == '__main__':
    run(sys.argv[1])
