import json,sys
# usage: python3 decode_7103_image_checked.py key_v22_dominguez.tsv transcription.txt
# Fixed pairs per cipher span (row letter + column letter); '_' marks the letter missing between c and h of 'tscho'.
m={}
for l in open(sys.argv[1], encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=2 and not l.startswith('#') and len(p[0])==2: m[p[0]]=p[1].lower()
for f in sys.argv[2:]:
    l=[x for x in open(f) if x.startswith('7103')][0].split('\t')[1].split()
    bad=[];out=[]
    for w in l:
        if len(w)%2: i=w.index('tsc')+3; w=w[:i]+'_'+w[i:]   # letter skipped between c and h
        s=''
        for k in range(0,len(w),2):
            p=w[k:k+2]; v=m.get(p)
            if v: s+=v
            else: s+='‹'+p+'›'; bad.append(p)
        out.append(s)
    print(f, len(bad), bad); print(' '.join(out))
