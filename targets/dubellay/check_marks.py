"""Check that a reading gives every enciphered letter, or marks the change.
usage: python check_marks.py [30jun1529 | 17oct1529 | 22oct1529]
A letter put right as [x] still shows as a difference; anything else that shows is an unmarked change.
Compares each cipher run of the key output with the reading, in order. Ignored: case, accents, punctuation, spaces, u/v, i/j.
In the reading [x] = letters supplied (not in the cipher), {x} = letters in the cipher but not wanted, <...> = one sign for a person."""
import re, os, sys, difflib, unicodedata
D=os.path.dirname(os.path.abspath(__file__)); N=sys.argv[1] if len(sys.argv)>1 else '30jun1529'
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('œ','oe'))
    s=''.join(c for c in s if not unicodedata.combining(c)).replace('v','u').replace('j','i')
    return re.sub('[^a-z#]','',s)
rd=lambda p: open(os.path.join(D,'texts',p),encoding='utf8').read()
def body(s):
    s=s[s.index('## Reading'):]; s=re.split(r'\n## ',s[3:])[0]
    s=re.sub(r'<[^>]*>','#',s); s=re.sub(r'\[\?([^\]]*)\]',r'\1',s); s=re.sub(r'\[[^\]]*\]','',s)
    return norm(s.replace('{','').replace('}',''))
runs=[]; cur=''
if N=='22oct1529':
    for l in rd(N+'_transcription.txt').splitlines():
        if l.startswith('#') or not l.strip(): continue
        t=l.split(' ',1)[1] if ' ' in l else ''
        t=re.sub(r'\{[^}]* for ([a-z])\}',r'\1',t)
        t=t.replace('{e?}','e').replace('{?c}','c').replace('{u: ?i}','u').replace('{▵: s}','s').replace('{s, written above}','s').replace('{ʊ}','s').replace('{✗ ✝}','ee')
        t=t.replace('[R=faict]',' faict ').replace('[V=bien]',' bien ').replace('[4: madame]',' madame ').replace('[MADAME]',' madame ')
        t=re.sub(r'\{[^}]*\}','',t); t=re.sub(r'\([^)]*struck[^)]*\)','',t)
        for q in re.findall(r'\[[^\]]*(?:\[[^\]]*\][^\]]*)*\]|[^\[]+',t):
            if q[0]=='[':
                if cur: runs.append((l[:3],cur)); cur=''
            else: cur+=norm(q.replace('|',''))
else:
    for l in rd(N+'_decode.txt').splitlines():
        if l.startswith('#') or not l.strip(): continue
        a,t=l.split(' ',1)
        for q in re.findall(r'\[[^\]]*\]|<[^>]*>|[^\[<]+',t):
            if q[0] in '[<':
                if cur: runs.append((a,cur)); cur=''
            else: cur+=norm(q)
if cur: runs.append(('end',cur))
R=body(rd(N+'_reading.md')); pos=0; bad=0
for a,r in runs:
    i=R.find(r,pos)
    if i>=0 and i-pos<(2500 if len(r)>7 else 80): pos=i+len(r); continue
    # place the run by its longest common stretch, then compare there
    z=R[pos:pos+2500]; b=difflib.SequenceMatcher(None,r,z,False).find_longest_match(0,len(r),0,len(z))
    st=max(0,b.b-b.a-3); w=z[st:b.b-b.a+len(r)+4]
    k=[x for x in difflib.SequenceMatcher(None,r,w,False).get_matching_blocks() if x.size]
    if not k: bad+=1; print(a,'not found:',r); continue
    pos+=st+k[-1].b+k[-1].size; g=w[k[0].b:k[-1].b+k[-1].size]
    if g==r: continue
    bad+=1; ops=[(r[o[1]-3 if o[1]>2 else 0:o[2]+3],g[o[3]-3 if o[3]>2 else 0:o[4]+3]) for o in difflib.SequenceMatcher(None,r,g,False).get_opcodes() if o[0]!='equal']
    print(a,'cipher/reading:',ops)
print(N,'cipher runs',len(runs),'| runs with a difference',bad,'(each should fall at a [ ] in the reading)')
# words of the reading that hold at least one enciphered letter, and the marked places among them
s=rd(N+'_reading.md'); s=s[s.index('## Reading'):]; s=re.split(r'\n## ',s[3:])[0]
s=re.sub(r'<[^>]*>',' # ',s); s=re.sub(r"['’\-]",' ',re.sub(r"\[['’]",'[',s)).split('\n',1)[1]
W=[(w,norm(re.sub(r'\[[^\]]*\]','',re.sub(r'\[\?([^\]]*)\]',r'\1',w)))) for w in s.split()]
W=[(w,n) for w,n in W if n]; T=''.join(n for w,n in W); own=[k for k,(w,n) in enumerate(W) for _ in n]; hit=set(); pos=0
off=0
for a,r in runs:
    i=T.find(r,pos)
    if i<0 or i-pos>=(2500 if len(r)>7 else 80):
        z=T[pos:pos+2500]; m=[x for x in difflib.SequenceMatcher(None,r,z,False).get_matching_blocks() if x.size]
        b=difflib.SequenceMatcher(None,r,z,False).find_longest_match(0,len(r),0,len(z)); i=pos+max(0,b.b-b.a); e=i+len(r)-1
    else: e=i+len(r)
    hit|={own[q] for q in range(i,min(e,len(own)))}; pos=e
for k,(w,n) in enumerate(W):
    if n=='#': hit.add(k)
mk=[W[k][0] for k in sorted(hit) if re.search(r'[\[{]',W[k][0])]
print('cipher words',len(hit),'marked',len(mk),mk,'share',round(1-len(mk)/len(hit),3))
