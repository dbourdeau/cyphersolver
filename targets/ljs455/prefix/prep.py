import re,numpy as np
MAP={'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ئ':'ي','ؤ':'و','ة':'ه','ء':''}
AL='ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
IX={c:i for i,c in enumerate(AL)}
def norm(t): return ''.join(c for c in (MAP.get(c,c) for c in t) if c in IX)
def load(fn):
    t=open(fn,encoding='utf8').read().split('#META#Header#End#')[-1]
    t=re.sub(r'(PageV\w+|ms\d+|~~|[#|$%@A-Za-z0-9_\[\]()«»:.,;!?/\\-])',' ',t)
    return norm(t)
if __name__=='__main__':
    for n in ['jaldaki','jawbari','biruni','mansuri','baytar']:
        s=load(f'corpus/{n}.txt'); print(n,len(s)); open(f'corpus/{n}.let','w',encoding='utf8').write(s)
