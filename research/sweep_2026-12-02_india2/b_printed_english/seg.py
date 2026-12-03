import sys,re
SP='C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/b_printed_english/'
t=open(SP+sys.argv[1]+'.txt',encoding='utf8',errors='ignore').read()
a=int(sys.argv[2]);b=int(sys.argv[3])
print(re.sub(r'\s+',' ',t[a:b]).encode('ascii','replace').decode())
