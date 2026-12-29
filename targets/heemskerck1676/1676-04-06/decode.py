"""Apply ../key.tsv, and 76 = z from ../../chieze1676_1678/key.tsv, to transcription.txt and compare with decryption.txt. Run in this folder."""
import csv
key = {r['code']: r['letter'] for r in csv.DictReader(open('../key.tsv', encoding='utf-8'), delimiter='\t')}
key.update({r['code']: r['letter'] for r in csv.DictReader((l for l in open('../../chieze1676_1678/key.tsv', encoding='utf-8') if l[0] != '#'), delimiter='\t') if r['code'] == '76'})
text = ' '.join(l.split('|')[1].strip() for l in open('transcription.txt', encoding='utf-8') if not l.startswith('#'))
words = [w.split() for w in text.split(' .') if w.strip()]
out = [''.join(key.get(g, '?') for g in w) for w in words]
kept = [l.rstrip('\n').split('\t')[2] for l in open('decryption.txt', encoding='utf-8') if not l.startswith('#')]
print(' '.join(out))
print(len(words), 'words,', sum(map(len, words)), 'groups; same as decryption.txt:', out == kept)
