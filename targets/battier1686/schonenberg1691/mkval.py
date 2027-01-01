"""Write validation.tsv (token, reading) for docs/_validate.py from the mechanical decode."""
import decode as D
k = D.key(); out = ['# model: nl-modern', '# source: blind_transcription.txt decoded by decode.py, slips left as written']
for _, ts in D.tokens():
    for t in ts: out.append(t.replace('|', ':') + '\t' + D.value(t, k).strip('<>').replace(' ', ''))
(D.H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
