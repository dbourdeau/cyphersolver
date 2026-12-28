"""Round 4: list the numbered leaves just inside the binder's blanks: for each volume, the 6 numbered leaf canvases before the last 2 (and for 'both' volumes also the 6 after the first 2).
usage: python3 r4_ends.py <manifest dir> <outlist> <width>"""
import sys,json,re,os
md,out,W=sys.argv[1:4]
END=[10,44,47,48,51,52,53,54,55,56,57,59,61,62,63,64,65,66,67,70,71,72,73,74,75,78,79,81,82,85,86]; BOTH=[68,87]
L=[]
isf=lambda c: re.match(r'fol\.? ?\d',str(c.get('label','')),re.I)
for n in END+BOTH:
    f=f'{md}/Barocci_{n}.json'
    if not os.path.exists(f): print('no manifest',n); continue
    C=[c for c in json.load(open(f))['sequences'][0]['canvases'] if isf(c)]
    pick=C[-8:-2]+(C[2:8] if n in BOTH else [])
    for c in pick:
        iid=c['images'][0]['resource']['service']['@id']; lab=re.sub(r'[^A-Za-z0-9]+','_',c['label']).strip('_')
        L.append(f"{iid}/full/{W},/0/default.jpg img/ends/Barocci_{n}__{lab}.jpg")
open(out,'w').write('\n'.join(L)+'\n'); print(len(L))
