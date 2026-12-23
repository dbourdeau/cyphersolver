import hom as h2,json
D=h2.load(); fl=lambda x:[t for l in x for t in l]; B=fl(D['B']); A_=fl(D['A'])
F=dict(zip('12/1 1/2 3/1 3/4 1/1 3/5 3/2 1/5 3/20 1/13 1/16 1/3 2/1 5/21 1/4 2/9 4/5 47/1 4/11 6/5 6/2 2/7 1/6 3/3 3/9'.split(),'машинкодцльстгуббфязеріюп'))
F['3/3']='в'
o=h2.solve(A_+B,12,4000000,fixed=F,lam=.3); print([round(x[0],3) for x in o[:5]]); k=o[0][1]
for x in 'AB':
    print(x)
    for l in D[x]: print(''.join(k[t] for t in l).ljust(18),' '.join(l))
print({s:k[s] for s in sorted(k,key=lambda s:tuple(map(int,(s+'/0').split('/')[:2])))}); json.dump(k,open('k11512.json','w'),ensure_ascii=False)
