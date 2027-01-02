"""Fetch the known cases as one small chunk. usage: bench_get.py listing.json out_dir"""
import sys,json,re,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import extract
W={r'latin-(7299a|17848|12711|8318|7497|13360|17868|14167|13090|5294|1306|3719|6943|7161|2335|2819|974|15105|1993|3528)$':'bn-f',r'francais-571$':'bn-f',r'0*229-':'avranches',r'0*189-':'boulogne',r'0*59-|0*059-':'valenciennes',r'1269':'reims',r'-0*1-':'semur',r'phill-1689':'berlin',r'0*1380-|0*1182-':'troyes',r'-0*4-':'puy',r'clm-14499|14499':'',r'(^|-)17$|17-':'oxford|john',r'(^|[^0-9])552([^0-9]|$)':'gall'}
s=[x['rfilename'] for x in json.load(open(sys.argv[1]))['siblings'] if x['rfilename'].endswith('.gz')]
u={}
for x in sorted(s,key=lambda x:(not x.startswith('batch_'),x)):u.setdefault(x.split('/')[-1],x)
L=[x for b,x in u.items() if any(re.search(a,b[:-7]) and re.search(c,b) for a,c in W.items())]
print(len(L),*[x.split('/')[-1] for x in L],sep='\n');os.makedirs(sys.argv[2],exist_ok=True);print(extract.chunk((9999,L[:60],sys.argv[2])))
