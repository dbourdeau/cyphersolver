A="אבגדהוזחטיכלמנסעפצקרשת"
fin={'ך':'כ','ם':'מ','ן':'נ','ף':'פ','ץ':'צ'}
top="אבגדהוזחטיכ"; bot="למנסעפצקרשת"
def inv(pairs):
    m={}
    for a,b in pairs: m[a]=b; m[b]=a
    return m
def albam(s):
    k=bot.index(s); b=bot[k:]+bot[:k]; return inv(zip(top,b))
K={}
for i,s in enumerate("לצתפשערסנקמ",1): K[f"t54v_row{i}"]=albam(s)
K['atbash']={a:b for a,b in zip(A,A[::-1])}
K['atbah']=inv([("א","ט"),("ב","ח"),("ג","ז"),("ד","ו"),("י","צ"),("כ","פ"),("ל","ע"),("מ","ס"),("ק","ת"),("ר","ש")])
K['pairswap']=inv([(A[i],A[i+1]) for i in range(0,22,2)])
for s in range(1,22): K[f"shift{s}"]={a:A[(i+s)%22] for i,a in enumerate(A)}
R=["אבגדהוזחטיכלמנ"[:7],"חטיכלמנ","סעפצקרש"]
K['achasbeta_f']={R[i][j]:R[(i+1)%3][j] for i in range(3) for j in range(7)}
K['achasbeta_b']={R[i][j]:R[(i-1)%3][j] for i in range(3) for j in range(7)}
def apply(m,w): return "".join(m.get(fin.get(c,c),fin.get(c,c)) for c in w)
