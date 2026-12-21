import json,copy
D='research/vetting_2026-12-19_wave4/'
c0=json.load(open('catalogue.json',encoding='utf-8'));cat=c0 if isinstance(c0,list) else c0.get('entries') or c0.get('catalogue') or [v for v in c0.values() if isinstance(v,list)][0]
base=[e for e in cat if isinstance(e,dict) and e.get('id')==11290][0]
BY="dbourdeau with Claude (wave 4 vetting)"
URL="https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/%s/%s/1/DLI.%s.%s.1.0001.jpg"
specs=[
 dict(key='5406',grp='28',year=1898,date='7 Dec 1898 (the last digit of the year on the form is a flourish, 7 or 8; the contributor dates it 1898)',
  title='[Porfirio Diaz] to Gen. Bernardo Reyes, 7 Dec 1898 (DLI.28.5406.1): three-figure cipher groups, bare',
  corr='[Porfirio Diaz] -> Gen. Bernardo Reyes (DLI.28.5406.1)',place='Mexico City -> Monterrey',
  folio='One page, Telegrafos Federales form 5406, Mexico to Monterrey, about 55 three-figure groups (range 0-584) in seven lines, closing clear words "lo comunico a Vd" and two groups.',
  why="A telegram of 1898 from Mexico City to Reyes in Monterrey in a three-figure table (groups up to 584), a different system from the presidential key (targets/diaz1886, 150-6300) and from the two-figure telegrams of 1896-1902.",
  where="CEHM-Carso visor, DLI.28.5406.1 page 0001 (2,062 x 2,664 px), fetched 19 Dec 2026 and viewed at full size",
  extent="One page, Telegrafos Federales form no. 5406, Mexico to Monterrey, received at Monterrey, addressed to Gral. B. Reyes; seven lines of comma-separated three-figure groups and a closing line of clear words.",
  cipher="About 55 comma-separated groups of one to three digits, most of three (237 recurs many times, also 89, 64, 494, 165), written in pencil-like hand with hooked 7s, then the clear words 'lo comunico a Vd' and two more groups; no plaintext above or between the lines, none filed with the form.",
  dec="decode_search.py on Escontria, Cuernavaca, Monterrey and Bernardo Reyes: 0 records, so no DECODE entry for this telegram or its correspondents.",
  tom="No page on Mexican Porfirian telegrams on Tomokiyo's Cryptiana was found for Diaz, Reyes or the Fondo DLI; not exhaustive.",
  las="Not in Lasry's GL.htm key list (no Mexican 1898 item); no Lasry paper on the Reyes archive located.",
  ed="CEHM records DLI.28.5406.1 as 'Sin traduccion'; no printed edition of the Reyes-Diaz telegrams of December 1898 was found.",
  lit="Studies of the Reyes archive and of Diaz's cipher telegrams (Narvaez 2019, Angel and Morales-Luna 2008, as cited in catalogue 1460's vetting) treat the Clave del Sr. Presidente; none reads this three-figure telegram.",
  keyc="The presidential key (targets/diaz1886, 150-6300) uses three- and four-figure groups, so it was not tested on these groups; this telegram's range 0-584 differs, and nothing is known to fit it.",
  keyheld="targets/diaz1886 Clave del Sr. Presidente (150-6300): does not cover the groups below 150 that make up much of this text.",
  dup="Split from catalogue 1460 and from 11290 (alone, narrowed to DLI.25.4925.1); the transcription of 5406 sits in targets/diaz1886/agp1p7_extension_1889_1909 (alt_keys_catalog.md) with no reading; no other entry.",
  s=[("known.py 'DLI.28.5406' (shelfmark with decipher)","Only the research/issue_leads_2026-12-17_diaz1886_altkeys candidates and the latam_mexico sweep rows listing DLI.28.5406.1 as untranslated."),
     ("decode_search.py Bernardo Reyes, Monterrey, Cuernavaca","Zero DECODE records, so no reading of the 1898 Diaz telegram is on file there."),
     ("Diaz Reyes telegrama cifrado 7 diciembre 1898 clave tres cifras","No decipherment found; only general studies of the Reyes correspondence and of the presidential key.")]),
 dict(key='6603',grp='34',year=1901,date='17 Mar 1901',
  title='Porfirio Diaz to Gen. Bernardo Reyes, Cuernavaca, 17 Mar 1901 (DLI.34.6603.1): two-figure cipher groups with a few clear words, bare',
  corr='Porfirio Diaz -> Gen. Bernardo Reyes (DLI.34.6603.1)',place='Cuernavaca -> Mexico City',
  folio='One page, Telegrafos Federales form no. 17, Cuernavaca, 17 March 1901, urgent, to General Bernardo Reyes; about 80 two-figure groups (10-99) in six lines with the clear words en, para, enteramente.',
  why="Diaz's own urgent telegram of March 1901 to Reyes, in a two-figure table (10-99) that is not the Clave del Sr. Presidente, with three clear words as cribs.",
  where="CEHM-Carso visor, DLI.34.6603.1 page 0001 (1,812 x 2,341 px), fetched 19 Dec 2026 and viewed at full size",
  extent="One page, Telegrafos Federales form, Num. 17, Cuernavaca to Mexico, 17 Mar 1901, '!Urgente!', to Sr. General Bernardo Reyes; six lines of full-stop-separated two-figure groups.",
  cipher="About 80 two-figure groups (10-99), written separated by full stops across six lines, with three Spanish words in clear in the lines ('en', 'para', 'enteramente'); no plaintext above or between the lines and no signature in cipher.",
  dec="decode_search.py on Escontria, Cuernavaca, Monterrey and Bernardo Reyes: 0 records, so the 1901 Cuernavaca telegram is not in DECODE.",
  tom="No Tomokiyo Cryptiana page on Diaz or Reyes telegrams of 1901 was found; not exhaustive.",
  las="Not in Lasry's GL.htm; no Lasry paper on the 1901 Cuernavaca telegram located.",
  ed="CEHM records DLI.34.6603.1 as 'Sin traduccion'; no printed edition of Diaz's March 1901 telegram to Reyes was found.",
  lit="Narvaez 2019 and Angel and Morales-Luna 2008 (as cited in catalogue 1460's vetting) study the presidential key; neither reads a two-figure telegram of 17 March 1901.",
  keyc="The presidential key (targets/diaz1886) has groups 150-6300 and cannot be applied to 10-99; no two-figure table for Diaz is known, so no key was tested.",
  keyheld="targets/diaz1886 Clave del Sr. Presidente (150-6300): does not fit the two-figure groups here.",
  dup="Split from catalogue 1460 and 11290; its transcription is in targets/diaz1886/agp1p7_extension_1889_1909 (alt_keys_catalog.md) without a reading; the other two-figure telegrams (4925 of 1896, 6727 of 1902) have different group ranges.",
  s=[("known.py 'DLI.34.6603' with Cuernavaca 1901","Only the diaz1886 alt-keys candidates file and the latam_mexico sweep row; no reading."),
     ("decode_search.py Cuernavaca, Bernardo Reyes","Zero DECODE records for this sender and route."),
     ("Porfirio Diaz telegrama cifrado Cuernavaca marzo 1901 Reyes descifrado","No decipherment of the March 1901 telegram found; only general literature on the Reyes archive.")]),
 dict(key='6727',grp='34',year=1902,date='28 Jan 1902',
  title='Blas Escontria to the Minister of War, San Luis Potosi, 28 Jan 1902 (DLI.34.6727.1): two-figure cipher groups with clear words, bare',
  corr='Blas Escontria -> the Minister of War (DLI.34.6727.1)',place='San Luis Potosi -> Mexico City',
  folio='One page, Mensaje Oficial (Modelo C-8), Potosi to Mexico, 28 Jan 1902, signed Blas Escontria; about 170 two-figure groups (1-64) in 20 lines with clear words (al, ayer, despues, su, no tener, conveniente, mismo que).',
  why="A governor's telegram of 1902 to the Minister of War in a two-figure table (1-64), different from Diaz's presidential key, with a dozen clear words as cribs and the signature in clear.",
  where="CEHM-Carso visor, DLI.34.6727.1 page 0001 (1,769 x 2,857 px), fetched 19 Dec 2026 and viewed at full size",
  extent="One page, Telegrafos Federales Mensaje Oficial form, Num. 11, Potosi to Mexico, 28 Jan 1902, to C. Ministro Guerra, signed Blas Escontria; twenty lines of two-figure groups.",
  cipher="About 170 full-stop-separated two-figure groups (1-64) in twenty lines with Spanish words written in clear among them (al, ayer, despues, a, su, y, no tener, de, me, ya, conveniente, mismo que); the signature Blas Escontria is in clear; no plaintext above or between the lines.",
  dec="decode_search.py on Escontria, Cuernavaca, Monterrey and Bernardo Reyes: 0 records, so Escontria's telegram is not in DECODE.",
  tom="No Tomokiyo Cryptiana page on Escontria or on Mexican war-ministry telegrams of 1902 was found; not exhaustive.",
  las="Not in Lasry's GL.htm; no Lasry paper on Escontria's telegram located.",
  ed="CEHM records DLI.34.6727.1 as 'Sin traduccion'; no printed edition of Escontria's telegram of 28 January 1902 was found.",
  lit="Narvaez 2019 and Angel and Morales-Luna 2008 (cited in catalogue 1460's vetting) deal with the presidential key; none reads Escontria's two-figure telegram of January 1902.",
  keyc="Groups run 1-64, the presidential key (150-6300, targets/diaz1886) cannot apply; no governor-to-ministry table for 1902 is known here, so no key was tested.",
  keyheld="targets/diaz1886 Clave del Sr. Presidente (150-6300): does not fit this telegram's 1-64 groups.",
  dup="Split from catalogue 1460 and 11290; its transcription is in targets/diaz1886/agp1p7_extension_1889_1909 (alt_keys_catalog.md) with no reading; 4925 (1896) and 6603 (1901) have other group ranges.",
  s=[("known.py 'DLI.34.6727' with Escontria","Only the diaz1886 alt-keys candidates file and the latam_mexico sweep row; no reading."),
     ("decode_search.py Escontria","Zero DECODE records for Blas Escontria."),
     ("Blas Escontria telegrama cifrado Ministro de Guerra enero 1902 San Luis Potosi","No decipherment of the 1902 telegram found; nothing but general studies of the Reyes archive.")]),
]
rows=[]; vet={}
for p in specs:
    r=copy.deepcopy(base)
    for k in ('id','counted','vetting','repository'): r.pop(k,None)
    r['repository']='cehm'
    r.update(year=p['year'],date=p['date'],title=p['title'],correspondents=p['corr'],place=p['place'],
      shelfmark="CEHM-Carso, Fondo DLI (Archivo del General Bernardo Reyes), DLI.%s.%s.1"%(p['grp'],p['key']),
      folio_note=p['folio'],why=p['why'],
      status="Split from lead 11290 (wave 4 vetting, 19 Dec 2026): one telegram, bare; the scan was viewed at full size and no decipherment is on the form.",
      score_note="Scored from the scan viewed 19 Dec 2026: a short bare telegram with clear words as cribs.",
      verify="Compare with the transcription in targets/diaz1886/agp1p7_extension_1889_1909; look for translated Diaz-Reyes siblings in Fondo DLI that share the table.",
      prior_art="Searched 19 Dec 2026 for this telegram: DECODE, Tomokiyo, Lasry, CEHM description, literature; no decipherment found.",
      links=[{"label":"CEHM DLI.%s.%s.1 p. 1"%(p['grp'],p['key']),"href":URL%(p['grp'],p['key'],p['grp'],p['key'])}])
    r.pop('scored',None)
    b={"date":"2026-12-19","by":BY,"seen":{"kind":"scan","where":p['where'],"extent":p['extent'],"cipher":p['cipher']},
       "prior_art":{"decode":p['dec'],"tomokiyo":p['tom'],"lasry":p['las'],"edition":p['ed'],"literature":p['lit']},
       "key_check":p['keyc'],"duplicates":p['dup'],
       "searches":[{"query":a,"result":c} for a,c in p['s']],"verdict":"open","key_held":p['keyheld']}
    r['vetting']=b; rows.append(r); vet[p['key']]=b
# Pisa
src=json.load(open('research/vetting_2026-12-18_wave3/rows_C.json',encoding='utf-8'))
for x in src:
    if x['shelfmark'].split('fol. ')[-1].startswith(('80 ','249 ')) or 'fol. 80' in x['shelfmark'] or 'fol. 249' in x['shelfmark']:
        y=copy.deepcopy(x); fol='fol. 80' if 'fol. 80' in x['shelfmark'] else 'fol. 249'
        y['vetting']={"unvetted":"The 1940 Bollettino storico pisano article on the 1494-95 Anziani letters could not be found or opened on 19 Dec 2026 (Google Books API quota exhausted, HathiTrust full-text search behind a Cloudflare check, archive.org has no Bollettino storico pisano full text), so whether it prints the envoys' letters of 1495 or deciphers this %s is unknown; the next try needs the article itself."%fol}
        rows.append(y); vet['R1924-'+fol.replace('fol. ','')]=y['vetting']
json.dump(rows,open(D+'rows_G.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(vet,open(D+'vetting_G.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(rows))
