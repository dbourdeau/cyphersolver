import csv,os,sys
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','sunyatsen')+'/'   # public code tables of targets/sunyatsen
tw={r['code']:r['character'] for r in csv.DictReader(open(H+'tw.csv',encoding='utf-8'))}
cn={r['code']:r['character'] for r in csv.DictReader(open(H+'cn.csv',encoding='utf-8'))}
def ch(x): return tw.get(x,cn.get(x,'□'))
if __name__=='__main__':
    for l in sys.stdin:
        print(' '.join(g+ch(g) for g in l.split()))
