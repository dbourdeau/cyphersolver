import re,subprocess,time,os
s=open('diaries.html').read()
L=list(dict.fromkeys(re.findall(r'href="(/Data/[^"]+_TEI\.xml)"',s)))
print(len(L))
for u in L:
    f='tei/'+os.path.basename(u)
    if os.path.exists(f): continue
    c=subprocess.run(['curl','-s','-m','60','-o',f,'-w','%{http_code}','https://openn.library.upenn.edu'+u],capture_output=True,text=True).stdout
    if c in('403','429'): print('STOP',c);os.remove(f);break
    if c!='200': print(c,u)
    time.sleep(3)
