import urllib.request,urllib.parse,json,re
old={eval(l)[1] for l in open('scan2.out')}
D={}
def q(s):
  for p in range(1,8):
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':'('+s+') AND mediatype:texts','rows':500,'page':p,'output':'json'})+'&fl[]=identifier&fl[]=title&fl[]=date&fl[]=imagecount'
    try:d=json.load(urllib.request.urlopen(u,timeout=90))['response']
    except Exception as e: print(s[:30],e);return
    for x in d['docs']:D[x['identifier']]=x
    if p*500>=d['numFound']:break
  print(s[:70],d['numFound'],len(D))
R=' AND imagecount:[500 TO 1000]'
eng='title:(dictionary) AND title:(english OR spelling OR pronouncing OR pocket OR miniature OR language OR school)'
q(eng+' AND date:[1813-01-01 TO 1845-12-31]'+R)
q(eng+' AND NOT date:[0001-01-01 TO 2030-12-31]'+R)
q('title:(entick OR walker OR sheridan OR "perry" OR johnson OR fenning OR barclay OR browne OR "fulton" OR jones) AND title:dictionary AND date:[1755-01-01 TO 1845-12-31]'+R)
q('title:(dictionary OR dictionnaire OR diccionario OR dizionario OR worterbuch OR woordenboek OR lexicon) AND date:[1750-01-01 TO 1812-12-31]'+R)
q('title:("english language") AND date:[1750-01-01 TO 1812-12-31]'+R)
q('title:("spelling" OR "expositor" OR "vocabulary" OR "orthograph") AND date:[1750-01-01 TO 1820-12-31]'+R)
ids=[i for i,x in D.items() if i not in old and not re.search('biogr|geogr|music|chem|medic|law|bible|garden|histor|physic|poet|scien|arts|mathem|commerc|antiq|botan',str(x.get('title')),re.I)]
print(len(ids));json.dump(ids,open('ids3.json','w'));json.dump(D,open('d3.json','w'))
