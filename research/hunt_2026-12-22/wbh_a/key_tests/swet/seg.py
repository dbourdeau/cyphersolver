import glob,re
def load():
    M={}
    for f in 'abcdef':
        k=None
        for l in open(f'sw/{f}.txt',encoding='utf8'):
            if l.startswith('#'): k=l[1:].split('|')[0].strip(); M[k]=[]; M[k+'@']=l.split('|')[1].strip()
            else: M[k]+=l.split()
    return M
if __name__=='__main__':
    M=load()
    for k,v in M.items():
        if k.endswith('@'): continue
        bad=[g for g in v if not re.fullmatch(r'[0-9?]{5}|=====',g)]
        o=[];n=0
        for g in v:
            if re.fullmatch(r'00\d\d\d',g) and int(g)%25==0 and int(g)>0: o.append(f'{n}[{int(g)}]');n=0
            else:n+=1
        o.append(str(n));print(k,M[k+'@'],len(v),' '.join(o),bad)
