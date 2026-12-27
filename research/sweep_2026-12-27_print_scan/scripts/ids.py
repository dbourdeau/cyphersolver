import urllib.request,urllib.parse,json,time,sys
sys.stdout.reconfigure(encoding='utf8')
Q=['title:(catalogue général manuscrits bibliothèques publiques France)','title:(catalogus codicum manuscriptorum)','title:(codices latini)','title:(codicum latinorum)','title:(catalogue manuscrits latins)','title:(handschriften katalog bibliothek lateinischen)','title:(verzeichniss handschriften)','title:(handschriften stiftsbibliothek)','title:(manoscritti codici catalogo)','title:(inventari manoscritti biblioteche)','title:(cartulaire abbaye)','title:(cartularium saxonicum)','title:(chartularium)','title:(codex diplomaticus)','title:(recueil des chartes)','title:(urkundenbuch kloster)','title:(portugaliae monumenta historica)','title:(cartulario monasterio)','title:(regesto monastero)','title:(monumenta germaniae historica diplomata)','title:(traditionen hochstift)','title:(catalogue manuscripts latin library college)','title:(mittelalterliche bibliothekskataloge)','title:(subscriptiones OR schreiberunterschriften OR schreibernamen)','title:(paleographie latine) OR title:(lateinische palaographie)','title:(bibliotheca casinensis)','title:(españa sagrada)','title:(althochdeutschen glossen)','title:(cartulaire)','title:(urkundenbuch) AND language:(latin OR german)','title:(iter italicum)','title:(notices et extraits des manuscrits)','title:(anecdota bruxellensia OR anecdota oxoniensia)','title:(catalogue of ancient manuscripts british museum)','title:(palaeographical society facsimiles)','title:(archivio paleografico)','title:(codex diplomaticus cavensis)','title:(neues archiv geschichtskunde)','title:(bibliothèque de l\'école des chartes)']
S={}
for q in Q:
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q+' AND mediatype:texts AND date:[1750-01-01 TO 1930-12-31]','rows':80,'output':'json','sort[]':'downloads desc'})+'&fl[]=identifier&fl[]=title&fl[]=year&fl[]=volume&fl[]=imagecount'
    for t in range(4):
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=60))['response']; break
        except Exception as e: print('err',e); time.sleep(15); d={'docs':[],'numFound':-1}
    n=0
    for x in d['docs']:
        if x['identifier'] not in S: S[x['identifier']]=x; n+=1
    print(d['numFound'],n,q); json.dump(list(S.values()),open('ids.json','w',encoding='utf8'),ensure_ascii=False); time.sleep(3)
json.dump(list(S.values()),open('ids.json','w',encoding='utf8'),ensure_ascii=False); print(len(S))
