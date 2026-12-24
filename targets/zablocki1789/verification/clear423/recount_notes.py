"""recount_notes.py (run in targets/zablocki1789), written AFTER score_16.py had run: reader H of Nos 59 and 63 ends with a line "Notes on the layout" that both score_16.py and the
published share counter (v10_relabel.measure_text) took for text. Same counts without that line."""
import re
src=open('verification/clear423/score_16.py',encoding='utf-8').read(); exec(src[:src.index("print('clear words'")]+src[src.index("def body("):src.index("lab={}")])
for n,L in ((59,'R63'),(63,'R61')):
    t=open(f'readings/raw_H/READING_{L}.md',encoding='utf-8').read(); x=re.sub(r'(?m)^Notes on the layout.*$','',t)
    cl=[l for l in open(V+f'clear_No{n}.txt',encoding='utf-8') if not re.match(r'\[s\d+\]$',l)]
    a=acc(x,cl); nc=[z for z in a if not z[0].lstrip("«»\"'(")[:1].isupper()]; r=lambda q:f'{sum(z[1] for z in q)}/{len(q)} = {sum(z[1] for z in q)/len(q):.3f}'
    print(f'No {n} reader H: right {r(a)}; without capitalised words {r(nc)}; published share',v.measure_text(t)['share'],'-> without the note line',v.measure_text(x)['share'])
