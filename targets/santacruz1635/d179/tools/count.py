import re,sys,json
t=open(sys.argv[1]).read()
res={}
for pg in re.split(r'\n## ',t)[1:]:
    name,body=pg.split('\n',1)
    body=re.sub(r'«[^»]*»','',body,flags=re.S)
    w=re.findall(r"\[[^\]]+\]|[A-Za-zñçÑáéíóúü'0-9]+",body)
    h=[x for x in w if x.startswith('[')]; u=[x for x in h if x=='[?]']
    res[name]=(len(w),len(h),len(u))
T=sum(v[0] for v in res.values()); H=sum(v[1] for v in res.values()); U=sum(v[2] for v in res.values())
for k,v in res.items(): print(k,v,round(1-v[1]/v[0],3))
print('total',T,H,U,round(1-H/T,3))
