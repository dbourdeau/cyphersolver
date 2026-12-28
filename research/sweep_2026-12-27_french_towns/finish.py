# final README text: finish.py <repo folder>   (run after booklist.py)
import json,sys,os,re
out=sys.argv[1]
r=json.load(open('dl/scored.json',encoding='utf8'))
seen=set(map(int,open('dl/viewed.txt').read().split()))
gal=json.load(open('dl/gal_seen.json',encoding='utf8'))   # list index -> text, books seen on Gallica
galidx={int(k) for k in gal if k.isdigit()}
N=len(seen); IM=sum(open(x[4],'rb').read(3)==b'\xff\xd8\xff' for i in seen for x in json.load(open('dl/man/%04d.meta.json'%i,encoding='utf8'))['info'] if x[3])
b=open('dl/readme_body.md',encoding='utf8').read()
b=b.replace("""- No 403, 429 or bot check. A guessed""","""- **ARCA and iiif.irht.cnrs.fr: robots.txt (read 27 Dec 2026) refuses ClaudeBot / all robots; harvest stopped at %d books; ask IRHT for permission before going on.**
  This sweep did not read those files before it started: %d books (%d images, plus the seeds and hand crops) were fetched from 26 Dec 23:37 to 27 Dec 01:31, when the job was stopped.
  `bvmm.irht.cnrs.fr` also refuses ClaudeBot; `api.irht.cnrs.fr` has no readable robots.txt (404 page). The routes above are a record of what was done, not a route to reuse.
- Other hosts, robots.txt read first: `patrimoine-numerique.ville-valenciennes.fr` allows all, but is a script-only site and no list of its books was found in the time;
  `commulysse.angers.fr` and `memoirevive.besancon.fr` allow the public pages (not used yet); `aurelia.orleans.fr` refuses all robots; `numelyo.bm-lyon.fr`, `florus.bm-lyon.fr` and Biblissima answered 503
  (Biblissima: annual closure); `ged.scdi-montpellier.fr` has none (404); `europeanaregia.eu` returned a Cloudflare 403 and the Biblissima demo copy wants a login, both left alone.
- Gallica holds Saint-Amand books of Valenciennes. Its robots.txt closes the search, so arks came from the CLASP handlist (`clasp.ell.ox.ac.uk`, no robots.txt); images from `openapi.bnf.fr`, one at a time.
- During the ARCA harvest there was no 403, 429 or bot check. The image host did answer 27 requests with the IRHT's "Service temporairement indisponible" page: all 26 for Alençon 12 (27 Dec, 00:33) and one for Tours 256; seven other single images failed.
  The script did not notice and went on at its normal rate; Alençon 12 therefore counts as not seen. A guessed"""%(N,N,IM))
b=b.replace("- Rate: one request","- Rate on ARCA: one request")
extra=open('dl/extra_excluded.md',encoding='utf8').read()
b=b.replace("- Catalogue général hits outside the period",extra.strip()+"\n- Catalogue général hits outside the period")
uns=[i for i in range(len(r)) if i not in seen and i not in galidx]
hi=[i for i in uns if i<420]
from collections import defaultdict
d=defaultdict(list)
for i in hi:
    p=r[i][4].replace('France, ','').split(', '); d[p[0]].append(', '.join(p[2:]) or p[-1])
L=["## What is left","",
"- **%d of the 1,496 listed books were not seen.** `books_arca.csv` has them all (last column empty). The first 420 rows are in order of interest (school books, computus, glossed books first); those not seen there are listed below."%len(uns),
"- Of the books numbered below 344: 141 were passed over because ARCA has only part of the book online (mostly decorated pages), 21 are burnt Chartres books that were not taken, Alençon 12 failed (above), and two (Toulouse 364, Montpellier H 425) got no usable image list. The harvest had not reached 344 and later.",
"- Not opened: Douai 12 (one decorated page online), Avranches 107 f. 155v (not online), Angers 277 ff. 22v and 33 (Tironian notes).",
"- Catalogue général t. 4, 35, 36, 46 and 47 were not searched.",
"- Saint-Omer 764 and Semur 1 had one web search each; no edition of the texts was consulted.",
"- Next: ask the IRHT for leave to continue; take the Valenciennes grammar books (390-395, 411-415) from Gallica once Biblissima is back to give their arks; look at Angers and Besançon on their own sites.","",
"### Not seen among the first 420","" ]
for c in sorted(d): L.append('- %s: %s.'%(c,'; '.join(d[c])))
open('dl/left.md','w',encoding='utf8').write('\n'.join(L)+'\n')
t=open('dl/seen_table.md',encoding='utf8').read()
t='Seen on ARCA: %d books, %d end-leaf images. Seen on Gallica: %d books, %d images.\n\n'%(N,IM,len(gal),sum(v[1] for v in gal.values()))+t
t+='\n### Seen on Gallica\n\n| Book | Leaves seen | Ark |\n|---|---|---|\n'+'\n'.join('| Valenciennes %s | %s (%d images) | %s |'%tuple(v) for v in [[x[0],x[2],x[1],x[3]] for x in gal.values()])+'\n'
open(out+'/README.md','w',encoding='utf8',newline='\n').write(b.replace('@@LEFT@@','\n'.join(L).strip())+t)
print(N,IM,len(uns),len(hi))
