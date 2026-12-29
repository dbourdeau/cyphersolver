"""Apply ../key.tsv, unchanged, to transcription.txt. Run in this folder: python3 decode.py [--write]
Three-digit codes: 169 from ../1675-11-25_instruction/codes.tsv, 135 and 186 from ../../chieze1676_1678/codes.tsv (period glosses in
other letters); 227 stays as [number] in decryption.txt.
Prints both counts and compares with decryption.txt."""
import csv, re, sys
rows = lambda f: csv.DictReader((l for l in open(f, encoding='utf-8') if not l.startswith('#')), delimiter='\t')
key = {r['code']: r['letter'] for r in rows('../key.tsv')}
old = {r['code']: '<' + r['clear word'] + '>' for r in rows('../1675-11-25_instruction/codes.tsv')}
for r in rows('../../chieze1676_1678/codes.tsv'):
    if r['code'] in ('135', '186'):
        old[r['code']] = '<' + r['value'] + '>'
new = {r['code']: r['value'] for r in rows('codes.tsv') if r['code'] not in old}
SLIP = {36}  # "sona": 13 = a where the word wants a t (73-75)


def load():
    t = ' '.join(l.split('|')[1].strip() for l in open('transcription.txt', encoding='utf-8') if not l.startswith('#'))
    return [w.split() for w in re.sub(r'<[^>]*>', ' ', t).split(' .') if w.strip()]


if __name__ == '__main__':
    words = load()
    out = [''.join(key.get(g) or old.get(g) or '[' + g + ']' for g in w) for w in words]
    if '--write' in sys.argv:
        with open('decryption.txt', 'w', encoding='utf-8') as f:
            f.write('# Unedited output: ../key.tsv, 169 from ../1675-11-25_instruction/codes.tsv, 135 and 186 from ../../chieze1676_1678/codes.tsv. One cipher word per line: number, groups, output. [n] = no value there.\n')
            for i, (w, o) in enumerate(zip(words, out), 1):
                f.write(f"{i}\t{' '.join(w)}\t{o}\n")
    kept = [l.rstrip('\n').split('\t')[2] for l in open('decryption.txt', encoding='utf-8') if not l.startswith('#')]
    n = len(words)
    a = sum(all(g in key for g in w) for w in words) - len(SLIP)
    b = a + sum(w[0] in old for w in words)
    c = b + sum(w[0] in new for w in words)
    print(' '.join(out))
    print(n, 'words,', sum(map(len, words)), 'groups; same as decryption.txt:', out == kept)
    print(f'key.tsv alone {a}/{n} = {a/n:.1%}; with codes 169, 135 and 186 from other letters {b}/{n} = {b/n:.1%}; with the clear copies {c}/{n} = {c/n:.1%}')
