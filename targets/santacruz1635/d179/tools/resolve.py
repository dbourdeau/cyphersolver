import re,sys
sys.path.insert(0,'/tmp/r29a')
from lang import lm
M=lm.load('es-golden-age',spaces=False)
exec(open('key.py').read())
src=open('../../../targets/santacruz1635/brackxm/d179_cipher.md',encoding='utf-8').read()
pages=re.split(r'\n# ',src)
A={'3':'3or','1c':'L c','Lc':'L c','1u':'lu','ch':'c h','Ch':'c h','7L':'72','Lo':'L o','i':'e','u':'Uhook','Δ':'Delta','I':'Ibar','T':'Tedge','&':'&edge','el':'en'}
def val(u):
    if u in('Ibar','Tedge','&edge'): return ''
    v=K.get(u); 
    if v is None: return '['+u+']'
    return '' if v=='∅' else v
def sc(s): 
    s=lm.norm(re.sub(r'\[[^\]]*\]','',s),spaces=False)
    return M.score(s) if len(s)>3 else 0
pi=int(sys.argv[1])
blocks=re.findall(r'```\n(.*?)```',pages[pi],re.S)
n=0
for b in blocks:
  for line in b.split('\n'):
    if not line.strip(): continue
    n+=1
    segs=line.split('(clear:)')
    items=[]
    for t in segs[0].replace('.',' ').split(): items.append(('t',t))
    for sg in segs[1:]:
        parts=re.split(r'\s{2,}',sg.strip(),maxsplit=1)
        items.append(('c',parts[0].strip()))
        if len(parts)>1:
            for t in parts[1].replace('.',' ').split(): items.append(('t',t))
    toks=[]
    for k,t in items:
        if k=='c': toks.append('CLEAR{'+t+'}')
        else: toks+=A.get(t,t).split()
    beam=[([], '')]
    for t in toks:
        opts=['L','1'] if t=='1' else (['Z','Za','Ze','Zi'] if t=='Z' else (['o','3'] if t=='3or' else [t]))
        nb=[]
        for lab,txt in beam:
            for o in opts: nb.append((lab+[o],txt+('' if o.startswith('CLEAR') else val(o))))
        nb.sort(key=lambda x:-sc(x[1])); beam=nb[:40]
    lab,txt=beam[0]
    print(f'{pi+7}.{n:02d}\t'+' '.join(lab))
