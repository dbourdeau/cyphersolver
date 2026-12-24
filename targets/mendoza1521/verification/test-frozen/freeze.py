import subprocess,sys,collections,json,re
sys.argv=['x','copies/train_A.txt','plain_expanded.txt']
out=subprocess.run([sys.executable,'-I','-B','align.py','copies/train_A.txt','plain_expanded.txt'],capture_output=True,text=True).stdout
open('alignment_train.txt','w').write(out)
rows=re.findall(r'^(\S+) (\d+) (\[\(.*\])$',out,re.M); key={}
for s,n,l in rows:
    l=eval(l); n=int(n)
    if s.startswith('NEW') or s=='[...]' or n<2: continue
    key[s]=dict(value=l[0][0],agree=l[0][1],n=n)
json.dump(key,open('key.json','w'),indent=1,ensure_ascii=False)
print(re.search('END.*',out).group()); print(len(key),{k:(v['value'] or 'NULL',v['agree'],v['n']) for k,v in key.items()})
print('accord train',sum(v['agree'] for v in key.values()),'/',sum(v['n'] for v in key.values()))
print([l for l in out.splitlines() if '<' in l or re.search(r'(:· .*){4}',l)][:20])
