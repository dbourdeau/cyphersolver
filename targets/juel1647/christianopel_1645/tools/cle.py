import sys,collections,re
# clé 1645 : trois alphabets. I=8,9,10 ; II=11,12,13 ; III=62,63,64
S={'I':dict(zip(range(14,38),"klmnopqrstuwxyzihgfedcba")),
   'II':dict(zip(list(range(14,40)),"zyxwutsrqponmlkabcdgfehi?r")),
   'III':{**dict(zip(range(38,50),"abcdefghiklm")),**dict(zip(range(50,62),"zyxwutsrqpon"))}}
IDX={8:'I',9:'I',10:'I',11:'II',12:'II',13:'II',62:'III',63:'III',64:'III'}
def norm(s):
    s=s.lower().replace('aa','a').replace('å','a')
    for a,b in (('ä','e'),('æ','e'),('ø','o'),('ö','o')): s=s.replace(a,b)
    s=re.sub('[^a-z]','',s); s=s.translate(str.maketrans('vwjyc','uuiik'))
    return re.sub(r'(.)\1+',r'\1',s)
