"""python detect_test2.py : held-out pages, the notice types missing from detect_test.py test. Offline."""
import sys; sys.argv=['x']; import detect_test as d
its=[x for x in d.made+d.real if x[0] in ('Caesar','Atbash','reversed','keyed substitution, groups of 5','digits, page.line','Times mixed','Times no vowels, respaced')]
print('NEW detect.py, held-out pages, noise 0 / 4 / 10 / 18 per cent')
R={n:d.rate(d.TEST,its,d.detect.find,n,6) for n in (0,.04,.1,.18)}
for t in R[0]: print('  %-36s'%t,'  '.join('%d/%d'%tuple(R[n][t]) for n in R))
print('false Caesar/Atbash/reversed readings:',[t[a:b][:60].replace('\n','|')+' '+k for _,_,t in d.TEST for _,k,a,b in d.detect.find(t) if k[0]=='C'])
