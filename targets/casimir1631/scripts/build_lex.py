import re,sys,glob
E=sys.argv[1]; S='/private/tmp/claude-502/s/484349471752/scratchpad/'
def norm(w):
  w=w.lower()
  for a,b in zip('äöüßàâçéèêëîïôûùÿ',['a','o','u','ss','a','a','c','e','e','e','e','i','i','o','u','u','i']): w=w.replace(a,b)
  w=re.sub(r'[^a-z]','',w); return w.replace('v','u').replace('j','i').replace('y','i')
words=set()
def addtext(t):
  for w in re.findall(r"[A-Za-zÀ-ÿß]+",t): 
    n=norm(w)
    if len(n)>=2: words.add(n)
for w in open(E+'/darmstadt-becker-1865/gel/lexicon_de_v1.txt',encoding='utf-8',errors='ignore'): addtext(w)
for w in open(E+'/pau-chauni-1567/LEXIQUE.txt',encoding='utf-8',errors='ignore'): addtext(w)
for f in [E+'/amerongen-berlin-1736/lm/fr_corpus.txt',E+'/cambrai-luxembourg-1710/test-villars1710/corpus_fr_1700_rakoczi.txt',E+'/bnf-naf6638-seure-nicot/sources/LEXIQUE-FR-EARLY.txt']: addtext(open(f,encoding='utf-8',errors='ignore').read())
for f in glob.glob(E+'/meliand-1635/essai-cles-epoque-0712/lexique/corpus/*'): addtext(open(f,encoding='utf-8',errors='ignore').read())
for f in [S+'C1/T-original-0305.txt',S+'C2/T-doublet-0305.txt',S+'M/TA.txt',S+'M/TB.txt']:
  t=open(f,encoding='utf-8').read(); addtext(' '.join(re.findall(r'\[([^\]]*)\]',t)))
  if 'doublet' in f: addtext(t.split('# CLAIR')[1])
open(S+'M/LEXIQUE-fr-de.txt','w').write('\n'.join(sorted(words))+'\n'); print(len(words))
