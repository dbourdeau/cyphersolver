import sys,re,csv
sys.argv=['x','/home/claude/bb_ogrodzki/keySpa/key_spa_v4.tsv','/dev/null']
src=open('/home/claude/bb_ogrodzki/r4/decode.py').read().split("if __name__=='__main__':")[0]
src=src.replace("for l in open(txf):","for l in []:")
exec(src)
names={'s587R':'page_A','s584':'page_B','s582L':'page_C','s582R':'page_D'}
summary=[]
for t,nm in names.items():
    out=[];n=0;empty=0;unread=0
    for l in open(f'/home/claude/nearmiss_5Dec/_scorer_ogrodzki/tests/out/conv/tx_{t}.txt'):
        if l.startswith('#') or not l.strip() or l.startswith('CW'): continue
        lab,rest=l.split(None,1); rest=re.sub(r'\{.*?\}','',rest)
        toks=[]
        for d in decode_line(rest.split()):
            if d['cls']=='null': continue
            n+=1
            if d['cls']=='N': unread+=1; toks.append(d['v'])
            elif d['v']=='': empty+=1; toks.append('∅')
            else: toks.append(d['v'])
        out.append(f"L{int(lab[-2:]):02d}  "+' | '.join(toks))
    hdr=(f"# {nm}: a Polish diplomatic letter of the 1770s, decoded group by group. Each group is separated by ' | '.\n"
         f"# Groups shown: {n}. Of these, {empty} are shown as ∅ (the group's value is cut to nothing by a mark on the manuscript) and {unread} have no value (shown as [number]).\n"
         f"# Nulls (dummy groups) are already removed. Line labels are manuscript lines.\n")
    open(f'/home/claude/nearmiss_5Dec/_scorer_ogrodzki/tests/out/packet/{nm}.txt','w').write(hdr+'\n'.join(out)+'\n')
    summary.append(f'{nm}\t{t}\t{n}\t{empty}\t{unread}')
open('/home/claude/nearmiss_5Dec/_scorer_ogrodzki/tests/out/packet/PACKET_MAP_PRIVATE.tsv','w').write('packet\tpage\tgroups_shown\tempty\tunread\n'+'\n'.join(summary)+'\n')
print('\n'.join(summary))
