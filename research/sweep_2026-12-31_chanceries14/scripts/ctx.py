import sys,re,hashlib,html
S='/tmp/claude-0/s/285542918479/scratchpad/cache/'
i,pat,w=sys.argv[1],sys.argv[2],int(sys.argv[3])
x=open(S+hashlib.sha1(f'https://archive.org/stream/{i}/{i}_djvu.txt'.encode()).hexdigest(),errors='ignore').read()
for m in re.finditer(pat,x): print('@@',m.start(),re.sub(r'\s+',' ',x[max(0,m.start()-w):m.end()+w]),'\n')
