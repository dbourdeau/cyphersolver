import csv,collections,sys
T=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','..','targets')+'/'+'bourdeaux1806/'
def load(d):
    out=[]
    for r in csv.DictReader(open(T+d+'/transcription.tsv',encoding='utf-8'),delimiter='\t'):
        for i,g in enumerate(r['groups'].split()):
            out.append((r['side']+'.'+r['line'],g))
    return out
