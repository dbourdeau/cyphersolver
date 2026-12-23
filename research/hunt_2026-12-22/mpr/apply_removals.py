"""One-off, 22 Dec 2026: take out the 13 read telegrams and merge the 78 of the colonial code into 11715 (approved by Daniel Bourdeau)."""
import json
c=json.load(open('catalogue.json',encoding='utf-8'))
D='research/hunt_2026-12-22/mpr/'
cor={x['id']:x for x in json.load(open(D+'catalogue_corrections.json',encoding='utf-8'))}
wd=[i for i,x in cor.items() if x['recommended_action'].startswith('withdraw')]
mg=[i for i,x in cor.items() if x['recommended_action'].startswith('merge')]
assert (len(wd),len(mg))==(13,78)
by={e['id']:e for e in c['entries']}
assert all(i in by for i in wd+mg+[11715]) and 'members' not in by[11715]
json.dump({'_about':'Catalogue entries of 21 Dec 2026 taken out on 22 Dec 2026 (approved by Daniel Bourdeau): 13 found read, 78 merged into 11715 because they share its code. Full records kept here; ids are not reused.',
 'withdrawn':[{'correction':cor[i],'entry':by[i]} for i in wd],'merged_into_11715':[{'correction':cor[i],'entry':by[i]} for i in mg],'entry_11715_before':by[11715]},
 open(D+'removed_entries.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=1)
weak={11663,11676,11690,11703,11711,11728,11734,11745}
e=by[11715]
print('years',sorted({by[i]['year'] for i in mg+[11715]}))
e['title']="Portuguese colonies to the Minister of the Colonies: 79 telegrams in the ministry's numeric code, 1916-17"
e['correspondents']="governors and offices of the Portuguese colonies → the Minister of the Colonies, Lisbon (the longest telegram: the acting governor or governor-general of Mozambique → António José de Almeida, 10 April 1917)"
e['folio_note']="One code, one entry (22 Dec 2026). Longest telegram: Mozambique no. 554 of 10 April 1917, CX234/0006, 7 sheets, viewed. The other 78 telegrams are listed in 'members'."
e['members']=[{'former_id':i,'title':by[i]['title'],'date':by[i].get('date'),'shelfmark':by[i]['shelfmark'],'link':by[i]['links'][0]['href'],**({'membership':'probable: too few recurring groups to prove it for this telegram alone'} if i in weak else {})} for i in mg]
e['status']="No reading is written on these sheets. 414 values of the code are known from telegrams with a clear or glossed copy in the same archive; they cover about 18% of the groups in the unread telegrams."
e['why']="The numeric code the Portuguese colonies used with Lisbon in 1916-17, in 79 telegrams with no clear copy. The longest, 235 words over seven sheets, reports troops and stores stranded across Mozambique for want of transport."
e['score_note']="One code across 79 telegrams, with 414 known values to start from (research/hunt_2026-12-22/mpr/keys.json)."
e['verify']="Extend the 414 known values over all 79 telegrams together; read the groups again from the full-size scans first."
v=e['vetting']
v['key_held']='414 values of the code, research/hunt_2026-12-22/mpr/keys.json'
v['key_check']="414 values are known from telegrams with a clear or glossed copy. They cover 18% of the groups in the unread telegrams, against under 2% in a displaced control, and 15 of 104 groups in the longest one."
v['second_reader']="22 Dec 2026: 78 entries merged here as one code; membership is probable only for eight of them. Evidence: research/hunt_2026-12-22/mpr/catalogue_corrections.json"
gone=set(wd+mg); n=len(c['entries'])
c['entries']=[x for x in c['entries'] if x['id'] not in gone]
open('catalogue.json','w',encoding='utf-8',newline='\n').write(json.dumps(c,ensure_ascii=False,indent=1)+'\n')
print(n,'->',len(c['entries']))
