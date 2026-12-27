"""Is a bell string an alphabet, forwards or backwards? Best local match against the 23-letter Latin alphabet, against shuffled letters."""
import random,difflib
ABC='abcdefghiklmnopqrstvxyz'
def lcs(a,b):
    d=[[0]*(len(b)+1) for _ in range(len(a)+1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b): d[i+1][j+1]=d[i][j]+1 if x==y else max(d[i][j+1],d[i+1][j])
    return d[-1][-1]
random.seed(2)
T={'Plzen-sever, late 15th c. (Founova 2020, no. 2, p. 119)':'zxomtsrhponmikyigxedrba',
   'second enigmatic bell, 15th-16th c. (same, p. 209)':'afcoadtxashoo','Soehlde, before the refrain':'acgnqvw','Soehlde, second':'lcgnqvw',
   'Kraecklinge, line 2':'ncdcagninprvvo','Kraecklinge, line 1':'mnenieimpariages'}
for k,s in T.items():
    for n,x in (('forwards',s),('backwards',s[::-1])):
        o=lcs(x,ABC); N=20000; c=sum(lcs(''.join(random.sample(x,len(x))),ABC)>=o for _ in range(N))
        print('%-56s %-9s %d of %d letters in alphabetical order, p = %.5f'%(k,n,o,len(x),(c+1)/(N+1)))
x=T[next(iter(T))][::-1]; print(x); print(ABC); print(''.join('|' if a==b else ' ' for a,b in zip(x,ABC)),sum(a==b for a,b in zip(x,ABC)),'of',len(x),'letters stand in their own place')
print('\nLetters in their own place, best offset (string slid along the alphabet, no gaps):')
def best(x): return max((sum(x[i]==ABC[i+o] for i in range(len(x)) if 0<=i+o<len(ABC)),o) for o in range(-len(x)+3,len(ABC)-2))
for k,s in T.items():
    for n,x in (('forwards',s),('backwards',s[::-1])):
        b,o=best(x); N=20000; c=sum(best(random.sample(x,len(x)))[0]>=b for _ in range(N))
        print('%-56s %-9s %d of %d at offset %d, p = %.5f'%(k,n,b,len(x),o,(c+1)/(N+1)))
