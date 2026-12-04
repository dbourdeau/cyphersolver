import re,sys,glob,os
sys.path.insert(0,'<workdir>/zab_reading_b3b')
import nb
DEC='<workdir>/zablocki1780/stamp_decode_b3_114906'
RD={'292':'w5_114316','293':'w6_114539','294':'w6_114539','296':'w7_114906','297':'w7_114906','298a':'w8_114732','298b':'w8_114732','298slip':'w8_114732','300':'w9_114601'}
d=sys.argv[1]
cf=f'<workdir>/zablocki1780/stamp_read_b3_zab_read_b3_{RD[d]}/CIPHER_No{d}.txt'
ciph={}
for l in open(cf,encoding='utf-8'):
    if l.startswith('#'): print(l.rstrip()); continue
    if l.strip(): ciph[l.split()[0]]=l.rstrip()
seen=set()
for l in open(f'{DEC}/DECODE_No{d}.txt',encoding='utf-8'):
    if l.startswith('#'): continue
    print(l.rstrip()); lid=l.split()[0]
    if '-c' in sys.argv: print('   C:',ciph.get(lid,'?'))
    # T values with other values
    c=ciph.get(lid,'')
    for g in re.sub(r'\{[^}]*\}',' ',c.split(' #')[0]).split()[1:]:
        raw=g.replace('^','').lstrip('~'); cc=raw.replace('?','').replace('_','')
        v=nb.key.get(cc) or nb.key.get(re.sub(r'[a-z]$','',cc))
        if not re.match(r'\d',cc): continue
        if '?' in raw:
            print(f'     ?{cc}: key={v[1]+"/"+v[2]+" ov="+v[4] if v else None}')
            if cc not in seen and (not v or v[2] not in 'SPT'): seen.add(cc); nb.show(cc,3)
        elif not v or v[2] not in ('S','P','T'):
            if cc not in seen and not cc in('3371','3377','3378','3380','3381','3382','3383','3374'): seen.add(cc); nb.show(cc,4)
        elif v[2]=='T': print(f'     T {cc}={v[1]} ov={v[4]}')
