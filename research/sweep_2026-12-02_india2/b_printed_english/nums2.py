import os,re
SP='C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/b_printed_english/'
R=re.compile(r'(?:\b\d{2,6}[ .,]{1,3}){10,}\d{2,6}\b')
C=re.compile(r'(?<![dD]e)(cypher|cipher|in code)',re.I)
n=0
for fn in sorted(os.listdir(SP)):
    if not fn.endswith('.txt'): continue
    t=open(SP+fn,encoding='utf8',errors='ignore').read()
    last=-99999
    for m in R.finditer(t):
        if m.start()-last<3000: continue
        ctx=t[max(0,m.start()-1500):m.start()+300]
        if C.search(ctx):
            last=m.start(); n+=1
            print('##',fn[:-4][-24:],m.start(),'|',re.sub(r'\s+',' ',t[max(0,m.start()-200):m.start()+120]).encode('ascii','replace').decode())
print(n)
