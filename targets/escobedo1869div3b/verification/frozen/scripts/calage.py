import sys; sys.path.insert(0,sys.argv[1]+'/scripts'); from lib import *
D=sys.argv[1]; k=key(D+'/ref/key.tsv'); print(len(k))
runs=[l.split(':')[1].split() for l in open(D+'/ref/publie_transcription.txt') if re.match(r'L\d+:',l)]
P=perms(k,200,1)
short=COURTS.copy()
for minc in (3,10,30):
  for minl in (4,5):
    for cs in ('courts','sans1','aucun'):
      L=lex(D+'/ref/es.json.gz',minc,minl)-short
      if cs!='aucun': L|={w for w in short if cs=='courts' or len(w)>1}
      r=score(runs,k,L); t=[score(runs,p,L) for p in P]
      # morceaux de ~70 lettres, comme une page courte
      print(minc,minl,cs,'vraie %.3f max %.3f moy %.3f'%(r,max(t),sum(t)/200),len(L),flush=True)
