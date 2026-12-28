import sys,re
sys.stdout.reconfigure(encoding='utf8')
n=0
for f in ('2','12','22','32','42','52','62','72','82','92','106','116','126','136'):
    t=re.sub(r'\s+',' ',open(f+'.txt',encoding='utf8').read())
    c=0;tot=len(re.findall(r'Категор[іi]я: ',t))
    for m in re.finditer(r'Категор[іi]я: ?написи, ?зм[іi]ст',t):
        i=t.rfind('Графіті ',0,m.start()); 
        while i>0 and not re.match(r'Графіті \S{1,3} ?\d+ ?\(',t[i:i+30]): i=t.rfind('Графіті ',0,i)
        s=t[i:m.start()]; c+=1
        d=re.search(r'Датування\.(.*)',s); a=s[:d.start()] if d else s
        print(f'[{f}]',a[:520],'|| D:',(d[1][-120:] if d else ''))
    print('#####',f,tot,c)
