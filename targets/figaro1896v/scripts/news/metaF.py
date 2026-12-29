import sys;sys.path.insert(0,'dd')
import duckdb,json,time,concurrent.futures as cf,collections
U=[x[2] for x in json.load(open('cdnF.json'))]
con=duckdb.connect(config={'extension_directory':'ext'});con.execute("LOAD httpfs;SET allow_asterisks_in_http_paths=true;SET threads=2")
def f(i):
    c=con.cursor();c.execute('SET allow_asterisks_in_http_paths=true')
    for k in range(3):
        try:return [(i,)+r for r in c.execute("select title,date,file_id,file_row_number,ocr,character_count from read_parquet(?,file_row_number=true) where title ilike '%figaro%' and ((date>='1895-06' and date<'1896-06') or (date>='1897-04' and date<'1900-01'))",[U[i]]).fetchall()]
        except Exception as e:err=e
    E.append((i,str(err)[:120]));return []
E=[];t=time.time()
with cf.ThreadPoolExecutor(10) as ex:R=[r for a in ex.map(f,range(len(U))) for r in a]
json.dump(R,open('metaF.json','w'));print(len(R),time.time()-t)
print('errors',len(E),E[:1]);c=collections.Counter(r[1][:60] for r in R);print(c.most_common(60));print([(k,v) for k,v in c.items() if any(z in k.lower() for z in('figaro','gil blas','cho de paris','matin','gaulois','intransigeant'))])
