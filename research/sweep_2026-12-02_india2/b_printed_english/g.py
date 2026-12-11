import sys,re
sys.path.insert(0,'.')
from fetch1 import fetch
SP='C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/b_printed_english'
i,pat,w=sys.argv[1],sys.argv[2],int(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 10
try: t=open(fetch(i,SP),encoding='utf8',errors='ignore').read()
except Exception as e: print('FETCHERR',str(e)[:80]); sys.exit()
for k,m in enumerate(re.finditer(pat,t,re.I)):
    if k>=n: break
    print('--',m.start(),re.sub(r'\s+',' ',t[max(0,m.start()-w):m.end()+w]))
