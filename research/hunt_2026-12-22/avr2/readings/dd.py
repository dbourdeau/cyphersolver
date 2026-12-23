from dc import W,ALS,d
import itertools
for A in('g_ьюя','g_юяь','nog_юяь'):
  AA=ALS[A]; print('#',A)
  for c in W:
    c=c.replace('штє','штс').replace('ґ','ґ' if 'g_' in A[:2] else 'г'); w=c.split(); o=4; r=[]
    for x in w:
        p=d(x,o,AA); r.append(p[:-2]+'('+p[-2:]+')'); o+=len(x)-2
    print(c.ljust(44),' '.join(r))
