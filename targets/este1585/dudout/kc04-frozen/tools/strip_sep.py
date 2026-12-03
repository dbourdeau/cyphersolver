# strip_sep.py IN OUT : retire les jetons « | » (séparateurs) d'une transcription ; garde les en-têtes « # » et les numéros de ligne.
import sys
o=open(sys.argv[2],'w')
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): o.write(l); continue
    t=l.split(); o.write(' '.join([t[0]]+[x for x in t[1:] if x!='|'])+'\n')
