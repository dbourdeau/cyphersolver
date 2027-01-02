"""Places where a scribe talks, in clear, of hidden, turned or exchanged letters. usage: announce.py flat_dir vocab_dir out.tsv workers
A rule is: an anchor string, and other words that must stand within so many letters of it. Columns: odd (share of letters in words no other book has, in the 8 lines before or after, highest of the two, minus the book's own share),
books with the same words round the anchor (filled by rank_announce.py), rule, id, date, man, page, line, words round the anchor."""
import fl,re,sys,numpy as np
core=fl.core
def r(s):return re.compile(s.encode())
SK=r(r'\b(?:leg[eiau]|lect|lit+er|uers[ui]|sil+ab|scrib|script|nomen)')
PL=r(r'\b(?:satan|sathan|uade|abiecis|proiecis|post tergum|sol|lun[ae]|planet|epici|stat|mot[uo]|mart|iou|satur|uen[ue]|mercur|grad|direct|stell|orb|sign|aux|augis)')
LT=r(r'\b(?:lit+er[aeiu]|apicib|carac+t|charac|al[fp]h?abet|notis|notas)')
RULES=[  # name, anchors, width each side, must, must not
 ('retro',['retrograd','retrors',' retro '],45,[SK],PL),
 ('secret letters',['occult','abscon','secret','arcan','furtiu','ignot','transpos','transmut','permut'],22,[r(r'\b(?:lit+er[aeiu]|apicib|carac+t|charac|al[fp]h?abet)')],None),
 ('name riddle',['nomen '],70,[r(r'script|auctor|scrib|meum|librar|notari|mei |compos'),r(r'si uis|si cupis|cupis|queris|scire|nosse|latet|tegit|occult|sil+ab|lit+er|uelis|conuers|enigma|diuin')],None),
 ('who wrote',['scire cupis','scire uis','nosse cupis','scire uolu','cupis scire','uis scire','scire desid','uelit scire','uult scire','scire uelit'],50,[r(r'nomen|scrib|scripsit|scriptor|auctor|fecit')],None),
 ('vowels',['uocal'],45,[r(r'punct|sequent|proxim|loco|pro uocal|mutat|cons+onant'),r(r'scrib|pon[aeiu]|script'),r(r'occult|secret|abscon|furtiu|latent|nota[sr]|intellig|epist')],None),
 ('cipher word',['zifr','ziffr','cifr','cyfr','zyffer','ziffer','chiffr','cipher','cyfer','siffr'],40,[r(r'lit+er|let+[er]|scri|escri|secre|nomb? |alphab|buchst|uerborg|epist')],r(r'digit|figur|numer|loco|articul|addi|subtrah|multipl|diuid')),
 ('first letters',['liter','litter','lettr'],45,[r(r'\b(?:capital|prim[aeiou]|premier|inicial|initial)'),r(r'\b(?:nomen|auctor|scriptor|nom |acteur|aucteur|nomina)')],None),
 ('French',['rebours','renuers','lenuers'],45,[r(r'let+r|lire|lis[ei]|nom|escri|mot')],None),
 ('French name',['mon nom','le nom','son nom','mon non','le non','sornom','surnom'],55,[r(r'sauoir|sauer|trouu|deuin|querre'),r(r'let+r|sil+ab|escri|liure|compos|clerc|acteur|mot')],None),
 ('French secret',['secret','couuert','estrang','estrange','muss','cach'],20,[r(r'\blet+res?\b')],None),
 ('German',['hinder sich','hinter sich','hintersich','hindersich','hynder sich','ruckling','ruckwert','uerkert','uerborg','haimlich','heimlich'],40,[r(r'buchst|puchst|alphab|geschrift|geschrib|\bschrift|\bnamen')],None),
 ('English',['bakward','bacward','backward','bakeward'],45,[r(r'let+r|red[ei]|spel|nam|writ|wryt|urit')],None),
 ('English name',['my name','his name','the name'],50,[r(r'uit[ei]|uyte|uete|knou'),r(r'let+r|spel|boke|urot|urit|riddel|redel')],None),
 ('Italian, Spanish',['nome','nombre','contrario','riuerso','reues'],45,[r(r'sapere|saper |saber'),r(r'let+[er]|letr|scri|libr|silab|sillab')],None),
]
SUB=re.compile(rb' [bfkpx] pro [aeiou] | pro [aeiou] (?:\w{2,9} )?[bfkpx] ')
def init(vd):
    global DF;DF=np.load(vd+'/df.npy',mmap_mode='r')
@fl.core.njit(cache=True)
def unk(x,a,b,df):
    """letters in words of 4-24 letters, and of those in words found in 2 books at most"""
    i=a;al=0;u=0
    while i<b:
        if x[i]==0 or x[i]==25:i+=1;continue
        j=i
        while j<b and x[j]!=0 and x[j]!=25:j+=1
        if 4<=j-i<=24:
            al+=j-i
            if core_wdf(x,i,j,df)<=2:u+=j-i
        i=j
    return al,u
core_wdf=core.wdf
def work(f):
    R=[]
    for b in fl.books(f):
        t=b.asc();H=[]
        for nm,an,w,must,no in RULES:
            for a in an:
                a=a.encode();i=t.find(a)
                while i>=0:
                    s=t[max(0,i-w):i+len(a)+w]
                    if all(m.search(s) for m in must) and not(no and no.search(s)):H.append((i,nm))
                    i=t.find(a,i+len(a))
        q=[(m.start(),m.group()) for m in SUB.finditer(t)]
        for (i,m),(k,n) in zip(q,q[1:]):
            g=lambda z:tuple(c for c in z.decode().split() if len(c)==1)
            u,v=g(m),g(n);P={('a','b'),('e','f'),('i','k'),('o','p'),('u','x')}
            if k-i<80 and u!=v and tuple(sorted(u,key='aeiou'.find,reverse=True)) in P and tuple(sorted(v,key='aeiou'.find,reverse=True)) in P:H.append((i,'b for a'))
        if not H:continue
        al,u=unk(b.x,0,len(b.x),DF);bs=u/max(al,1);last={}
        for i,nm in sorted(H):
            if nm in last and i-last[nm]<150:continue
            last[nm]=i;n=b.line(b.idx[i]);o=[]
            for lo,hi in((n-8,n),(n+1,n+9)):
                lo=max(0,lo);hi=min(len(b.L),hi)
                if hi-lo>=3:
                    al,u=unk(b.x,b.ls[lo],b.ls[hi] if hi<len(b.ls) else len(b.x),DF)
                    if al>40:o.append(u/al)
            R.append((round(max(o or [0])-bs,2),0,nm,*b.head(),b.PG[n],n,t[max(0,i-90):i+110].decode()))
    return R
if __name__=='__main__':
    d,v,o,n=sys.argv[1:5];fl.run(work,d,n,o,key=lambda r:-r[0],init=init,args=(v,))
