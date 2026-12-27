"""python -I trsearch.py <outdir> <term>...: Trinity James Catalogue search, all records; prints shelfmarks"""
import sys,json,re,subprocess,time
for t in sys.argv[2:]:
    m={"SearchString":t,"Languages":None,"Donors":None,"ReligiousHouses":None,"Centuries":None,"Materials":None,"PageNum":1,"ResultsPerPage":100,"SelectedSortingMethod":0,"Ascending":True,"SearchOnFields":0,"DigitisedCopiesOnly":False}
    p=f'{sys.argv[1]}/s_{re.sub("[^a-z]","_",t.lower())}.json'
    subprocess.run(['curl','-s','-L','-m','90','-A','manuscript-research-script/1.0','-H','Content-Type: application/json','-H','Cookie: searchModel='+json.dumps(m),'-X','POST','-d','','-o',p,'https://mss-cat.trin.cam.ac.uk/Search/GetResults'])
    try:
        d=json.load(open(p,encoding='utf8')); print('##',t,d['nResults'],[(b,a[:40]) for a,b in re.findall(r'<h6 class="m-0">(.*?)</h6>.*?font-weight-bold">(.*?)</span>',d['results'],re.S)][:40],flush=True)
    except Exception as e: print('##',t,'ERR',e)
    time.sleep(2.1)
