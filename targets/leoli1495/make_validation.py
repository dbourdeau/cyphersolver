"""Write validation.tsv for docs/_validate.py: one cipher sign per line with the letter it carries in a READ word
(count.py's rule); signs of words not read, and code signs, are '?'. Run from this folder."""
import importlib.util, csv, os
s = importlib.util.spec_from_file_location('c', 'count.py'); C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
K = C.key(); W = C.words()
R = list(csv.DictReader(open('reading_words.tsv', encoding='utf-8'), delimiter='\t'))
with open('validation.tsv', 'w', encoding='utf-8') as f:
    f.write('# model: it-cinquecento\n# source: transcription.txt with key.tsv; only signs of words count.py reads carry a value\n')
    for (lab, raw), r in zip(W, R):
        if raw[0].startswith('<'):
            f.write(f'{raw[0]}\t?\n'); continue
        t = C.tokenize(raw); out = ''.join(K.get(x.rstrip('?'), '?') for x in t)
        read = all(K.get(x.rstrip('?')) for x in t) and not any(x.endswith('?') for x in t) and '[' not in r['reading'] and C.fold(r['reading']) == C.fold(out)
        for x in t: f.write(f"{x}\t{K[x] if read else '?'}\n")
print('ok')
