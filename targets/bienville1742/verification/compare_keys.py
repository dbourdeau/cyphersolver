"""The 20 commonest values of this key against the key files of the repository (path holds "key", under 300 KB, 8 or more of the numbers).

    python3 targets/bienville1742/verification/compare_keys.py      from the repository root, about 20 s
Its own folder is left out.
"""
import glob,re,os,time
K={'366':'s','61':'t','365':'r','71':'n','20':'e','30':'de','195':'i','475':'a','76':'u','200':'le','270':'ch','327':'co','117':'en','151':'re','60':'p','209':'ce','140':'la','229':'te','158':'se','353':'s'}
res=[];t=time.time();nf=0
fs=set(glob.glob('targets/*/*key*.[tcj]s*'))|set(glob.glob('targets/*/*/*key*.[tcj]s*'))|set(glob.glob('targets/*/key*/*.[tc]sv'))
for f in sorted(fs):
    if 'bienville1742' in f: continue
    if time.time()-t>70: print('stopped at',f); break
    if os.path.getsize(f)>300000: continue
    nf+=1; seen={}
    for a,b in re.findall(r'\b(\d{1,3})"?[\t,:]+ ?"?([a-zA-Z]{1,6})\b',open(f,encoding='utf-8',errors='replace').read()): seen.setdefault(a,b.lower())
    n=sum(k in seen for k in K); h=[k for k in K if seen.get(k)==K[k]]
    if n>=8: res.append((len(h),n,f,h))
res.sort(reverse=True); print(nf,'files',len(res),'with 8+ of the numbers'); [print(*r) for r in res[:8]]
