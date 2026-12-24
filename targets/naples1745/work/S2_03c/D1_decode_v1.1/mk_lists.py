# S2-03c word lists for the strict count on the v1.1 first-pass decode (figure of record). Judged by eye by the AI reader on decode_firstpass_INTERNAL_v1.1.txt AFTER it was stamped.
# NONSENSE = whole word counted N. EMEND = word reads only if one group is taken differently (that group counted E). A word needing two changes is NONSENSE. python3 -I mk_lists.py > lists_v1.1.json
import json
ET='e/ed (the word "and")'; DA='da (before l: dall)'
N={'R8124':['ami<85>nonodaechi'],
 'R8123':['auuifsiie','oa','mimandel?hino','ri','denu<30>','aipdelab','riuere','sianel'],
 'R8122':['scriche?e','cosab?siara'],
 'R8120':['persu<??>?afnon','dou?ode<79>h','chiiida','gia<9010>st<11>?'+DA+'<9037><79>t','pairnei','fnonio','ereticne','i?non'+ET,'rni','uessafdsi','pieconnon'],
 'R8118':['abbrucai?<79>tl','daFARleeabite?<9138>e'],
 'R8117':['s','ai?aliilanon','t','c','difenrrsi','p'],
 'R8116':['assicurarepnon<64>nelse<19>alr'],
 'R8115':['intiicond<??>?ne','aialiilanon<69>h<57>'],
 'R8114':['ra?allegra?dsi?','aboconde','<59>chegchimi<85>sii','marl?to','siierdir','denenel<00>','osseegfd'],
 'R8113':['ueerre','dial<85>uqunon','t<85>siiie','ba','ue<??>?oareQUESTa?i','reemoznelo','quai?eblarr','scoprirane?io'],
 'R8128':['senublanodu','ri','nonopildsi','<9308>sofabraamo']}
E={'R8124':{'conglidiFRANCIAquesta':1},
 'R8123':{'potei':1,'lego?e':1,'aggaare':1,'guouo':1,'aare':1,'f?tinuano':1},
 'R8122':{'passarz':1,'pederemo':1,'manipolazaone':1,'penda?ero':1},
 'R8120':{'TUTTnon':1,'occupah?':1,'manegi?non':1,'nel?apere':1,'guaa':1,'cidere':1,'uessi?zioni':1,'iluai':1},
 'R8118':{'stafb'+ET+'ta':1,'stauae':1,'rimedioQUELabbiano':1},
 'R8117':{'r?ma':1,'poc':1},
 'R8116':{'rimchio':1,'buonchi':1,'dilaziosi?':1},
 'R8115':{'partz':1,'endaiquez':1,'parlessimo':1},
 'R8114':{'raue':1,'prensione':1,'guarglino':1,'pardi':1},
 'R8113':{'QUELMINISTReero':1,'ESSEREempulso':1,'scdaupoli':1},
 'R8128':{'delllo':1,'iisogno':1}}
print(json.dumps({'NONSENSE':N,'EMEND':E},ensure_ascii=False,indent=1))
