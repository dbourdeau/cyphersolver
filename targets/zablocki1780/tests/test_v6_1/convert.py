import re,sys
for n in ['119','176','205']:
    out=[]
    for l in open(f'<workdir>/zablocki_heldout_cipher/CIPHER_No{n}.txt',encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        t=l.split(); lab=t[0]
        if lab.endswith('CW'): continue
        gs=[]
        for g in t[1:]:
            g=g.replace('~','≈').replace('^','~').replace('_','')
            gs.append(g)
        out.append(lab+' | '+' '.join(gs))
    open(f'in/cipher_No{n}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
    out=[];page=None
    for l in open(f'<workdir>/zablocki_heldout_clear/CLEAR_No{n}.txt',encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab,_,txt=l.rstrip('\n').partition(' ')
        m=re.match(r'z(\d+)_s(\d+)([LR])',lab); pg=f'[s{m.group(2)}]'
        if pg!=page: out.append(pg); page=pg
        out.append(txt)
    open(f'in/clear_No{n}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
