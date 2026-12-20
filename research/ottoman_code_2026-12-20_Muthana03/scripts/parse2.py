# Robust parser: takes <pre class="ciphertext">, drops header span and footnote markers.
import re,html,json,glob,os,datetime
M={m:i for i,m in enumerate('january february march april may june july august september october november december'.split(),1)}
def clean(t): return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',t)).split())
out={}
for f in sorted(glob.glob('raw/*.html')):
    cid=int(os.path.basename(f)[:-5]); t=open(f,encoding='utf-8',errors='replace').read()
    title=clean(re.search(r'<title>(.*?)</title>',t,re.S).group(1)).split(' · ')[0]
    pres=re.findall(r'<pre class="ciphertext">(.*?)</pre>',t,re.S)
    hdr=' | '.join(clean(h) for p in pres for h in re.findall(r'<span class="msg-header">(.*?)</span>',p,re.S))
    body=''
    for p in pres:
        p=re.sub(r'<span class="msg-header">.*?</span>','',p,flags=re.S)
        p=re.sub(r'<sup.*?</sup>','',p,flags=re.S)
        body+=' '+clean(p)
    toks=body.split()
    digs=[];sig=[]
    for k in toks:
        k2=k.strip('.,;:')
        if re.fullmatch(r'\[?[\d.?\[\]]+\]?',k2) and re.search(r'\d',k2):
            digs.append(re.sub(r'[\[\]]','',k2).replace('.','?'))
        else: sig.append(k)
    notes=[clean(n) for n in re.findall(r'<li id="note-\d+"[^>]*>(.*?)</li>',t,re.S)]
    dl=dict((clean(a),clean(b)) for a,b in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>',t,re.S))
    m=re.search(r'(\d{1,2}) (\w+) (\d{4})',dl.get('Date',''))
    d=datetime.date(int(m.group(3)),M[m.group(2).lower()],int(m.group(1))) if m and m.group(2).lower() in M else None
    ser=re.search(r'N[or]\.?\s*(\d+)\s*[-/]\s*(\d+)',hdr)
    fs=re.search(r'groups of four:\s*([\d\s?.\[\]]+)',clean(t))
    out[cid]=dict(id=cid,title=title,date=str(d) if d else None,half=(f"{d.year}H{1 if d.month<=6 else 2}" if d else None),
        ser=ser.groups() if ser else None,hdr=hdr,toks=digs,words=sig,notes=notes,ctype=dl.get('Cipher type and key',''),
        fromto=dl.get('From / to',''),decr=dl.get('Decryption',''),site4=fs.group(1).split() if fs else None)
json.dump(out,open('corpus2.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    for k,v in sorted(out.items(),key=lambda kv:str(kv[1]['date'])):
        odd=[x for x in v['toks'] if len(x)!=5 or '?' in x]
        print(k,v['date'],v['ser'],len(v['toks']),'odd',odd[:8],'words',v['words'][:6],'|',v['fromto'][:60])
