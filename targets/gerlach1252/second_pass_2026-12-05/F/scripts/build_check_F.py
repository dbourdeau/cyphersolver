"""build_check_F.py: IMAGE_CHECK_F.tsv = one row per target sign (targets_F.tsv) plus the signs changed on the image outside the
target list (overrides_F.tsv rows whose sign is not a target). A target with no override row was seen on its strip and found as
labelled: doubt-marked -> doubt-confirmed (doubt mark removed), slip -> slip-confirmed. Classes carry the kind (doubt/slip) of the target;
non-target rows are 'other-changed(-moderate)'. Columns as apply_E.py: page line idx old new class note crop."""
W='/home/claude/gsp/F'
T=[l.rstrip('\n').split('\t') for l in open(f'{W}/targets_F.tsv')][1:]
O={tuple(r[:3]):r for r in (l.rstrip('\n').split('\t') for l in open(f'{W}/overrides_F.tsv').read().split('\n')[1:] if l)}
NL={',','=',';',':','.','#'}
tok={}
for r in [l.rstrip('\n').split('\t') for l in open(f'{W}/first_pass/BLIND.tsv')][1:]:
    if len(r)>2: tok[(r[0],r[1])]=[t for t in r[2].split() if not (t in NL or t.startswith('{') or t.startswith('['))]
def crop(p,l): return f'crop_F_{p}_s_{(int(l[1:])-1)//4+1}.png'
out=[]
seen=set()
for r in T:
    k=(r[0],r[1],r[2]); old=r[3]; kind='doubt' if r[4] in ('doubt','both') else 'slip'; seen.add(k)
    if k in O:
        o=O[k]; new=o[3]; c=o[4]
        cls=f'{kind}-{c}'; note=o[5]
    else:
        new=old.rstrip('?') if old.endswith('?') else old
        cls=f'{kind}-confirmed'
        if old.rstrip('?')=='4R': note='closed printed 4 with flat foot (u), as the rest of this hand; key_v3.1 R3 reads it u (seen on the strip)'
        elif old.rstrip('?')=='MM': note='three-legged pi-like sign with flat top (S3 shape); key_v3.1 R4 reads it s (seen on the strip)'
        elif kind=='slip': note='sign as labelled on the strip; the slip is the scribe\'s (or the reading\'s), not the reader\'s'
        else: note='sign as labelled on the strip; doubt mark removed'
    out.append([r[0],r[1],r[2],old,new,cls,note,crop(r[0],r[1])])
for k,o in O.items():
    if k in seen: continue
    old=tok[(k[0],k[1])][int(k[2])]
    out.append([k[0],k[1],k[2],old,o[3],'other-'+o[4],o[5],crop(k[0],k[1])])
out.sort(key=lambda x:(int(x[0]),x[1],int(x[2])))
open(f'{W}/IMAGE_CHECK_F.tsv','w').write('page\tline\tidx\told\tnew\tclass\tnote\tcrop\n'+'\n'.join('\t'.join(x) for x in out)+'\n')
import collections; print(len(out), collections.Counter(x[5] for x in out))
