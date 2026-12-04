import sys,re
no,rawf,specf,outf=sys.argv[1:5]
hdr=open(sys.argv[5]).read() if len(sys.argv)>5 else ''
k={}
for l in open('<workdir>/zablocki1780/key/key_v6_1.tsv'):
    if l.startswith('#') or l.startswith('code'): continue
    p=l.rstrip('\n').split('\t'); k[p[0]]=(p[1],p[2])
raw={}; order=[]
for l in open(rawf):
    t=l.split(); raw[t[0]]=t[1:]; order.append(t[0])
spec={}
for l in open(specf):
    t=l.split(); spec[t[0]]=t[1:]
out=[];warn=[];tail=False
for lab in order:
    g=raw[lab]; s=spec.get(lab)
    toks=[]
    for i,c in enumerate(g):
        code=c.lstrip('-').rstrip('+')
        unsure=code.endswith('?'); code=code.rstrip('?')
        if not tail and s is not None and i<len(s) and s[i]=='TAIL': tail=True
        if tail or s is None:
            toks.append('%s=?/%s'%(code,'X' if unsure else 'N')); continue
        if i>=len(s): warn.append('%s: spec short (%d<%d)'%(lab,len(s),len(g))); break
        v=s[i]
        if v=='.':
            if code not in k: warn.append('%s:%d %s default but not in key'%(lab,i+1,code)); toks.append(code+'=?/X'); continue
            val,st=k[code]
            if st not in 'SP': warn.append('%s:%d %s default uses key %s value %s'%(lab,i+1,code,st,val))
            toks.append('%s=%s/%s'%(code,val,'S' if st in 'SP' else 'P'))
        else:
            m=re.match(r'^(\d+[a-z]?)=(.+)$',v)
            if m and not v.startswith(code+'='): code2,v=m.group(1),m.group(2)
            elif m: code2,v=m.group(1),m.group(2)
            else: code2=code
            if code.startswith('['): code2=code
            toks.append('%s=%s'%(code2,v))
    if s is not None and not tail and len(s)!=len(g): warn.append('%s: spec %d vs raw %d'%(lab,len(s),len(g)))
    pg=lab[:2]; ln=lab[2:]
    out.append('%s 14s%s:%s%s | %s'%(no,pg[0] if len(pg)==2 else pg[:-1],pg[-1],ln,' '.join(toks)))
open(outf,'w').write(hdr+'\n'.join(out)+'\n')
print('\n'.join(warn)); print(len(out),'lines')
