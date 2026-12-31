import re
K=dict(zip('abcdefghiklmnopqrstuvwxyz','péygm?aocxktbrlzduienfqsv'))
K.update(b='h',f='z',q='w')  # f, q from the place names: Sztabinki, Porzecze, Wilna
for l in open(__file__.replace('decode.py','ct.txt')):
  if l[0]=='#': print(l.strip()); continue
  print(''.join(K.get(c,c) for c in l.strip()),'   |',l.strip())
