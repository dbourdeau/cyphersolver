import re,glob,sys,os
pat=sys.argv[1]; n=int(sys.argv[2]); fs=sorted(glob.glob('cgm/*.txt'))
c=0
for f in fs:
    t=open(f,encoding='utf8',errors='replace').read()
    for m in re.finditer(pat,t,re.I):
        c+=1; s=re.sub(r'\s+',' ',t[max(0,m.start()-n):m.end()+n]); print('##',os.path.basename(f)[:-4],m.start(),'|',s)
print(c)
