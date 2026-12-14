import pickle,json
from cv2 import *
KW=dict(mixed='soft',hy=0.65,minpin=3,share=0.85,mfrac=0.8); THR=0.25
if __name__=='__main__':
    per={X:code_stats(KW,[X]) for X in LET}; pickle.dump(per,open('per_final.pkl','wb'))
    res=run(KW,THR,'FINAL nested')
    json.dump([(r[0],round(r[1],3),r[2]) for r in res],open('cv_final.json','w'))
    use=collections.Counter(); bad=collections.Counter()
    for Y in LET: use.update(per[Y][0]); bad.update(per[Y][1])
    dem=demlist(use,bad,THR)
    OC,seed=pickle.load(open('full.pkl','rb'))
    key=build(OC,seed,demote=dem,**KW)
    for c in dem:
        if c in key: v=key[c]; key[c]=(v[0],v[1],v[2],v[3],v[4]+' ; RÉTROGRADÉ: %d erreurs/%d emplois en validation croisée'%(bad[c],use[c]))
    pickle.dump(key,open('key_auto.pkl','wb'))
    print(collections.Counter(v[1] for v in key.values()),'demoted',len(dem))
    # MED / LOW precision nested (sans rétrogradation)
    for cl in ('MED','LOW'):
        num=den=0
        for X in LET:
            OCx,sx=LOO[X]; k=build(OCx,sx,**KW); s,n,_=measure(k,X,(cl,),nctrl=0); num+=s*n; den+=n
        print(cl,'precision pond. %.3f n=%d'%(num/den,den))
    # contrôles permutés sur clé HIGH LOO
    cm=[]
    for X in LET:
        OCx,sx=LOO[X]; k=build(OCx,sx,**KW); cm.append(measure(k,X,nctrl=20)[2])
    print('ctrl max moyen %.3f max %.3f'%(sum(cm)/len(cm),max(cm)))
