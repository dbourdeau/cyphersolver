import sys,re
R=sys.argv[1]; fam=sys.argv[2]
key={}
for l in open(R+'/verification/key_v1.tsv'):
    if l.startswith('#'): continue
    k,v=l.rstrip('\n').split('\t'); key[k]=v
def rows(p):
    f=open(p); h=f.readline().rstrip('\n').split('\t')
    for l in f:
        c=l.rstrip('\n').split('\t'); c+=['']*(len(h)-len(c)); yield dict(zip(h,c))
if fam=='B':
    files=[R+'/baracaldo/TRANSCRIPTION-1856.tsv',R+'/baracaldo/TRANSCRIPTION-1857-1858.tsv']
else:
    files=[R+'/'+fam+'/TRANSCRIPTION.tsv']
for p in files:
    for r in rows(p):
        if r['statut']!='N': continue
        ch=r['chiffre']
        if fam=='B':
            out=[]
            for w in ch.split():
                out.append(''.join(key.get('B'+t, '['+t+']') if re.fullmatch(r'\d+',t) else '['+t+']' for t in w.split('.') if t))
            dec=' '.join(out)
        else:
            toks=[]
            for w in re.split(r'[\s/,.]+',ch):
                if re.fullmatch(r'\d+',w) and len(w)%2==0: toks+=[w[i:i+2] for i in range(0,len(w),2)]
                elif w: toks.append('('+w+')')
            dec=''.join(key.get('R'+t,'['+t+']') if not t.startswith('(') else t for t in toks)
        if len(ch.replace('.',' ').split())<2 and fam=='B': continue
        print(r['passage_id'],r['image'],'|',r['contexte_avant'][-30:],'«',dec,'»',r['contexte_apres'][:30],'|',ch)
