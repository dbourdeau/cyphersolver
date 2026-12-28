from pathlib import Path
D=Path(__file__).resolve().parent
"""Swap the consonants by the key on f. 2r and keep the vowel (the 'order') of each letter."""
import sys, unicodedata as u
P=[('ሀ','አ'),('ለ','መ'),('ሰ','ጸ'),('ረ','ነ'),('ቀ','ገ'),('ተ','ደ'),('ከ','ወ'),('የ','ዘ'),('ጠ','ጰ'),('ፈ','በ')]
SAME={'ሐ':'ሀ','ኀ':'ሀ','ዐ':'አ','ሠ':'ሰ','ፀ':'ጸ'}
M={}
for a,b in P: M[a]=b;M[b]=a
def one(c):
    if not '\u1200'<=c<='\u1357': return c
    b=chr(ord(c)&~7);o=ord(c)&7;b=SAME.get(b,b)
    return chr(ord(M[b])+o) if b in M else '?'
sw=lambda w:''.join(map(one,w))
if __name__=='__main__':
    PL={'ጸርጸመድ':'ሰንሰለት','ትርቅም':'ድንግል','እፍጽድ':'ኅብስት','ለፍምህ':'መብልዕ'}
    n=lambda w:''.join(chr(ord(SAME.get(chr(ord(c)&~7),chr(ord(c)&~7)))+(ord(c)&7)) for c in w)
    for w in open(D/'cipher_words.txt',encoding='utf8').read().split():
        d=sw(w);print(w,'->',d,('= the clear word beside it, '+PL[w] if n(PL[w])==n(d) else 'clear word '+PL[w]+' differs') if w in PL else '')
