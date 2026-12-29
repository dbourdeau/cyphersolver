"""Apply the letter pairs of 1.32.1, completed from Denegri's cable (last row of key.tsv), to the cable of 15 May 1915
and to 1.32.1 (Carranza to Denegri, 18 May 1915) as it stands in transcription.txt.

    python decode_denegri.py           writes decryption_denegri_1915-05-15.txt and decryption_1.32.1_1915-05-18.txt
    python decode_denegri.py --check   makes them again, compares, and counts the words of words_denegri_1915-05.tsv

Standard library only. { } = in clear on the page; [T] = cipher letter with no value in the pairs. t-ñ is not applied."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
text = lambda n: (H / n).read_text(encoding='utf-8')
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')
ROW = next(l for l in text('key.tsv').splitlines() if '1.32.1 completed' in l).split('\t')[2].split('(')[0].split()
OLD = next(l for l in text('key.tsv').splitlines() if l.split('\t')[1] == '1.32.1').split('\t')[2].split('(')[0].split()
table = lambda ps: {x: y for p in ps for x, y in (p.split('-'), p.split('-')[::-1])}
KEY, EIGHT = table(ROW), table(OLD)
CABLE, REPLY = 'decryption_denegri_1915-05-15.txt', 'decryption_1.32.1_1915-05-18.txt'


def letter(c, key=KEY): return key.get(c.lower(), f'[{c}]')


def parts(l): return [p.strip() for p in re.split(r'([{][^}]*[}])', l) if p.strip()]


def body(): return [l for l in text('transcription_denegri_1915-05-15.txt').splitlines() if l and l[0] != '#']


def reply():
    """the cipher groups of 1.32.1 in the contributor's transcription, without his doubt mark"""
    t = text('transcription.txt').split('\nt09\n')[1].split('\nt10\n')[0]
    return re.search(r'llevará (.*?) Generales', t, re.S)[1].replace('?', '').split()


dec = lambda gs: ' '.join(''.join(map(letter, g)) for g in gs)


def outputs():
    a = '# Output of the eleven pairs, not corrected. Words in { } stand in clear on the page. [T] = no value.\n'
    a += '\n'.join(' '.join(p if p[0] == '{' else dec(p.split()) for p in parts(l)) for l in body()) + '\n'
    b = '# Cipher groups of 1.32.1 (transcription.txt, block t09, by Prabal Gupta). Output of the eleven pairs, not corrected. [ñ] = no value.\n'
    return {CABLE: a, REPLY: b + dec(reply()) + '\n'}


def check():
    for n, s in outputs().items(): assert text(n) == s, n + ' differs from the output of the key'
    W = list(csv.DictReader(text('words_denegri_1915-05.tsv').splitlines(), delimiter='\t'))
    C = {'1915-05-15': ''.join(g for l in body() for p in parts(l) if p[0] != '{' for g in p.split()), '1.32.1': ''.join(reply())}
    office = fold(text('office_copy_denegri_1915-05-15.txt').split('\n', 1)[1]).replace('opccion', 'opcion')
    for d, c in C.items():
        ws = [w for w in W if w['telegram'] == d]
        assert ''.join(w['cipher'] for w in ws) == c, 'the word table does not cover ' + d
        at = 0
        for w in ws:
            assert ''.join(map(letter, w['cipher'])) == w['key output'], w
            if d != '1.32.1': at = office.index(w['office'], at) + len(w['office'])
            assert (w['read'] == 'yes') == (w['key output'] == fold(w['reading'])), w
        yes = [w for w in ws if w['read'] == 'yes']
        alone = [w['key output'] for w in yes if all(x.lower() in EIGHT for x in w['cipher'])]
        print(f"{d}: {len(c)} letters; {len(yes)} of {len(ws)} cipher words straight from the eleven pairs; from the eight of Prabal Gupta alone {len(alone)}: {' '.join(alone)}")
        if d == '1.32.1': continue
        P = [(x, letter(x), o) for w in ws for x, o in zip(w['cipher'], w['office'])]
        assert len(P) == len(c)
        print(f"  {sum(a == o for _, a, o in P)} of {len(P)} letters as on the office sheet; not so:", ' '.join(f'{x}={a}/{o}' for x, a, o in P if a != o))
        E = [(x, a, o) for x, a, o in P if x.lower() in EIGHT]
        print(f"  the eight pairs: {sum(a == o for _, a, o in E)} of {len(E)}")
        for p in ROW:
            if p in OLD:
                print(f"  {p}: {sum(x.lower() in p for x, _, _ in P)} times"); continue
            print(f"  {p}:", ', '.join(f"{w['office']} ({' '.join(x + '=' + letter(x) for x in w['cipher'] if x.lower() in p)})" for w in ws if any(x.lower() in p for x in w['cipher'])))


if __name__ == '__main__':
    if '--check' in sys.argv: check()
    else:
        for n, s in outputs().items(): (H / n).write_bytes(s.encode('utf-8'))
