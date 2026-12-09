"""build_check_I.py (build_check_F.py with I paths; no R3/R4 default notes, as those rules do not fire on I; kind rare added): IMAGE_CHECK_I.tsv = one row per target sign (targets_I.tsv) plus the signs changed on the image outside the
target list (overrides_I.tsv rows whose sign is not a target). A target with no override row was seen on its strip and found as
labelled: doubt-marked -> doubt-confirmed (doubt mark removed), slip -> slip-confirmed. Classes carry the kind (doubt/slip) of the target;
non-target rows are 'other-changed(-moderate)'. Columns as apply_E.py: page line idx old new class note crop."""
W='/home/claude/gsp/I'
T=[l.rstrip('\n').split('\t') for l in open(f'{W}/targets_I.tsv')][1:]
O={tuple(r[:3]):r for r in (l.rstrip('\n').split('\t') for l in open(f'{W}/overrides_I.tsv').read().split('\n')[1:] if l)}
NL={',','=',';',':','.','#'}
tok={}
for r in [l.rstrip('\n').split('\t') for l in open(f'{W}/first_pass/BLIND.tsv')][1:]:
    if len(r)>2: tok[(r[0],r[1])]=[t for t in r[2].split() if not (t in NL or t.startswith('{') or t.startswith('['))]
import os
def crop(p,l,i=None):
    c=f'crop_I_{p}_{l}_t{i}' if i is not None else ''
    m=[f for f in os.listdir(f'{W}/crops') if f.startswith(c+'_') or f==c+'.png'] if c else []
    return ';'.join(sorted(m)) or f'crop_I_{p}_s_{(int(l[1:])-1)//4+1}.png'
out=[]
seen=set()
for r in T:
    k=(r[0],r[1],r[2]); old=r[3]; kind='doubt' if r[4] in ('doubt','both') else r[4]; seen.add(k)
    if k in O:
        o=O[k]; new=o[3]; c=o[4]
        cls=f'{kind}-{c}'; note=o[5]
    else:
        new=old.rstrip('?') if old.endswith('?') else old
        cls=f'{kind}-confirmed'
        if kind=='slip': note='sign as labelled on the strip; the slip is the scribe\'s (or the reading\'s), not the reader\'s'
        elif kind=='rare': note='Kohn-sheet sign as labelled (seen on the image)'
        else: note='sign as labelled on the strip; doubt mark removed'
    out.append([r[0],r[1],r[2],old,new,cls,note,crop(r[0],r[1],r[2])])
for k,o in O.items():
    if k in seen: continue
    old=tok[(k[0],k[1])][int(k[2])]
    out.append([k[0],k[1],k[2],old,o[3],'other-'+o[4],o[5],crop(k[0],k[1],k[2])])
out.sort(key=lambda x:(int(x[0]),x[1],int(x[2])))
open(f'{W}/IMAGE_CHECK_I.tsv','w').write('page\tline\tidx\told\tnew\tclass\tnote\tcrop\n'+'\n'.join('\t'.join(x) for x in out)+'\n')
import collections; print(len(out), collections.Counter(x[5] for x in out))
