import sys,csv,subprocess
T=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','..','targets')+'/'
M=T+'bourdeaux1808/dudout/inv319-fr/scripts/mesure_fr.py'
for d in ['57','94']:
    gs=[]
    for r in csv.DictReader(open(T+'bourdeaux1806/'+d+'/transcription.tsv',encoding='utf-8'),delimiter='\t'):
        gs+= [g for g in r['groups'].split() if g!='-']
    p='../data/g%s.txt'%d; open(p,'w').write(' '.join(gs))
    for tab in ['bourdeaux1808/key.tsv','bourdeaux1808/dudout/inv319-fr/TABLE-FR-v1.tsv','bourdeaux1808/dudout/inv319-fr/KEY-FR-v1-opus.tsv']:
        out=subprocess.check_output([sys.executable,'-I',M,T+tab,p,T+'bourdeaux1806/'+d+'/french.txt','1808','200'],text=True).strip()
        print(d,tab.split('/')[-1],out)
