"""Agreement of the two readings of the Louvre signs. usage: python compare.py"""
import difflib
MAP={'HK':'L','\\':'bs','/':'fs','bar':'hy','dash':'hy','Z':'z','sp':'S','mg':'m','5':'h','L':'T','S2':'2','t':'T','t^':'T','pi':'J','r':'Y','1':'I','wt':'w','omr':'M','mr':'M','hk2':'f','sw':'@','X':'x','mu':'N','U':'o','mm':'m','arc/':'pi','phi':'O',')':'f'}
ONE={'W':'w'}
rd=lambda f:{l.split()[0]:[t.rstrip('?') for t in l.split()[1:]] for l in open(f) if l[0]!='#'}
a,b=rd('signs_reader1.txt'),rd('signs_reader2.txt'); n=same=0
for k in a:
    x=[ONE.get(t,t) for t in a[k]]; y=[MAP.get(t,t) for t in b[k]]
    m=sum(s.size for s in difflib.SequenceMatcher(None,x,y,False).get_matching_blocks()); n+=max(len(x),len(y)); same+=m
    if m<max(len(x),len(y)): print(k,'|',' '.join(x),'|',' '.join(y))
print(same,'of',n,'places agree: %.1f%%'%(100*same/n))
