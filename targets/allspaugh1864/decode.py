#!/usr/bin/env python3
"""Apply key.tsv to ct/passages.txt and class every word of reading/passages.md by what the signs give.

    python targets/allspaugh1864/decode.py            write decryption/passages.txt, words.tsv and validation.tsv
    python targets/allspaugh1864/decode.py --check    fail if those files differ from what key and transcription give

Classes: signs = every letter given by the signs; A/G rule = the same, with a G told from an A by the rule of shape
(NOTES.md); sense = at least one letter supplied from the sense; not read.
"""
import collections, csv, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
KEY = {r['sign']: r for r in csv.DictReader(open(D / 'key.tsv', encoding='utf-8'), delimiter='\t')}
CLASSES = ('signs', 'A/G rule', 'sense', 'not read')


def letter(sign):
    """(letter or None, how it is written in the decryption)"""
    if sign == '?': return None, '.'
    s = sign.rstrip('+')
    show = '/'.join(KEY[x.rstrip('?')]['letter'] for x in s.split('|')) + ('?' if s.endswith('?') else '')
    sure = '|' not in s and '?' not in s and KEY[s]['counted'] == 'yes'
    return (show, show) if sure else (None, '(' + show + ('' if '|' in s or '?' in s else '?') + ')')


def passages():
    for l in open(D / 'ct' / 'passages.txt', encoding='utf-8'):
        if l[0] == '#': continue
        when, page, clear, body = re.match(r'(.*), page (\d+): ([^{]*)\{(.*)\}', l).groups()
        yield when, page, clear, [g.split() for g in re.split(r' //? ', body)]


def readings():
    text = (D / 'reading' / 'passages.md').read_text(encoding='utf-8')
    return {h.strip(): re.search('‹(.*)›', b, re.S)[1].split() for h, b in re.findall(r'^### (.*)\n([^#]*)', text, re.M)}


def main():
    R = readings(); dec = []; words = []; val = []; T = collections.OrderedDict(); signs = altered = 0
    for when, page, clear, groups in passages():
        W = R[when]; assert len(W) == len(groups), (when, len(W), len(groups))
        dec.append(f'{when}, page {page}: {clear}<' + ' '.join(''.join(letter(s)[1] for s in g) for g in groups) + '>')
        n = T[when] = collections.Counter()
        for w, g in zip(W, groups):
            got = [letter(s)[0] for s in g]; given = ''.join(x or '.' for x in got)
            signs += len(g); altered += sum(s.endswith('+') for s in g)
            plain = re.sub(r'[^A-Z\[\]]', '', w.upper())
            if '...' in w: c = 'not read'
            elif '[' not in w:
                assert plain == given, (when, w, given)
                c = 'A/G rule' if any(s.rstrip('+') == 'TALLL' for s in g) else 'signs'
            else:
                assert re.fullmatch(re.sub(r'\[[A-Z]*\]', '.*', plain), given), (when, w, given)
                c = 'sense'
            n[c] += 1
            words.append('\t'.join([when, page, w if w.startswith('L.') else w.rstrip('.,'), c, given, ' '.join(g)]))
            val += [s.rstrip('+') + '\t' + (x or '?') for s, x in zip(g, got)]
    out = {'decryption/passages.txt': '# The ten passages: decryption. The unedited output of key.tsv. <...> = in cipher; the rest is in clear.\n'
           '# . hidden sign; (A/B) one of these letters; (C?) doubtful. Q always stands so: its value rests on the word it is read in.\n\n' + '\n'.join(dec) + '\n',
           'words.tsv': 'date\tpage\tword\tclass\tgiven by the signs\tsigns\n' + '\n'.join(words) + '\n',
           'validation.tsv': '# model: en-modern\n# source: decode.py: every sign of ct/passages.txt; ? = doubtful or hidden, left out\n' + '\n'.join(val) + '\n'}
    bad = []
    for f, t in out.items():
        p = D / f
        if '--check' in sys.argv: bad += [f] if not p.exists() or p.read_text(encoding='utf-8') != t else []
        else: p.parent.mkdir(exist_ok=True); p.write_text(t, encoding='utf-8')
    print('words', *CLASSES, 'passage', sep='\t')
    for when, n in T.items(): print(sum(n.values()), *(n[c] for c in CLASSES), when, sep='\t')
    n = sum(T.values(), collections.Counter())
    print(sum(n.values()), *(n[c] for c in CLASSES), 'all ten', sep='\t')
    print(f'{signs} signs, {altered} of them with added strokes and still plain')
    if bad: sys.exit('differs: ' + ', '.join(bad))


if __name__ == '__main__': main()
