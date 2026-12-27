# Manus Online full-text search. args: phrases. Prints count and rows.
import urllib.request,urllib.parse,json,sys,time,re
B='https://manus.iccu.sbn.it/o/manus-api/titles-search-post'
def post(d):
    r=urllib.request.Request(B,data=urllib.parse.urlencode(d).encode(),headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)','X-Requested-With':'XMLHttpRequest'})
    try: return urllib.request.urlopen(r,timeout=60).read().decode('utf8','replace')
    except Exception as e: return repr(e)
if __name__=='__main__':
    for q in sys.argv[1:]:
        t=post({'core':'manus','monocampo':q,'monocampo:tipo':'AND','page':1}); print('==',q,t[:1500]); time.sleep(2)
