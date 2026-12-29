# By Tarruck Wheeler with Claude, issue #4799, CC BY 4.0. labels.txt keeps the words of the key as posted on 28 December 2026.
# Blind test for the 5225, 444, 90 and 77 notices. Needs numpy only. Run: python3 blind_test.py
import numpy as np
N=31216      # words in the list (headwords of the Academie francaise dictionary, 8th edition, in alphabetical order)
PAGES=716    # pages of the unknown dictionary
PER=43.5     # words on a page, close to N/PAGES (43.6)
rank={}
for l in open('word_ranks.txt',encoding='utf8'):
    if l[0]!='#':
        w,r=l.rstrip('\n').split('|'); rank[w]=int(r)
guess={}
for l in open('guesses.txt',encoding='utf8'):
    a,b=l.strip().split('|'); guess[a]=[x.strip() for x in b.split(',') if x.strip()]
rows=[l.rstrip('\n').split('|') for l in open('labels.txt',encoding='utf8')][1:]
rows.sort(key=lambda r:r[1])
# place of a number on a straight line: page and word on the page, nothing fitted
place=np.array([N*(int(c[:3])-1+(int(c[3:])+.5)/PER)/PAGES for _,c,_ in rows])
n=len(rows)
for top in (1,5):
    D=np.array([[min(abs(rank[g]-p) for g in guess[a][:top]) for p in place] for a,_,_ in rows])
    rng=np.random.default_rng(1)
    for lim in (150,400,900):
        true=int((np.diag(D)<=lim).sum())
        null=[int((D[np.arange(n),rng.permutation(n)]<=lim).sum()) for _ in range(20000)]
        print('first %d guesses, within %d words: %d of %d; shuffled: mean %.1f, most %d'%(top,lim,true,n,np.mean(null),max(null)))
sure=[(a,w) for a,_,w in rows if w and not w.endswith('?')]
hit=[w for a,w in sure if any(rank[g]==rank[w] for g in guess[a])]
print('sure words:',len(sure),' same word among the guesses:',len(hit))
