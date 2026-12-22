#!/usr/bin/env python3
"""Decode the two Châteauneuf despatches of June 1693 (numeric code of 1690) with key.tsv.

    python targets/chateauneuf1699/beling/decode.py            write decryption/, reading/ and counts.tsv
    python targets/chateauneuf1699/beling/decode.py --check    fail if those files differ from what the key gives

ct/<doc>.txt  the groups as the copy has them, one line a manuscript line; {clear text}; ? after a group = doubtful sign
words.tsv     the same groups cut into words by hand. word = the key must spell it exactly; hole = not counted, with the reason
"""
import csv, pathlib, re, sys, unicodedata
D = pathlib.Path(__file__).resolve().parent
DOCS = {'june3': 'Adrianople, 3 June 1693', 'june15': 'Adrianople, 15 June 1693'}
PAUSE, CANCEL = {'401', '402', '403', '404'}, {'405', '406', '407'}
LADDER = [('outside', {'1690', '1699'}), ('print', {'1690', '1699', 'print'}), ('all', {'1690', '1699', 'print', 'contexts', 'layout'})]


def tsv(f): return list(csv.DictReader(open(D / f, encoding='utf-8'), delimiter='\t'))


KEY = {r['group']: r for r in tsv('key.tsv')}


def fold(s):
    """Spelling set aside: accents, capitals, apostrophes; i = j = y; u = v; a doubled letter = a single one."""
    s = unicodedata.normalize('NFD', s.lower())
    s = re.sub('[^a-z]', '', s).replace('j', 'i').replace('y', 'i').replace('v', 'u')
    return re.sub(r'(.)\1+', r'\1', s)


def groups(doc):
    """The groups of a letter in order, without its clear text."""
    t = '\n'.join(l for l in (D / 'ct' / f'{doc}.txt').read_text(encoding='utf-8').splitlines() if l[:1] not in '#@')
    return re.sub(r'\{[^}]*\}', ' ', t).split()


def live(g):
    """True for a group that stands in the text: not a pause, not in a run 410 ... 420, not cancelled by 405, 406 or 407."""
    on, out = True, []
    for x in g:
        if x == '410': on = False
        out.append(on and x not in PAUSE | CANCEL)
        if x == '420': on = True
        if x in CANCEL:
            assert len(out) > 1 and out[-2] or not on, ('nothing to cancel', len(out))
            if on: out[-2] = False
    return out


def value(x, basis=None):
    r = KEY.get(x)
    if x.endswith('?') or not r or r['counted'] != 'yes' or basis and r['basis'] not in basis: return None
    return r['value'] if x != '430' else ''


def main():
    check, bad, out = '--check' in sys.argv, [], {}
    rows, table = tsv('words.tsv'), [['letter', 'cipher_words', 'read', 'holes', 'share', 'read_outside_key', 'read_with_print', 'words_in_1886_extract', 'read_in_extract', 'words_printed_nowhere', 'read_printed_nowhere']]
    tot = [0] * 8
    for doc, title in DOCS.items():
        g, mine = groups(doc), [r for r in rows if r['doc'] == doc]
        assert g == ' '.join(r['groups'] for r in mine if r['kind'] != 'clear').split(), doc
        alive, p, n = live(g), 0, [0] * 8
        dec, red = [], []
        for r in mine:
            if r['kind'] == 'clear':
                t = r['text'].lstrip('¶')
                if t != r['text']: dec.append('¶'); red.append('¶')
                dec.append('{' + t + '}'); red.append(t); continue
            x = r['groups'].split(); a = alive[p:p + len(x)]; p += len(x)
            core = [y for y, z in zip(x, a) if z]
            assert core, (doc, 'no group stands in this word', r)
            dec.append('-'.join(KEY[y]['value'] or '' if value(y) is not None else f'<{y}>' for y in core if y != '430'))
            ok = [all(value(y, b) is not None for y in core) and fold(''.join(value(y, b) for y in core)) == fold(r['text']) for _, b in LADDER]
            if r['kind'] == 'word': assert ok[2], (doc, x, r['text'], dec[-1])
            else: ok = [False] * 3; assert r['text'].startswith('[?') and r['why'], r
            red.append('‹' + r['text'] + '›')
            e = r['printed'] == '1886'
            for i, v in enumerate([1, ok[2], ok[0], ok[1], e, e and ok[2], not e, not e and ok[2]]): n[i] += v
        tot = [i + j for i, j in zip(tot, n)]
        table.append(line(doc, n))
        out[f'decryption/{doc}.txt'] = f'# {title}: decryption. The unedited output of key.tsv, cut into words by words.tsv. {{...}} = clear text; <n> = a group the count takes no value from; pauses, null runs and cancelled groups left out.\n\n' + para(dec) + '\n'
        out[f'reading/{doc}.md'] = HEAD.format(title) + para(red).replace('› ‹', ' ') + '\n'
    table.append(line('both', tot))
    out['counts.tsv'] = ''.join('\t'.join(map(str, r)) + '\n' for r in table)
    for f, t in out.items():
        q = D / f
        if check: bad += [f] if not q.exists() or q.read_text(encoding='utf-8') != t else []
        else: q.parent.mkdir(exist_ok=True); q.write_text(t, encoding='utf-8')
    print(out['counts.tsv'], end='')
    if bad: sys.exit('differs: ' + ', '.join(bad))


def line(doc, n): return [doc, n[0], n[1], n[0] - n[1], f'{n[1] / n[0]:.3f}'] + n[2:]


def para(parts): return re.sub(r' ?¶ ?', '\n\n', ' '.join(parts)).strip()


HEAD = '''# {0}: reading

<!-- Conventions
‹...› words in cipher, in the code's own spelling, with accents, apostrophes and capitals added; the rest is clear in the copy.
[?word] a hole, not counted: the key does not give the word in full. What stands in it is our guess. [?] = nothing can be said.
[clear text left out] marks where clear text of the copy is not given here.
-->

'''

if __name__ == '__main__': main()
