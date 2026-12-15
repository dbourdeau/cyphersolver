import os,re,sys
SP='C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/b_printed_english/'
R=re.compile(r'(?:\b\d{1,3}\s?[,.]\s?){14,}\d{1,3}\b')
C=re.compile(r'(?<![dD]e)(cypher|cipher|in code|code\b|figures)',re.I)
n=0
for fn in sorted(os.listdir(SP)):
    if not fn.endswith('.txt'): continue
    t=open(SP+fn,encoding='utf8',errors='ignore').read()
    for m in R.finditer(t):
        ctx=t[max(0,m.start()-700):m.start()]
        if C.search(ctx):
            n+=1
            print('##',fn[:-4][-30:],m.start(),'|',re.sub(r'\s+',' ',t[max(0,m.start()-250):m.end()+60]).encode('ascii','replace').decode()[:520])
print(n)
