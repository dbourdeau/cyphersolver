# check_open.py : every number left open in a reading (<...>) must stand in one of the copies of the same volume
import re,glob
C={v:set(x.replace('.','') for f in glob.glob(f'copies/{v}-*') for x in re.findall(r'[A-Za-z]?\.?\d+',open(f,encoding='utf-8').read())) for v in('w197','w1962')}
for p in('french-large-code','german-small-code'):
    for l in open(f'reading/{p}.txt',encoding='utf-8'):
        if l[0]=='#': continue
        if l[:2]=='==':
            h=l.split('|')[0]; v='w1962' if 'w196-2' in h else 'w197'; continue
        for o in re.findall(r'<([^>]*)>',l):
            for x in o.split(','):
                x=x.replace('.','').strip().split('_')[0]
                if x not in C[v]: print(h.strip(),x)
