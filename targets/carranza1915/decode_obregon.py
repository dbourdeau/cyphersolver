"""Apply the second number key of key.tsv (rows starting Q, G, Q, K) to Obregón's telegrams of 23 and 30 April 1915.

    python decode_obregon.py           writes the two decryption_obregon_*.txt, the unedited output of the key
    python decode_obregon.py --check   makes them again, compares, counts the words of words_obregon_1915-04.tsv and
                                       compares every number with the decipherment typed in Carranza's office

Standard library only. { } = in clear on the page; 38? = doubtful on the image; [?] = not legible."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
DAYS = ('1915-04-23', '1915-04-30')
text = lambda n: (H / n).read_text(encoding='utf-8')
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')
lines = lambda n: [l for l in text(n).splitlines() if l and l[0] != '#']
S = [ord(c) - 65 for c in re.findall(r'starts at ([A-Z])', next(l for l in text('key.tsv').splitlines() if '1.24.1' in l))]


def letter(g):
    if g == '[?]': return '?'
    n = int(g.rstrip('?')) - 1
    return chr((S[n // 26] + n % 26) % 26 + 97)


def parts(l): return [p.strip() for p in re.split(r'([{][^}]*[}])', l) if p.strip()]


def output(d):
    f = lambda l: ' '.join(p if p[0] == '{' else ''.join(map(letter, p.split())) for p in parts(l))
    return '# Output of the key, not corrected. Words in { } stand in clear on the page. ? = number not legible.\n' + '\n'.join(map(f, lines(f'transcription_obregon_{d}.txt'))) + '\n'


def groups(d): return [g for l in lines(f'transcription_obregon_{d}.txt') for p in parts(l) if p[0] != '{' for g in p.split()]


def check(d):
    assert text(f'decryption_obregon_{d}.txt') == output(d), 'the decryption differs from the output of the key'
    W = [w for w in csv.DictReader(text('words_obregon_1915-04.tsv').splitlines(), delimiter='\t') if w['telegram'] == d]
    G = groups(d)
    assert [g for w in W for g in w['cipher'].split()] == G, 'the word table does not cover the transcription'
    office = fold(' '.join(lines(f'office_copy_obregon_{d}.txt'))).replace('dificultades', 'dificultas'); at = 0  # that de stands in clear on the page
    for w in W:
        assert ''.join(map(letter, w['cipher'].split())) == w['key output'], w
        assert len(w['office']) == len(w['key output']), w
        at = office.index(w['office'], at) + len(w['office'])  # the office words, in order, on the office sheet
        assert (w['read'] == 'yes') == ('[' not in w['reading'] and fold(w['reading']) == w['key output']), w
    bold = ' '.join(re.findall(r'[*][*](.*?)[*][*]', text(f'reading_obregon_{d}.md'))).replace('di[f]iculta s', 'di[f]icultas').split()
    assert [fold(x) for x in bold] == [fold(w['reading']) for w in W], 'the reading and the word table differ'
    P = [(g, letter(g), c) for w in W for g, c in zip(w['cipher'].split(), w['office'])]
    r4 = [(g, a, c) for g, a, c in P if g != '[?]' and int(g.rstrip('?')) > 78]
    yes = [w for w in W if w['read'] == 'yes']
    print(f"{d}: {len(G)} numbers, {sum('?' in g for g in G)} of them doubtful or not legible; {len(yes)} of {len(W)} cipher words straight from the key, {sum('?' in w['cipher'] for w in yes)} of these with a doubtful number")
    print(f"  {sum(a == c for _, a, c in P)} of {len(P)} numbers give the letter of the office sheet; not so:", ' '.join(f'{g}={a}/{c}' for g, a, c in P if a != c))
    print(f"  numbers without a mark: {sum(a == c for g, a, c in P if '?' not in g)} of {sum('?' not in g for g, _, _ in P)}; fourth row:", ' '.join(f'{g}={a}/{c}' for g, a, c in r4) or 'none')


if __name__ == '__main__':
    for d in DAYS:
        if '--check' in sys.argv: check(d)
        else: (H / f'decryption_obregon_{d}.txt').write_bytes(output(d).encode('utf-8'))
