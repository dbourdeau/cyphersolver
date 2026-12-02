import urllib.request,urllib.parse,json
D={}
qs=['title:dictionary AND title:(english OR spelling OR pronouncing)','title:(entick OR "royal standard english" OR "union dictionary" OR "pronouncing dictionary" OR "spelling dictionary" OR columbian)','title:(dictionary) AND creator:(entick OR perry OR sheridan OR walker OR johnson OR fenning OR bailey OR ash OR barclay OR browne OR fulton OR kenrick OR dyche OR jones OR barlow OR marchant OR martin OR scott OR lemon OR burn OR nares OR enfield OR mason)','title:"english language" AND title:(dictionary OR vocabulary OR expositor)','title:(expositor OR vocabulary OR "word book" OR lexicon) AND language:(eng OR english)']
for q in qs:
  for p in range(1,6):
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':'('+q+') AND mediatype:texts AND date:[1740-01-01 TO 1815-12-31]','rows':500,'page':p,'output':'json'})+'&fl[]=identifier&fl[]=title&fl[]=date&fl[]=imagecount&fl[]=creator'
    d=json.load(urllib.request.urlopen(u,timeout=90))['response']
    for x in d['docs']:D[x['identifier']]=x
    if p*500>=d['numFound']:break
  print(q[:40],d['numFound'],len(D))
json.dump(list(D.values()),open('dl2.json','w'))
