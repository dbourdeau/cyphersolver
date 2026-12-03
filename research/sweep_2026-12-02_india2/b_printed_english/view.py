import json,sys,re
start=int(sys.argv[1]); end=int(sys.argv[2])
rows=[json.loads(l) for l in open('raw/ctx.jsonl',encoding='utf8')]
bad=re.compile(r'mere cipher|a cipher in|mere cypher|cipher in the|cipher\.? ?\(|decipher(ed|ing)? (the )?(inscription|coin|legend|script|character|record|writing|hand|old|ancient|date|name|signature)|\bcipher of\b|cypher of',re.I)
good=re.compile(r'(cypher|cipher|decypher|code language|secret language|secret writing|secret character|in code)',re.I)
k=[r for r in rows if good.search(r[1])]
print(len(rows),len(k))
for r in k[start:end]:
    print('##',r[0][:40],r[2],'|',r[3][:560])
