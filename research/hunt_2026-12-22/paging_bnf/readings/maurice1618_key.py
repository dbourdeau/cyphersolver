import re,collections
K={'m':'e','9':'e','12':'e','40':'x','p':'t','3d':'t','29':'r','30':'r','6':'a','f':'a','3':'a','s':'o','5':'o','ff':'o','2':'c','17':'m','19':'m','20':'n','23':'n','14':'s','36':'s','n':'i','1d':'i','22':'u','39':'v','d':'d','h':'d','4':'b','D':'b','q':'g','15':'g','a':'y','42':'y','x':'l','o':'l','l':'f','13':'f','16':'h','t':'h','tt':'p','ss':'p','51':'z'}
c=collections.Counter()
for L in open('maurice1618_ciphertext.txt'):
    o=[]
    for t in re.findall(r'\[[^\]]*\]|\S+',L):
        if t[0] in '[=': o.append(t);continue
        g=t.split('.'); c.update(g); o.append(''.join(K.get(x,'<'+x+'>') for x in g))
    print(' '.join(o))
print(sum(c.values()),len(c),[x for x in c if x not in K])
