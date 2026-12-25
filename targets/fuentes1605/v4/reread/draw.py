import random,datetime
# lines of each *_cipher.txt (one manuscript line per file line), counted with wc -l only
n={'N6':16,'N8':11,'N9':22,'N16':24,'N17':19,'N19':17,'N20':10}
r=random.Random('fuentes1605 reread 2026-12-23')
print('Draw of 5 cipher lines per letter, written',datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
print('before the images or our cipher transcriptions of these seven letters were opened by this agent.')
for k in n: print(k,'of',n[k],':',*sorted(r.sample(range(1,n[k]+1),5)))
