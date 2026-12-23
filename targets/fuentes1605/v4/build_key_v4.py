"""Key v4 (proposed, not validated): key v3 (key.tsv, left as hashed) + values read off the alignment of the second
transcription of N4, N7, N23 (v4/align_v4.txt). Run from the target folder: python3 v4/build_key_v4.py -> v4/key_v4.tsv
The last three values come from the reread cipher of N6 and N19 (ERRATA.md).
Counts run over v4/transcriptions/ where a letter has a file there, else transcriptions/."""
import collections,os
key={l.split('\t')[0]:l.split('\t')[1] for l in open('key.tsv') if not l.startswith('group')}
ADD='''239 paris;247 persona;111 confidente;278 qualquiera;214 exercito;283 quien;pur instancia;zas suceso;mu clu;xas_ segura;mos_ ninguna;go aunque;Je bueno;pa bra;de año;ner importancia;281 quanto;fel venecian;xi gri;du_ armado;bis lugar;268 principe;72x rri;225 ofendido;233_ otra'''
for p in ADD.split(';'):
    t,v=p.split(' ',1); key[t]=v
L=[f'v4/transcriptions/{n}_cipher.txt' if os.path.exists(f'v4/transcriptions/{n}_cipher.txt') else f'transcriptions/{n}_cipher.txt' for n in ('N16','N17','N8','N9','N6','N19','N20','N4','N7','N23')]
cnt=collections.Counter(t for p in L for l in open(p) for t in l.split() if t not in('/','?') and t[-1] not in '^@')
st=lambda t:'grid' if not cnt[t] else 'attested' if cnt[t]>1 else 'once'
with open('v4/key_v4.tsv','w') as f:
    f.write('group\tvalue\tn_learning\tstatus\n')
    for t,v in key.items(): f.write(f'{t}\t{v}\t{cnt[t]}\t{st(t)}\n')
print(len(key),collections.Counter(map(st,key)))
