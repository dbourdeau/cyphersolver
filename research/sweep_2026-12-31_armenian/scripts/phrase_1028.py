"""1028 line 2 and the Julfa ending against the phrase corpus, allowing the confusions seen in line 1 and letters alike in bolorgir.
usage: phrase_1028.py PHRASE_BINARY CORPUS_TXT...
Print errors proved by line 1: sense g printed d; z printed j; s printed u(yiwn) or dropped. By line 2 word 1: sh printed gh."""
import sys,random
import search as K
from arm_tables import A,fence,T
CONF={'դ':'դգք','ջ':'ջզ','ղ':'ղշ','ւ':'ւս','ի':'իմր','զ':'զցգ','ց':'ցզ','ք':'քբ','բ':'բք','լ':'լժ','ժ':'ժլ','չ':'չհ','հ':'հչ','ս':'սա','ա':'աս','թ':'թց','կ':'կք','պ':'պս'}
if __name__=='__main__':
    random.seed(5); l2='իխնդրասկրաեդսպոսղազիսենադթկրադիէ'; p=fence(l2); print(p)
    for label,cf in (('letters as printed',lambda c:c),('with look-alikes',lambda c:CONF.get(c,c))):
        for W in (8,10,12,16):
            rows=[('real',[cf(c) for c in p])]
            for k in range(40):
                x=list(l2); random.shuffle(x); rows.append((f'n{k}',[cf(c) for c in fence(''.join(x))]))
            o=K.phrase(rows,W); f=lambda r:(min(b for b,_,_ in r),sum(b for b,_,_ in r)/len(r))
            real=f(o['real']); nul=[f(o[f'n{k}']) for k in range(40)]
            print(f'{label}, window {W}: mean misfit {real[1]:.2f}, shuffles {sum(n[1] for n in nul)/40:.2f} (as low: {sum(n[1]<=real[1] for n in nul)}/40)')
            if W>=10:
                for b,s,at in sorted(o['real'])[:5]: print('    ',b,p[s:s+W],'~',K.t[at-W-8:at+14])
    t3=T['swap 1-10,100-1000']
    for c in ('բզլսչի',):
        print('Julfa end sets:',[''.join(t3[x] for x in CONF.get(q,q)) for q in c])
    print('reading orders of line 2, letters as printed, window 10 (lower is better):')
    od=dict(K.orders(l2)); od['cut one letter early']=''.join(x+y for x,y in zip(l2[:15],l2[15:30]))
    for n,s in od.items():
        r=K.phrase([('x',list(s))],10)['x']; print(f'    {n:26}{sum(b for b,_,_ in r)/len(r):.2f}')
