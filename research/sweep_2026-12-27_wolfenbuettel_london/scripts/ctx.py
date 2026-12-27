import re,glob,sys,os
d,rx=sys.argv[1:3]; n=int(sys.argv[3]) if len(sys.argv)>3 else 110
for f in sorted(glob.glob(d+'/*.txt')):
    t=re.sub(r'\s+',' ',open(f,encoding='utf8').read()); last=-999
    for m in re.finditer(rx,t,re.I):
        if m.start()-last<n: continue
        last=m.start(); print(os.path.basename(f)[:34].replace('Cod_Guelf_',''),'|',t[max(0,m.start()-n):m.end()+n])
