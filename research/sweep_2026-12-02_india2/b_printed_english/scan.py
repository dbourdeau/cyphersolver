import sys,re,time
sys.path.insert(0,'.')
from fetch1 import fetch
SP='C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/b_printed_english'
RX=re.compile(r'(?<![dD]e)(cypher|cipher|cyphered|ciphered)|in code\b|code language|secret language|figures only|in figures',re.I)
bad=re.compile(r'mere (cypher|cipher)|a (mere )?(cypher|cipher)\b|Cypher Code|Crest|ciphering|write and cipher|cypher[s]? in the hands',re.I)
W=int(sys.argv[1]); ids=sys.argv[2:]
for i in ids:
    try: t=open(fetch(i,SP),encoding='utf8',errors='ignore').read()
    except Exception as e: print('##',i,'FETCHERR',str(e)[:60]); continue
    last=-9999; n=0; tot=0
    for m in RX.finditer(t):
        tot+=1
        if m.start()-last<W: continue
        c=re.sub(r'\s+',' ',t[max(0,m.start()-W):m.end()+W]).encode('ascii','replace').decode()
        if bad.search(c): continue
        last=m.start(); n+=1
        print('##',i[-14:],m.start(),'|',c)
    print('== done',i,len(t),tot,n,flush=True)
    time.sleep(1)
