import json,re
c=[x for x in json.load(open('gb.json')).values() if 1740<=x['y']<=1830]
def ok(x):return re.search('dictionar|expositor|vocabular|spelling',x['t'],re.I) and not re.search('biogr|geogr|music|chem|medic|law|bible|garden|histor|physic|poet|scien|arts|mathem|commerc|antiq|botan|latin|greek|hebrew|persian|arab|peerage|quotat',x['t'],re.I)
f=[x for x in c if ok(x)]
print(len(f))
for x in sorted(f,key=lambda x:x['y']):
    if x['v']!='view_no_pages' and (x['p'] is None or 520<=x['p']<=800):print('FULL',x['id'],x['y'],x['p'],x['a'][:15],x['t'][:50])
for x in sorted(f,key=lambda x:x['y']):
    if x['v']=='view_no_pages' and x['p'] and 560<=x['p']<=720:print('none',x['id'],x['y'],x['p'],x['a'][:15],x['t'][:50])
