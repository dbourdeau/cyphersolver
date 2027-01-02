# 1888 key: letters found on im962 from the cipher alone by eye, 2 Jan 2027 (start: "salgo para dicho pueblo", "me pongo de acuerdo con gobernador Pangasinan").
# im964 uses the same number table with the 27-letter alphabet moved four places (a->e). Values marked B come from im964 and are not independent of the clear copy.
import re
AL='abcdefghijklLmnñopqrstuvxyz'  # 27 letters, L=ll (im964: 'a caballo', 'halla'), no ch
A={16:'a',58:'a',79:'a',6:'b',50:'b',20:'c',51:'c',15:'d',31:'d',26:'e',59:'e',82:'e',3:'e',4:'g',41:'g',12:'h',8:'i',40:'i',84:'i',10:'l',7:'m',19:'m',14:'n',47:'n',22:'o',46:'o',67:'o',97:'o',29:'p',71:'p',9:'q',34:'r',54:'r',73:'r',18:'s',45:'s',68:'s',27:'t',39:'t',57:'t',33:'u',2:'v',21:'x',11:'y',36:'z'}
def rd(body,K,s):
    def f(m):
        g=m.group()
        if g[0]=='[':return g
        if not g.strip(' /'):return ''
        n=int(g.strip('?'));return AL[(AL.index(K[n])+s)%27] if n in K else '<%d>'%n
    return re.sub(r'\[[^\]]*\]|\d+\??|[ /]',f,body)
t=open('set3/copy1_1888.txt').read()
B=dict(re.findall(r'@(\S+) - \|[^\n]*\n([^@]*)',t))
if __name__=='__main__':
    print(rd(B['f8662_im962'],A,0));print()
    # B: letters of im964 with the setting +4; the letter in the telegram is given, the base letter is four places lower
    Bt={28:'r',35:'a',64:'a',5:'n',23:'o',30:'n',1:'m',98:'a',25:'i',66:'o',49:'d',38:'e',42:'t',24:'m',77:'r',94:'o',44:'b',63:'c',60:'i',17:'l',85:'i',37:'y',9:'u',13:'u',32:'l'}
    K=dict(A)
    for n,c in Bt.items():
        b=AL[(AL.index(c)-4)%27]
        if n in A and A[n]!=b: print('conflict',n,A[n],b)
        K.setdefault(n,b)
    for s in range(27):
        r=rd(B['f8662_im964'],A,s)
        w=[x for x in re.sub(r'\[[^\]]*\]','|',r).split('|')]
        print(s,' '.join(w)[:110].replace('\n',' '))
    print('A only:',rd(B['f8662_im964'],A,4));print('A+B:',rd(B['f8662_im964'],K,4))
