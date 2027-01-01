"""Apply the Armenian scribal cipher systems described by A. G. Abrahamyan (1959, ch. IX) to a string.
usage: arm_tables.py STRING ...   Systems: three rank swaps, neighbour pairs, +1/-1, reversed alphabet, rail fence, sums."""
import sys
A='աբգդեզէըթժիլխծկհձղճմյնշոչպջռսվտրցւփք'
R=[A[i:i+9] for i in range(0,36,9)]
def swap(p):  # p: rank -> rank
    return {c:R[p[r]][i] for r in range(4) for i,c in enumerate(R[r])}
T={'swap 1-1000,10-100':swap([3,2,1,0]),'swap 1-100,10-1000':swap([2,3,0,1]),'swap 1-10,100-1000':swap([1,0,3,2]),
 'pairs':{c:A[i^1] for i,c in enumerate(A)},'next':{c:A[(i+1)%36] for i,c in enumerate(A)},'prev':{c:A[i-1] for i,c in enumerate(A)},
 'reversed':{c:A[35-i] for i,c in enumerate(A)},'in-rank reversed':{c:R[r][8-i] for r in range(4) for i,c in enumerate(R[r])}}
V={c:(i%9+1)*10**(i//9) for i,c in enumerate(A)}
def fence(s):
    h=(len(s)+1)//2; a,b=s[:h],s[h:]; return ''.join(x+y for x,y in zip(a,b+' '))
if __name__=='__main__':
    for s in sys.argv[1:]:
        s=s.replace(' ',''); print('==',s,len(s))
        for n,t in T.items():
            d=''.join(t.get(c,c) for c in s); print(f'  {n:22}{d}')
        print('  reverse',s[::-1],' fence',fence(s),' unfence',s[::2],s[1::2])
        print('  values',[V.get(c) for c in s])
