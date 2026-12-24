attach=[]
ready=[{
"title":"Two cipher telegrams from Paris to Klopstock at the American Legation in Warsaw, signed Tasker",
"year":1920,"date":"spring 1920 (year and season from the correspondence filed before the telegrams, 7-13 May 1920)",
"correspondents":"Tasker, Paris, to Klopstock, care of the American Legation, Warsaw",
"place":"Paris to Warsaw","language":"English probable (not established)","region":"Poland-Lithuania","period":"1901-1950",
"shelfmark":"CAW-WBH, NDWP Division II, I.301.8.647, part 1, PDF pp. 109-110 (pencil folios 107-108)",
"folio_note":"Two pencil copies stamped by the military telegraph control in Warsaw. P. 109: 17 words, 29th, 19:05, about 24 five-letter groups. P. 110: from Paris, about 45 five-letter groups. The code groups are run together two by two as ten-letter words. Many letters are doubtful in the hand.",
"cls":"C","importance":1,"solvability":2,"difficulty":4,
"status":"Unread. No decoding on the file. The office's own letters of 7-13 May 1920 (pp. 106-108) treat the telegrams as an unknown cipher.",
"why":"Private code traffic of a financier at the American Legation, stopped by the Polish telegraph control. The Second Department asked whether a private person may receive telegrams in an unknown cipher.",
"score_note":"Pronounceable five-letter groups point to a commercial code. Repeats are visible (kukib five times, bowpug twice), but reading it needs the code book, and the copies are uncertain.",
"verify":"Copy both sheets again at high zoom, then test the groups in the five-letter commercial codes in use by 1920 (Bentley, ABC 6th edition, Western Union). None was tested here.",
"source":"Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), fonds I.301.8, Second Department of the Polish High Command, radio and cipher files.",
"links":[{"label":"Scan, p. 109","href":U%('647_1',109)},{"label":"Scan, p. 110","href":U%('647_1',110)}],
"access":"image","seen":"image","needs_archive_scan":"no","scored":"vetted","counted":True,
"vetting":{"date":"2026-12-23","by":"Claude Opus 5.6 swarm, lane wbh_y2","verdict":"open",
"seen":{"kind":"scan","where":"On-disk PDF I_301_8_647_1.pdf, pp. 109-110, read at full size; pp. 106-108 and 111 read as context","extent":"Two telegrams, about 69 five-letter groups","cipher":"P. 109: kukib uhuhl gidub moorl vatav ... leovs epyca ergag moffe; p. 110: onaxl kukib bajet wacob telaf iklo. elgaz wumbu k (hand doubtful)"},
"prior_art":{"decode":"The repository's harvested DECODE digests (research/catalogue_harvest/decode) searched for Klopstock: no record. The live site was not consulted.","tomokiyo":"Not checked (no network in this lane).","lasry":"Not checked (no network in this lane).","edition":"Not checked (no network in this lane).","literature":"Not checked (no network in this lane)."},
"key_check":"No key or code book on the file (647/1-3 paged in full). No commercial code book was tested.",
"duplicates":"known.py run for I.301.8.647 and Tasker: no entry for these telegrams. The two sheets are one record because they share sender, addressee and code.",
"searches":[{"query":"Repository: known.py, I.301.8.647","result":"Only a note in targets/kodst1920 on part 2 p. 24"},{"query":"Repository: known.py, Tasker","result":"No hit"},{"query":"DECODE digests: Klopstock","result":"No record"}]}}]
held=[
{"title":"Kod St telegram 45945/II to Rittmeister Kniaziolucki, 5 October 1920: a cleaner copy, now partly readable","shelfmark":S%('633, part 2','p. 107-108'),"link":U%('633_2',107),
"reason":"Known system and known message: the Hughes copy of the telegram withdrawn as catalogue id 9418 (other copies in 640/3 pp. 36, 38, 39). This copy settles most doubtful groups. targets/kodst1920/fit.py on the 82 body groups gives the digit permutation 7028316945, score 101.7 against -85.9 for the best of six in-group digit shuffles, margin 122.9; 71 of 82 mapped groups are in the framework. With key.tsv it reads in part: '... należy natychmiast zakomunikować atamanowi. Proszę za[wiad]ować główn[ego] atamana [o] następujące[m]: rosyjscy bolszewicy z[amierzają] w tych dniach ... na główn[ego] atak... ma na ... cel wydan[e] ... pieniędzy. Zamach ma[ją wykonać] oficer[owie] i żołnierze z tej ...'. That is a warning of a Bolshevik attempt on Ataman Petliura. Words in square brackets are supplied. Not published here: the coordinator may add it to targets/kodst1920."},
{"title":"Pencil key 'Klucz Proletarij', introduced 15 May 1920","shelfmark":S%('626, part 1','. 20'),"link":U%('626_1',20),
"reason":"Digit-pair table, marked incomplete by the bureau, on a 58th Division to XII Army message (Zhytomyr 17 May, read 18 May). 01=5 03=8 05=н 06=6 13=г 14=2 15=е 16=а 17=ь 18=б 19=ч 21=ф 22=и 24=м 25=к 27=з 30=п 31=р 32=ж 33=о 35=д 38=ю 40=а 44=7 45=л 47=г 51=б 53=с 58=к 59=у 62=т 64=ш 65=3 66=д 74=1 84=в 86=р 94=я 95=щ 97=т. Tested on 6994 (22 May 1920): 43% and 31% of pairs covered at the two phases, no reading. It is not the table of 6955."},
{"title":"Polish 'Ch' cipher change of 1 September 1919 with a worked example","shelfmark":S%('647, part 1','p. 3-6'),"link":U%('647_1',3),
"reason":"The Polish army's own system, with the example read on the page: 35468 12293 45863 59815 64766 15688 37614 26644 87688 09238 = 'Oddziały nasze zajęły Bobrujsk'."}]
exec(open(os.path.join(H,'data2.py'),encoding='utf8').read())  # cribs, kun
ready.append(kun)
