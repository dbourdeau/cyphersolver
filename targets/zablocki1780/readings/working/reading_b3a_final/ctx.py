import re,sys
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_3.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t=l.rstrip('\n').split('\t')
    if t[0]=='code': continue
    key[t[0]]=t
d=sys.argv[1]; pats=sys.argv[2:]
Z='<workdir>/zablocki1780/'
RD={'274':'stamp_read_b2_final','275':'stamp_read_b2_final','279':'stamp_read_b3_279','280':'stamp_read_b3_zab_read_b3_w1_113959','282':'stamp_read_b3_zab_read_b3_w1_113959',
 '284':'stamp_read_b3_zab_read_b3_w2_114045','285':'stamp_read_b3_zab_read_b3_w2_114045','286':'stamp_read_b3_zab_read_b3_w3_114132','288':'stamp_read_b3_zab_read_b3_w3_114132',
 '289':'stamp_read_b3_zab_read_b3_w4_114221','290':'stamp_read_b3_zab_read_b3_w4_114221','291':'stamp_read_b3_zab_read_b3_w5_114316'}
def build_ciph(d): return Z+RD[d]+f'/CIPHER_No{d}.txt'
for l in open(build_ciph(d),encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    l=re.sub(r'\{[^}]*\}',' [clear] ',l.split(' #')[0]); t=l.split()
    if pats and not any(t[0].endswith(p) or p in t[1:] or any(g.replace('?','').replace('_','').lstrip('^~')==p for g in t[1:]) for p in pats): continue
    out=[]
    for g in t[1:]:
        c=g.lstrip('^~').replace('?','').replace('_','')
        v=key.get(c) or key.get(re.sub(r'[a-z]$','',c))
        out.append(f"{g}={v[1]+'/'+v[2] if v else '-'}")
    print(t[0],' '.join(out))
