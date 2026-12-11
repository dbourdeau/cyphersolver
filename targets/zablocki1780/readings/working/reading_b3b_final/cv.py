import sys,re
out=[];cur=''
for l in open(f'work/v{sys.argv[1]}.txt',encoding='utf-8'):
    l=l.rstrip()
    if l.startswith('#') and not l.startswith('## '): continue
    if l.startswith('   C:'):
        if len(sys.argv)>2: out.append(l)
        continue
    if l.startswith('## '): cur=l[3:].split(' own=')[0]; out.append(l); continue
    if l.startswith('   <'): out[-1]='  ['+cur+' <'+' '.join(l.split()[-2:])+' |'; continue
    if l.startswith('   >'): out[-1]+=' '.join(l.split()[1:3])+']'; continue
    out.append(re.sub(r'^     ','  ',l))
print('\n'.join(out))
