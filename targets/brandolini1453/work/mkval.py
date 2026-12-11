# validation.tsv for docs/_validate.py: each cipher token with the value key.json gives it ('-' null, '?' no value)
import json, glob
K = json.load(open('key.json'))
out = ['# model: it-cinquecento', '# source: transcription_*.txt through key.json (one value per token; the look-alike sets are not used)']
for f in ['transcription_R5518.txt', 'transcription_R5514.txt', 'transcription_R5517.txt', 'transcription_R5505.txt', 'transcription_R5504.txt',
          'transcription_R5506.txt', 'transcription_R5502.txt', 'transcription_R5503.txt', 'transcription_R5515.txt']:
    for l in open(f, encoding='utf-8'):
        if l.startswith('##'): continue
        for t in l.split():
            v = K.get(t)
            out.append(f"{t}\t{'?' if v is None else (v if v else '-')}")
open('validation.tsv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 2)
