"""Decode the six letters with key.tsv and count the words read.  python3 decode.py [--write]
A word is read when every group in it has a value in key.tsv and the result is a word (NOSENSE lists the outputs that are not).
Columns: sessa = the key of targets/sessa1524 as we found it (its value must be the right one);
         other = plus values from other letters: Sessa pairs (KS4), the 2017 vocabulary, and the other letters of this set;
         all   = plus values that only the letter's own decipherment or printed text gives.
--write makes decryption_L*.txt (the unedited output of the key) and validation.tsv."""
import csv, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
LET = [2, 3, 4, 5, 6, 11]
KEY = {r['token']: r for r in csv.DictReader(open(D + 'key.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
# the key gives letters for these, but not a word that stands: (line, word number in the line) -> why
NOSENSE = {('L2c.5', 4): 'la, for las', ('L6e.7', 8): 'la, for las', ('L2d.6', 9): 'obraendo', ('L3c.2', 2): 'after unknown signs', ('L3c.2', 3): 'after unknown signs', ('L3c.2', 4): 'after unknown signs',
           ('L3c.2', 5): 'after unknown signs', ('L3d.6', 7): 'uno, for una', ('L5a.5', 3): 'priuacon, an i left out', ('L6e.4', 7): 'le escripto',
           ('L6e.7', 2): 'rea, for crea', ('L11.3', 3): 'ca, for ha'}


def words(n):
    """(line, number, [groups]) for every cipher word; a + at the line end carries on into the next line."""
    out, carry = [], False
    for l in open(D + f'transcription_L{n}.txt', encoding='utf-8'):
        if l[0] == '#':
            continue
        ref, s = l.rstrip('\n').split(' ', 1)
        k = 0
        for t in re.sub(r'\{[^}]*\}', ' ', s).split():
            if t in ('.', '/', '/.', 'f~'):
                continue
            p = [x for x in t.split('+') if x]
            if carry:
                out[-1][2].extend(p)
            else:
                k += 1
                out.append((ref, k, p))
            carry = t.endswith('+')
    return out


def val(t):
    r = KEY.get(t.rstrip('?'))
    return r['value'] if r and r['value'] and not t.endswith('?') else ''


def ok(t, n, col):
    v = val(t)
    if not v:
        return False
    r = KEY[t]
    if r['sessa_value'] == v:
        return True
    if col == 'sessa':
        return False
    if col == 'all' or not r['letters'] or 'KS4' in r['source']:
        return True
    return any(x != str(n) for x in r['letters'].split(','))


def main():
    tot = dict(words=0, sessa=0, other=0, all=0)
    print('letter  signs  words  sessa         other         all')
    pairs = []
    for n in LET:
        w = words(n)
        c = {k: sum(all(ok(t, n, k) for t in p) and (ref, i) not in NOSENSE for ref, i, p in w) for k in ('sessa', 'other', 'all')}
        N = len(w)
        print(f"{n:<7} {sum(len(p) for *_, p in w):<6} {N:<6} " + ' '.join(f'{c[k]:>4} {100*c[k]/N:5.1f}%  ' for k in c))
        tot['words'] += N
        for k in c:
            tot[k] += c[k]
        if '--holes' in sys.argv:
            print('   holes:', '; '.join(f"{r} {'+'.join(p)}" for r, i, p in w if (r, i) in NOSENSE or not all(val(t) for t in p)))
        if '--write' in sys.argv:
            last = None
            with open(D + f'decryption_L{n}.txt', 'w', encoding='utf-8') as f:
                f.write(f'# Letter {n}: key.tsv applied to transcription_L{n}.txt by decode.py, nothing edited. [x] = group without a value; cipher passages only.\n')
                for ref, i, p in w:
                    if ref != last:
                        f.write(('' if last is None else '\n') + ref)
                        last = ref
                    f.write(' ' + ''.join(val(t) or f'[{t}]' for t in p))
                f.write('\n')
        pairs += [(t, val(t) or '?') for *_, p in w for t in p]
    N = tot['words']
    print(f"{'all':<14} {N:<6} " + ' '.join(f'{tot[k]:>4} {100*tot[k]/N:5.1f}%  ' for k in ('sessa', 'other', 'all')))
    if '--write' in sys.argv:
        with open(D + 'validation.tsv', 'w', encoding='utf-8') as f:
            f.write('# model: es-golden-age\n# source: transcription_L*.txt with key.tsv, by decode.py --write\n')
            f.writelines(f'{t}\t{v}\n' for t, v in pairs)


if __name__ == '__main__':
    main()
