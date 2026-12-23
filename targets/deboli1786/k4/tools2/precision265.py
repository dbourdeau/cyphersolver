"""Information apres coup : exactitude groupe par groupe de la lecture (S, P, R), par l'alignement de measure_r3 sur la note LARGE. Sort les ecarts dans TMP (prive)."""
import sys,re,os,collections
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M,TMP=sys.argv[1:3]
tot=collections.Counter(); out=open(TMP+'/ecarts.tsv','w')
for p in ('B1_1783-08-12','B2_1783-08-19','B3_1783-10-10'):
    st=TMP+'/'+p+'_LARGE_-1'; sys.argv=['x','k3865',st+'.key',st+'.cip',st+'.clr','fr','0']; g={'__name__':'m3'}; exec(compile(open(M).read(),M,'exec'),g)
    L=[l.rstrip('\n').split('\t') for l in open(W+'/lecture/'+p+'.tsv')]; J=[x for l in g['load_cip']() for x in l]; info=[g['val'](g['K'],x) for x in J]; sp=g['align'](info,g['C']); c=collections.Counter()
    for t,(a,b) in zip(J,sp):
        r=L[int(t)-10001]; v=g['N'](r[3]); s=g['C'][a:b]; ok=v==s; c[r[2],ok]+=1
        if not ok: out.write('\t'.join([p[:2]]+r+[s])+'\n')
    tot+=c; print(p,' '.join('%s %d/%d'%(k,c[k,True],c[k,True]+c[k,False]) for k in 'SPR'),'U %d'%c['U',False])
print('total',' '.join('%s %d/%d = %.3f'%(k,tot[k,True],tot[k,True]+tot[k,False],tot[k,True]/(tot[k,True]+tot[k,False])) for k in 'SPR'))
