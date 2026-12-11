import sys,re,csv
sys.argv=['x','C:/cb/p6/j1/tools/key_spa_v4.tsv','NUL']
src=open('C:/cb/p6/j1/tools/decode.py',encoding='utf-8').read().split("if __name__=='__main__':")[0]
src=src.replace("for l in open(txf):","for l in []:")
exec(src)
names={'s584':'page_B'}
summary=[]
for t,nm in names.items():
    out=[];n=0;empty=0;unread=0
    for l in open(f'C:/cb/p6/j1/score/s1_convert/tx_{t}.txt',encoding='utf-8'):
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
    open(f'C:/cb/p6/j1/score/s3_packet/{nm}.txt','w',encoding='utf-8').write(hdr+'\n'.join(out)+'\n')
    summary.append(f'{nm}\t{t}\t{n}\t{empty}\t{unread}')
open('C:/cb/p6/j1/score/s3_packet/PACKET_MAP_PRIVATE.tsv','w',encoding='utf-8').write('packet\tpage\tgroups_shown\tempty\tunread\n'+'\n'.join(summary)+'\n')
print('\n'.join(summary))
