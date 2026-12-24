import re,random,difflib,subprocess
R='<local clone of this repository>'
t=subprocess.run(['git','-C',R,'show','e93f13e:targets/wolfsen1673/transcription.txt'],capture_output=True,text=True,check=True).stdout
want=['62-%02d'%i for i in (5,6,7,8,9,10,11,12,19,20,21)]
ref=[]
for l in t.splitlines():
    if l[:5] in want: ref+=re.findall(r'\d+',re.sub(r'\{.*?\}',' ',l[5:]))
def rd(p):
    d={}
    for l in open(p):
        m=re.match(r'(A\d) l\d: (.*)',l)
        if m: d.setdefault(m[1],[]).extend(re.findall(r'\d+',re.sub(r'\{.*?\}',' ',m[2])))
    return [x for k in sorted(d) for x in d[k]]
def s(a,b):
    return sum(x.size for x in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks())/max(len(a),len(b))
random.seed(20261224)
for n in 'XY':
    r=rd(f'lectures/{n}.txt'); c=[]
    for _ in range(200):
        q=r[:];random.shuffle(q);c.append(s(ref,q))
    print(n,'ref',len(ref),'copie',len(r),'accord',round(s(ref,r),4),'identique',ref==r,'temoins max',round(max(c),3),'moy',round(sum(c)/200,3))
