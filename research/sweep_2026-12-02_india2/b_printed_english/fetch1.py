import sys,os,json,time,urllib.request,urllib.parse,urllib.error
def fetch(i,SP):
    p=os.path.join(SP,i+'.txt')
    if os.path.exists(p): return p
    H={'User-Agent':'Mozilla/5.0'}
    q=urllib.parse.quote
    try: r=urllib.request.urlopen(urllib.request.Request('https://archive.org/download/%s/%s_djvu.txt'%(q(i),q(i)),headers=H),timeout=180)
    except urllib.error.HTTPError:
        md=json.load(urllib.request.urlopen(urllib.request.Request('https://archive.org/metadata/%s/files'%q(i),headers=H),timeout=60))['result']
        c=[f for f in md if f['name'].endswith('_djvu.txt')]
        r=urllib.request.urlopen(urllib.request.Request('https://archive.org/download/%s/%s'%(q(i),q(c[0]['name'])),headers=H),timeout=180)
    open(p,'wb').write(r.read()); return p
