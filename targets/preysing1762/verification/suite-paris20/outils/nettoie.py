import sys,re
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith('#') or ':' not in l: continue
    r,t=l.split(':',1); t=re.sub(r'\[barre:(?:\[[^\]]*\]|[^\]])*\]|\{[^}]*\}|\[\.\.\.\]',' ',t); print(f'{r.strip()}: {t.strip()}')
