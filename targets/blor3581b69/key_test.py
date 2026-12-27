"""BL Or. 3581 B (69), Crum BM 489: does the one-step shift that reads the first line also read the last?
usage: python key_test.py <folder with nt.zip, the Coptic SCRIPTORIUM Sahidic New Testament>"""
import sys,re,html,unicodedata,zipfile,random
A='ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ'                     # 24 Greek letters, no stigma
DEC={A[(i+1)%24]:A[i] for i in range(24)}; DEC.update({'ϥ':'ϣ','ϭ':'ϩ'})   # each cipher letter stands for the one before it
ENC={v:k for k,v in DEC.items()}
L1='ⲃⲝⲡⲗⲣⲕϭⲑⲗⲍⲅⲕⲗ'; L2='ⲁⲝⲃⲕⲍⲧⲡⲕ'                       # Crum 1905 p. 233: start of line 1 (no query), whole of line 2
print('line 1 start :',''.join(DEC[c] for c in L1)); print('line 2       :',''.join(DEC[c] for c in L2))
want='ⲱⲛⲁⲓⲉⲃⲟⲗ'; e=''.join(ENC[c] for c in want); print('ⲕⲱ ⲛⲁⲓ ⲉⲃⲟⲗ  : ⲱⲛⲁⲓⲉⲃⲟⲗ enciphers as',e,'| Crum',L2,'| agree',sum(a==b for a,b in zip(e,L2)),'of 8')
def cop(t): return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if '\u2c80'<=c<='\u2cb1' or '\u03e2'<=c<='\u03ef')
z=zipfile.ZipFile(sys.argv[1]+'/nt.zip'); T=''.join(cop(''.join(re.findall(r'<norm [^>]*?norm="([^"]*)"',html.unescape(z.read(n).decode('utf8'))))) for n in sorted(z.namelist()) if n.endswith('.tt'))
from collections import Counter
def best(p):
    c=Counter()
    for i in range(len(T)-7):
        s=T[i:i+8]; m=sum(a==b for a,b in zip(s,p))
        if m>=5: c[(m,s)]+=1
    return c
p2=''.join(DEC[c] for c in L2); c=best(p2)
print('Sahidic NT letters',len(T)); print('8-letter stretches agreeing with line 2 in 6 or more places:',[(m,s,n) for (m,s),n in sorted(c.items(),reverse=True) if m>=6]); print('occurrences agreeing in exactly 5:',sum(n for (m,s),n in c.items() if m==5))
print('NT count of ⲕⲱⲛⲁⲓⲉⲃⲟⲗ:',T.count('ⲕⲱⲛⲁⲓⲉⲃⲟⲗ'))
# chance: the other 23 shifts of line 2, and shuffles of its letters under the same key, best agreement with the closing formulas of colophons
F=['ⲕⲱⲛⲁⲓⲉⲃⲟⲗ','ⲁⲣⲓⲡⲁⲙⲉⲉⲩⲉ','ϣⲗⲏⲗⲉϫⲱⲓ','ⲥⲙⲟⲩⲉⲣⲟⲓ','ⲉⲓⲥⲧⲁⲙⲉⲧⲁⲛⲟⲓⲁ','ⲛⲁⲓⲟⲧⲉⲉⲧⲟⲩⲁⲁⲃ','ϩⲁⲙⲏⲛⲉϥⲉϣⲱⲡⲉ','ⲡⲓⲣⲉϥⲣⲛⲟⲃⲉ','ⲁⲛⲟⲕⲡⲓⲉⲗⲁⲭⲓⲥⲧⲟⲥ','ϣⲗⲏⲗⲉϫⲱⲓⲛⲧⲁⲕⲁⲡⲏ','ⲡⲓⲁⲧⲙⲡϣⲁⲙⲡⲣⲁⲛ']
def fit(p): return max(sum(a==b for a,b in zip(f[i:i+8],p)) for f in F for i in range(len(f)-7))
print('best agreement with a closing formula: this key',fit(p2)); print('other shifts:',sorted((fit(''.join(A[(A.index(ch)-s)%24] for ch in L2)) for s in range(2,25)),reverse=True))
random.seed(1); n=200000; h=0
for _ in range(n): h+= fit(random.sample(p2,8))>=6
print('shuffled line 2, 6 or more:',h,'of',n)
