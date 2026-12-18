"""Apply key.tsv to transcription.txt and write decryption.txt (the unedited key output)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
K = {r.split('\t')[0]: r.split('\t')[1] for r in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:] if r}
out = []
for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
    if line.startswith('run'):
        lab, rest = line.strip().split(': ', 1)
        out.append(f"{lab}: " + ''.join(K.get(g, f'[{g}]') for g in rest.split('|')[0].split()))
open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8').write("# unedited output of key.tsv on transcription.txt\n" + '\n'.join(out) + '\n')
print('\n'.join(out))
