"""Apply the first number key of key.tsv (rows starting Y, U, A, Q) to Ricaut's telegram of 9 January 1915.

    python decode_ricaut.py           writes decryption_ricaut_1915-01-09.txt, the unedited output of the key
    python decode_ricaut.py --check   makes it again, compares, counts the words of words_ricaut_1915-01-09.tsv and
                                      compares every number with the decipherment typed in Carranza's office

Standard library only. { } = in clear on the page."""
import csv, difflib, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
N = 'ricaut_1915-01-09'
text = lambda n: (H / n).read_text(encoding='utf-8')
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')
lines = lambda n: [l for l in text(n).splitlines() if l and l[0] != '#']


def rows():
    """The four start letters, read from key.tsv (the line of 1.17.1, 1.22.1 and 1.23.1)."""
    l = next(l for l in text('key.tsv').splitlines() if '1.17.1' in l)
    return [ord(c) - 65 for c in re.findall(r'starts at ([A-Z])', l)]


S = rows()


def letter(g): n = int(g) - 1; return chr((S[n // 26] + n % 26) % 26 + 97)


def parts(l): return [p for p in re.split(r'([{][^}]*[}])', l) if p.strip()]


def output():
    f = lambda l: ' '.join(p if p[0] == '{' else ''.join(letter(g) for g in p.split()) for p in parts(l))
    return '# Output of the key, not corrected. Words in { } stand in clear on the page.\n' + '\n'.join(map(f, lines(f'transcription_{N}.txt'))) + '\n'


def groups(): return [g for l in lines(f'transcription_{N}.txt') for p in parts(l) if p[0] != '{' for g in p.split()]


def office():
    """Each number against the office's letters: matched, total, the numbers not matched, and the places of 50."""
    s = [(c, g) for l in lines(f'transcription_{N}.txt')[1:-1] for p in parts(l)
         for c, g in ([(c, '') for c in fold(p)] if p[0] == '{' else [(letter(g), g) for g in p.split()])]
    off = fold(' '.join(lines(f'office_copy_{N}.txt')[2:5])); hit = set()
    for a, _, n in difflib.SequenceMatcher(None, ''.join(c for c, _ in s), off, autojunk=False).get_matching_blocks(): hit.update(range(a, a + n))
    I = [i for i, (c, g) in enumerate(s) if g]
    return sum(i in hit for i in I), len(I), [f'{s[i][1]}={s[i][0]}' for i in I if i not in hit], [i in hit for i in I if s[i][1] == '50']


if __name__ == '__main__':
    D = H / f'decryption_{N}.txt'
    if '--check' not in sys.argv: D.write_bytes(output().encode('utf-8')); sys.exit()
    assert text(D.name) == output(), 'the decryption differs from the output of the key'
    W = list(csv.DictReader(text(f'words_{N}.tsv').splitlines(), delimiter='\t'))
    assert [g for w in W for g in w['cipher'].split()] == groups(), 'the word table does not cover the transcription'
    for w in W: assert ''.join(map(letter, w['cipher'].split())) == w['key output'], w
    C = re.findall(r'[*][*](.*?)[*][*]', text('reading_ricaut_1915-01-09.md').split('\n## ')[0]); C = [x for c in C for x in c.split()]
    assert [fold(c) for c in C] == [fold(w['reading']) for w in W], 'the reading and the word table differ'
    for w in W: assert (w['read'] == 'yes') == (fold(w['reading']) == w['key output'] or bool(w['note']) and w['read'] == 'yes'), w
    h, n, miss, f = office()
    print(f"{len(groups())} numbers; {sum(w['read'] == 'yes' for w in W)} of {len(W)} cipher words straight from the key")
    print(f'{h} of {n} numbers give the letter of the office decipherment; 50 = r in {sum(f)} of {len(f)} places'); print('not matched:', ' '.join(miss))
