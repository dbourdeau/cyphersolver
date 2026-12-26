import json,sys,subprocess,os,re,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
T=[]
for n in sys.argv[2:]:
    c=json.load(open(f'man/{n}.json',encoding='utf8'))['sequences'][0]['canvases']
    for x in c:
        l=x['label']
        if re.match(r'(V\d|N\d|Front paste|Rear paste)',l):
            f=f"pg/{n}_fly_{re.sub('[^0-9A-Za-z]','_',l)}.jpg"
            if not(os.path.exists(f) and os.path.getsize(f)>3000):
                subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-o',f,x['images'][0]['resource']['@id'].replace('/full/full/','/full/520,/')])
            try: T.append((f'{n} {l}',Image.open(f).convert('RGB')))
            except Exception as e: print('missing',n,l)
h=max(i.height for _,i in T); R=-(-len(T)//6)
s=Image.new('RGB',(520*6,h*R)); d=ImageDraw.Draw(s)
for j,(l,i) in enumerate(T):
    s.paste(i,(j%6*520,j//6*h)); d.text((j%6*520+5,j//6*h+5),l,fill='red')
s.save(sys.argv[1],quality=85); print(len(T))
