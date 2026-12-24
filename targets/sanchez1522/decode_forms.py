"""decode_forms.py SIGNS : raw decode of a transcription by sign FORM (dudout/R*_signs.txt of 24 Dec 2026, R9614_forms_signs.txt), to stdout.
Signs: sign_table_forms.tsv, one value per form (adopted 24 Dec 2026). Code groups: key_codes.tsv. Nulls (ll, dt, #o) give |, clear words «...», unread signs ….
The older transcriptions of this folder use other labels, which merge look-alike forms: for those, dec2026/decode_signs2.py."""
import os,re,sys
H=os.path.dirname(os.path.abspath(__file__)); R=lambda n:[l.split('\t') for l in open(os.path.join(H,n),encoding='utf-8').read().splitlines()[1:] if '\t' in l]
S={f[0]:f[1] for f in R('sign_table_forms.tsv')}; K={f[0].rstrip('?'):re.sub(r'\s*\[.*$','',f[1]).strip() for f in R('key_codes.tsv')}
for l in open(sys.argv[1],encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    f=l.split(); o=[]
    for t in f[1:]:
        u=t.rstrip('?')
        o.append(' | ' if u in('ll','dt','#o') else ' «'+u[1:]+'» ' if u[0]=='=' else ' … ' if u[0]=='[' else S[u] if u in S else ' '+K[u]+' ' if u in K else ' <'+u+'> ')
    print(f[0],re.sub(' +',' ',''.join(o)).strip())
