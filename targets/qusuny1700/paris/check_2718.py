"""Arabe 2718: digits read on the image against the plaintext proposed. Units, tens, hundreds share a digit; dots give the power
(the scribe often leaves them out). Control: the same signs against other Arabic of equal length, 300 windows taken from the
clear Quran-and-prayer lines below, and shuffled letters. Run: python -X utf8 check_2718.py (a few seconds)."""
import random
A='ابجدهوزحطيكلمنسعفصقرشتثخذضظغ'; V={c:(i%9+1,i//9) for i,c in enumerate(A)}; V['ى']=(1,1)
CLEAR=('بسماللهالرحمنالرحيمالحمدللهربالعالمينالرحمنالرحيممالكيومالديناياكنعبدواياكنستعيناهدناالصراطالمستقيمصراطالذينانعمتعليهمغيرالمغضوبعليهمولاالضالين'
 'اللهلاالهالاهوالحيالقيوملاتاخذهسنةولانوملهمافيالسماواتومافيالارضمنذاالذييشفععندهالاباذنهيعلممابينايديهموماخلفهمولايحيطونبشيءمنعلمهالابماشاء'
 'اللهمانياسالكياربيامنهوكلشيخاضعلهيامنهوكلشيمنيباليهيامنهوكلشيخايفمنهيااللهيامنهوكلعسيرعليهيسير').replace('ة','ه').replace('ء','ا')
def al(s,t):
    n,m=len(s),len(t); P=[(-j,0,0) for j in range(m+1)]
    for i in range(1,n+1):
        d,p=s[i-1]; C=[(-i,0,0)]
        for j in range(1,m+1):
            D,Q=V[t[j-1]]; g=d==D; a=P[j-1]; u=P[j]; l=C[j-1]
            C.append(max((a[0]+g,a[1]+g,a[2]+(g and p==Q)),(u[0]-1,u[1],u[2]),(l[0]-1,l[1],l[2])))
        P=C
    return P[m][1],P[m][2]
rows=[l.rstrip('\n').split('\t') for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'passages_2718.tsv'),encoding='utf8') if l[0]!='#']; random.seed(1)
for name,keep in (('all',lambda r:1),('new only',lambda r:r[3]=='new')):
    S=T=G=D=dotted=dok=0; cl=[0]*300; sh=[0]*300
    for p,s,t,st in rows:
        if not keep((p,s,t,st)): continue
        s=[(int(x[0]),{'.':1,':':2}.get(x[1:],0)) for x in s.split()]; g,d=al(s,t); S+=len(s);T+=len(t);G+=g;D+=d
        if name=='all': print(p,'signs',len(s),'letters',len(t),'digits agree',g,st)
        for k in range(300):
            q=random.randrange(len(CLEAR)-len(t)); cl[k]+=al(s,CLEAR[q:q+len(t)])[0]; sh[k]+=al(s,''.join(random.sample(t,len(t))))[0]
    print(f'{name}: signs {S}, letters {T}, digits agree {G} ({G/S:.0%} of signs), dots too {D}; other clear Arabic mean {sum(cl)/300:.0f} max {max(cl)}; own letters shuffled mean {sum(sh)/300:.0f} max {max(sh)}')
