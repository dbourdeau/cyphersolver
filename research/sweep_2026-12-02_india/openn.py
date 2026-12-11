import csv,sys,re,time,urllib.request,concurrent.futures as f,os
rows=list(csv.reader(open('raw/indic.csv',encoding='utf8')))[1:][int(sys.argv[1]):]
pat=re.compile(r'.{0,160}(cipher|cypher|crypt[io]|secret (?:script|writ|code|lett|lang)|in code|coded|undeciphered|unidentified (?:script|writ|char)|unknown (?:script|char)|mah[aā]nubh|pallav[iī]).{0,160}',re.I|re.S)
def g(r):
    path=r[2]; b=path.split('/')[-1]
    for u in (f'https://openn.library.upenn.edu/Data/{path}/data/{b}_TEI.xml',):
        for _ in range(3):
            try:
                t=urllib.request.urlopen(u,timeout=40).read().decode('utf8','replace')
                return path,t
            except Exception as e: err=e; time.sleep(1)
    return path,None
bad=0;n=0
with f.ThreadPoolExecutor(4) as ex:
    for p,t in ex.map(g,rows):
        if t is None: bad+=1; continue
        n+=1
        for m in pat.finditer(t): print(p,'|',re.sub(r'\s+',' ',m.group(0)),flush=True)
print('read',n,'failed',bad)
