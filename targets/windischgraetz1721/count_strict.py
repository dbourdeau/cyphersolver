"""Strict count of R5029 by the read bar (README Conventions, 16 and 19 Nov 2026), 20 Dec 2026.
Cipher words only (clear words out). A letter run counts as the words it spells; each code group is one word.
Holes: every code without a value on Mirka's list or a sibling gloss (tier B values in dec.py are holes), the word
spelled by a group read with doubt on the image, and a word supplied inside a cipher passage."""
import os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
from dec import k,A
# letter runs as the reading splits them
WORDS={'MIR':['mir'],'NICHT':['nicht'],'EXCVSATIONZVMACHEN':['excusation','zu','machen'],'HALTET':['haltet'],
 'LIEBE':['liebe'],'VERLIEHRET':['verliehret'],'DES':['des'],'ZV':['zu'],'ZVSEHE':['zusehe'],'VNSERAN':['unseran'],
 'VERLIEHRE':['verliehre'],'SVCCESSION':['succession'],'NIEHEMAHLENANZVNEHMEN':['niehemahlen','anzunehmen'],
 'DIENSTEZV':['dienste','zu'],'GETHAN':['gethan']}
# doubtful on the image: p3R '1.39.4' has a 2-like stroke joined to the 4 (24 = A would give ZVAEHE); 20 Dec 2026
DOUBT={'zusehe'}
SUPPLIED=1   # [dem] before Prinz (p2, 172 198), supplied in the reading
# a value the key does not give: 85 (der/dem) before 99 Engländer is read 'die' (plural verb 'wollen'); 20 Dec 2026
CORRECTED={(85,99)}
words=holes=0; detail=[]
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ct.txt'),encoding='utf8'):
  if line.startswith('#') or '|' not in line: continue
  body=re.sub(r'\[[^\]]*\]',' | ',line.split('|',1)[1])
  for seg in body.split('|'):
    w=''
    toks=list(map(int,seg.split()))+[0]
    for i,n in enumerate(toks):
      if 0<n<=48: w+=k[n]; continue
      if w:
        for x in WORDS[w]:
          words+=1
          if x in DOUBT: holes+=1; detail.append(x+' (doubtful group)')
        w=''
      if n>48:
        words+=1
        if n not in A: holes+=1; detail.append(str(n))
        elif (n,toks[i+1]) in CORRECTED: holes+=1; detail.append('%d read [die] (key: der/dem)'%n)
words+=SUPPLIED; holes+=SUPPLIED; detail.append('[dem] supplied')
print('cipher words %d, holes %d, read %d = %.3f'%(words,holes,words-holes,(words-holes)/words))
print('holes:',', '.join(detail))
