"""collect.py: run archive.org item searches (queries.txt), keep new item ids -> ids.tsv; then fetch OCR text and grep cipher words -> hits.tsv, vols.tsv"""
import sys,re,json,html,os,urllib.parse
S='/tmp/claude-0/s/285542918479/scratchpad/'; sys.path.insert(0,S+'tool'); from pf import get
seen={l.split('\t')[0]:l.split('\t')[1].strip() for l in open(S+'ch/volumes.tsv')}
W=re.compile(r"(\b[czsx]i?f+[rl]?[ae]?r[ae]\w*|\bzif\w+|\bcyfr\w*|\bxifr\w*|\bchiff?r\w*|d[eé]chiff?r\w*|\bcifr\w*|\bciphers?\b|\bcyphers?\b|geheimschrift\w*|cryptogra\w*|crittogra\w*|kryptogra\w*|criptogra\w*|permutacion\w* alphabet\w*|alphabetum|litter\w+ (secret|occult)\w+ (caract|not)\w*|notis (arcanis|occultis|secretis)|caracter\w+ (secret|occult|ignot|arcan)\w+|scrittur\w+ segret\w+|[eé]criture secr[eè]te|escritura (secreta|cifrada)|contrass?egn\w+ segret|nomi convenzionali|noms? (de convention|suppos[eé]s)|decknamen|geheime zeichen|parole convenute)",re.I)
def ids():
    out=[]
    for q in open(S+'ch/queries.txt'):
        q=q.strip()
        if not q: continue
        u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':'('+q+') AND mediatype:texts','rows':12,'output':'json'})+'&fl[]=identifier&fl[]=title&fl[]=year'
        try: d=json.load(open(get(u)))['response']['docs']
        except Exception as e: print('ERR',q,e); continue
        n=0
        for x in d:
            i=x['identifier']; y=str(x.get('year') or '')
            if n>=6 or i in seen or (y.isdigit() and int(y)>1950): continue
            seen[i]=''; out.append((i,y,str(x.get('title'))[:110],q)); n+=1
        print(n,q,flush=True)
    return out
if sys.argv[1]=='ids':
    with open(S+'ch/ids.tsv','a') as f:
        for r in ids(): f.write('\t'.join(r)+'\n')
else:
    done={l.split('\t')[0] for l in open(S+'ch/vols.tsv')} if os.path.exists(S+'ch/vols.tsv') else set()
    V=open(S+'ch/vols.tsv','a'); H=open(S+'ch/hits.tsv','a')
    for l in open(S+'ch/ids.tsv'):
        i,y,t,q=l.rstrip('\n').split('\t')
        if i in done: continue
        done.add(i)
        try: p=get(f'https://archive.org/stream/{i}/{i}_djvu.txt')
        except SystemExit as e: print(e); break
        x=''
        if p:
            r=open(p,errors='ignore').read(); m=re.search(r'<pre>(.*)</pre>',r,re.S); x=html.unescape(m.group(1)) if m else ''
            os.remove(p); open(p,'w').write('<pre>'+x+'</pre>')
        n=0; last=-999
        for m in W.finditer(x):
            if m.start()-last<250: continue
            last=m.start(); n+=1
            H.write(f"{i}\t{100*m.start()//max(1,len(x))}%\t{m.group(0)}\t{re.sub(r'\s+',' ',x[max(0,m.start()-160):m.end()+200])}\n")
        V.write(f"{i}\t{y}\t{t}\t{len(x)}\t{n}\n"); V.flush(); H.flush()
