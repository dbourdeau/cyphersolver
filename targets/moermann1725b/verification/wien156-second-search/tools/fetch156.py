import re, sys, time, os, hashlib, urllib.request, urllib.error, datetime
W=sys.argv[1]; U='https://www.gda.bayern.de/digitalisat/iiif/d28854b8-c6f4-4ff1-a4d2-ff3156bd32f8/%d/full/full/0/default.jpg'
t="008, 009, 020, 021, 025-027, 039-044, 049-053, 070-073, 076-079, 081-083, 085, 089-092, 094-097, 108-110, 113, 114, 125-127, 138, 139, 146, 147, 150-153, 157-160, 165, 166, 168, 172, 185-190, 195-198, 201-204, 214, 215, 219, 220, 222, 223, 227, 228, 238, 239, 241, 246, 247, 249, 250, 253"
G=set()
for x in t.split(', '):
    a,_,b=x.partition('-'); G|=set(range(int(a),int(b or a)+1))
G-={int(x) for x in "007 008 009 025 026 027 043 049 072 073 079 085 091 097 109 127 139 150 151 156 157 187 199 223 253".split()}
print(len(G),sorted(G),flush=True)
for i,n in enumerate(sorted(G)):
    d=f'{W}/{n:03d}.jpg'
    if os.path.exists(d): continue
    if i: time.sleep(12)
    try:
        r=urllib.request.urlopen(urllib.request.Request(U%n,headers={'User-Agent':'private-research-fetch/1.0'}),timeout=120); b=r.read(); c=r.status; ty=r.headers.get('Content-Type','')
    except urllib.error.HTTPError as e: b=b''; c=e.code; ty=''
    except Exception as e: b=b''; c=repr(e); ty=''
    with open(W+'/journal.tsv','a') as f: f.write(f'{datetime.datetime.now().isoformat(timespec="seconds")}\t{c}\t{len(b)}\t{hashlib.sha256(b).hexdigest()}\t{U%n}\n')
    if c!=200 or not ty.startswith('image/'): print('stop',n,c,ty); break
    open(d,'xb').write(b)
print('fin')
