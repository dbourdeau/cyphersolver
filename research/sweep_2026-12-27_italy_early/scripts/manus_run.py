import sys,os,re,json,time
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from manus import post
T=[('AND',x) for x in 'crittografia crittografico crittografica crittografici crittografiche crittogramma crittogrammi criptato criptata criptografia criptografico cifrato cifrata cifrati cifrate cifrario decifrato indecifrabile indecifrabili indecifrati indecifrata enigmatica cryptographia pseudoalfabeto'.split()]+[('ONLY',x) for x in ['in cifra','scrittura segreta','caratteri ignoti','caratteri sconosciuti','segni non identificati','segni non decifrati','segni incomprensibili','alfabeto segreto','alfabeto cifrato','alfabeto inventato','scrittura cifrata','scrittura non identificata','scrittura sconosciuta','caratteri segreti','caratteri magici','litterae ignotae','litteris ignotis','notis arcanis','note tironiane','rune','caratteri runici','alfabeto runico','lettere greche']]
out=open('manus_hits.tsv','w',encoding='utf8')
for ty,q in T:
    p=1
    while True:
        t=post({'core':'manus','monocampo':q,'monocampo:tipo':ty,'page':p})
        try: d=json.loads(t,strict=False)['data']
        except Exception:
            rows=re.findall(r'"cnmd": "(\d+)",\s*"snippet": "([^"]*)",\s*"title": \{\s*"text": "([^"]*)",\s*"info": "([^"]*)"',t); tot=(re.search(r'"total": (\d+)',t) or [0,'?'])[1]; mx=int((re.search(r'"total":(\d+),\s*"current"',t) or [0,1])[1])
        else:
            rows=[(r['cnmd'],r['snippet'],r['title']['text'],r['title']['info']) for r in d['results']]; tot=d['total']; mx=d['pagination']['total']
        if p==1: print(q,tot,flush=True)
        for r in rows: out.write(q+'\t'+'\t'.join(x.replace('\t',' ').replace('\n',' ') for x in r)+'\n')
        out.flush(); p+=1; time.sleep(2)
        if p>min(mx,30): break
print('DONE')
