"""Yerevan 1028 line 2: which reading order looks most like colophon language (mean misfit of 10-letter windows; lower is better)?
usage: orders_1028.py PHRASE_BINARY CORPUS..."""
import search as K; l2='իխնդրասկրաեդսպոսղազիսենադթկրադիէ'
od=dict(K.orders(l2)); od['cut one letter early']=''.join(x+y for x,y in zip(l2[:15],l2[15:30]))
for n,s in od.items(): r=K.phrase([('x',list(s))],10)['x']; print(f'{n:26}{sum(b for b,_,_ in r)/len(r):.2f}')
l1='իխնակւդդրսնաևդուիաշասրաաջիքըկլզրղյշյ'
F=lambda s:''.join(x+y for x,y in zip(s[:(len(s)+1)//2],s[(len(s)+1)//2:]+' ')).strip()
c={'both lines as one text, halves':F(l1+l2),'line 1 letter, line 2 letter':''.join(x+y for x,y in zip(l1,l2)),'line 1, halves (control)':F(l1),'line 2, halves':F(l2)}
import random; random.seed(4)
for n,s in c.items():
    s=s.replace('և','եւ')
    q=[('x',list(s))]
    for k in range(40): x=list(s); random.shuffle(x); q.append((f's{k}',x))
    r={i:sum(b for b,_,_ in v)/len(v) for i,v in K.phrase(q,10).items()}; m=r.pop('x'); print(f'{n:34}{m:.2f}  shuffles as low {sum(v<=m for v in r.values())}/40  {s}')
