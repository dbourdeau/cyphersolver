# Hand classification of every gap ([code] = no key value, [?code] = doubtful group) in the seven decodes.
# cat: B = bounded guess (key order + sentence); W = sentence guess, key order only approximate;
#      D = doubtful group, the key value of the digits as read fits the sentence;
#      D2 = doubtful group, read with one digit changed to a neighbouring valued code;
#      O = left open; N = left open, opening/closing group with no place in the sentence.
# (cat, guess, remark)
NULLS={c:('N','','opening/closing group') for c in
 '1686 2500 1640 3078 3088 2370 350 2160 2141 168 550 440 557 230 1820 2142 1181 3226x'.split()}
G={}
G['248']={
 '3043':('B','efforts',''),'1271a':('W','Sé-','sentence: the same name is spelt -se -gu- -r elsewhere; the slot lies among sei-/sem- words'),
 '1622':('B','Vice',''),'1124':('W','relation','sentence; strict order would put relation after relatif (1125)'),'1775':('B','yeux',''),'1251':('B','sang',''),
 '2023':('B','accid-',''),'83':('B','incessamment',''),'1134':('B','ren-','also No 259 (ren-contrer)'),
 '?1436':('D','-t',''),'?3020':('D','et',''),'2753':('B','dat-','also Nos 259, 260 (datent, datée)'),
 '?3014':('D','en',''),'3426':('B','24','number run: 3416 = 15, 3427 = 25'),
 '2225':('B','beau','also Nos 260, 261 (beau mémoire, beau-frère)'),
 '1374e':('B','St-','also No 260 (hi-st-oire)'),'3140':('B','étoient','a verb form next to 3138 étoit'),'?134':('D','-ir',''),
 '?1506':('D','tout',''),'?3000':('D2','entend-','if the doubtful second digit is 1: 3100 lies between 3077 -ent and 3101 entière-; 3100 itself has no key value'),
 '1616b':('W','-ve','sentence only (Maison-neuf-..); the slot lies in the ver- words'),
 '3333a':('B','-gu-',''),'721':('B','parce','also No 258'),'3332a':('B','-gu-',''),'3258':('B','foible',''),
 '1206':('B','risque','also No 258'),'1610':('B','veill-',''),'2427':('B','compt-','also No 258'),
 '1336':('B','somme','also No 260 twice'),'1635':('B','vite','also No 258 (iné-vit-able)'),
 '1633c':('B','visi-',''),'2767':('B','défi-',''),'2717':('B','Chreptowicz','a C proper name before Constantinople, after "Vice Chancelier"'),
 '1733':('B','w-','also annex 249'),'3336':('B','garant-',''),'625':('B','offici-','also No 260 (officier)'),
 '549':('O','','after nul/numéro; "une ..le par anticipation"'),
 '1686':('O','','after "Mr"; elsewhere an opening/closing group'),'1357':('O','','after "Mr"'),'448':('O','','after "Mr"'),
}
G['249annex']={'748':('B','pénétré',''),'1733':('B','w-',''),'?3017':('D','-er',''),
 '739':('W','parti','sentence; the slot (after particulière-, before pas) fits a form of partir, not the bare participle at 733'),
 '2415':('B','commande-','also No 262'),}
G['258']={'2276':('B','-cla-',''),'2177':('B','Avril',''),'?2473':('B','contraire','doubtful digit; same value fits 2473 in No 259'),
 '?3053':('D','elle',''),'2161':('B','autenti-','period spelling autenticité'),'?2042a':('B','-act-','doubtful digits both times'),
 '?2021':('D','absolu-',''),'?3017':('D','-er',''),'721':('B','parce',''),'80c':('B','im-',''),'?1506':('D','tout',''),
 '1206b':('B','Ris-','Ris-tre-t-to, underlined in the original'),'?1083':('D','recherch-','key value is T'),
 '?2087':('D','-ant',''),'?1246':('D','savoir','key value is T (sauroit; other value savoir)'),
 '548':('B','numéro','also No 261'),'3216b':('B','facti-','low confidence in the word; the bound is fac-/fai-'),
 '1206':('B','risque',''),'2427':('B','compt-',''),'3214':('B','facile-',''),'?1021':('D','que',''),
 '1581':('B','vu','also No 260'),'1635':('B','-vit-',''),'?2015':('D','-able',''),'1616':('B','vers','also No 262 (par devers)'),
 '2277':('B','-cle-',''),'?1778':('D','-z',''),}
G['259']={'?3053':('D','elle',''),'1515b':('B','-tra-',''),'2753':('B','dat-',''),'?1021':('D','que',''),
 '?3015':('D','ép-','key value is T'),'1134':('B','ren-',''),
 '?205':('D2','appren-','ink blot inside the group: 2105 = appren- (P)'),
 '2853':('B','don','twice'),'300':('W','lundi','sentence; strict order would put lundi after lui (301)'),
 '2025b':('B','accomp-',''),'?2461':('D2','comme','if the doubtful 6 is a 1: 2411 = comme (S)'),
 '2473':('B','contraire',''),'?2068':('D','alors',''),'?2045':('D','affaire',''),'755':('B','perse','a printed cotton, paired with indienne'),
 '?587':('D','on',''),'2343':('B','Chambellan','twice'),'1432':('W','-ski','sentence (Ob-or-..); last slot before the T syllables'),
 '?414':('D','mention',''),'?1531':('D','très',''),'37c':('B','hum-',''),'?1060':('D','-ri-',''),
 '2140':('B','autant',''),'3055':('O','','sense wants "écrit" (3035); in No 260 the same code fits éloigne-'),
 '2074':('B','ami','low confidence; cf. 2074a ami- in No 262'),'513':('B','néglig-',''),
 '?538':('D','notions',''),'?2836':('D2','deux','if the doubtful last digit is 0: 2830 = deux (S)'),
 '862':('B','procur-',''),}
G['260']={'?1713':('D2','vrai','if the doubtful last digit is 5: 1715 = vrai- (S)'),'583':('B','-on',''),
 '?2002':('O','','as read = an- (P), no sense; a noun is wanted'),'252':('O','','between lang- and -len-; "pris .. chemin"'),
 '2378':('B','chemin',''),'1333e':('B','Sol-','Sol-di-n in the Neumark'),'1272':('B','selon',''),'2753':('B','dat-',''),
 '?2734':('D','de',''),'1334':('B','sollicit-','twice'),'754':('B','perm-','also No 262 (perm-et-tre)'),
 '138':('B','-ission','also No 262 (dém-ission)'),'314':('O','','end of L; sense "en personne" / "lui-même"'),
 '3246':('B','fils','three times; also No 261'),'2050':('B','afin',''),'1581':('B','vu',''),'682':('B','pla-',''),
 '2328':('B','-cer',''),'625':('B','officier','twice'),'86':('B','inconvénient',''),'2307d':('B','cap-',''),
 '107':('B','ingrat-',''),'1336':('B','somme','twice'),'?3053':('D','elle',''),'1031':('B','quatre',''),
 '3236':('B','femme','twice'),'1513b':('W','Tren-','sentence (..-k = Trenck); the slot lies before tra-'),
 '?1037':('D','quelque',''),'1081b':('B','recev-',''),'1347':('B','soulage-',''),'2084a':('B','ann-',''),
 '2084':('B','année',''),'1530b':('B','Tren-',''),'?2267':('D','-ci',''),'?1264':('D','second',''),
 '3055':('B','éloigne-',''),'?45':('D2','-mer','both digits doubtful; 415 = -mér- (P)'),'2752':('B','-dan-',''),
 '2401e':('B','ci-',''),'2347':('B','Chancellerie',''),'211':('O','','a K proper name before Kiciński (216): "Général K.."'),
 '1253':('B','satisf-','followed by -ation, where -action is wanted'),'416':('B','mère',''),'47':('B','-ju-',''),
 '1374e':('B','-st-',''),'?3378':('D',',','punctuation'),'?415':('D','-mèr-',''),'?1440':('D','tê-','key value -te-'),
 '3148a':('B','évid-',''),'2225':('B','beau',''),'1617d':('B','-veu',''),'3273':('B','fortune',''),
 '?1045':('D','quoique',''),'516':('B','net-',''),'3360':('B','gros-',''),'545':('B','-ns',''),'1617':('B','veuille','same number as 1617d -veu'),}
G['261']={'1752':('B','Wurtemberg','No 262 has 1751 for the same name'),
 '3263':('W','fonction','sentence; strict order would put fonction before fonde- (3262)'),
 '3250':('W','finale-','sentence; strict order would put finale- before fini- (3248)'),'2225':('B','beau-',''),'2827':('B','dévoue-',''),'548':('B','numéro',''),
 '3438a':('O','','a number above quarante (3434a); with the following 6'),'?3304':('D','-g',''),'16':('B','Haye',''),
 '?2051':('D','-age',''),'3246':('B','fils','twice'),'1374d':('B','Sta-','also No 262 (sta-tu-é)'),'31c':('B','-hou-',''),
 '2721':('B','Courlande','twice; a C proper name after Constantinople'),'2867c':('B','Duché',''),'?2060b':('D','aî-','key value -ain'),}
G['262']={'2862':('O','','sense wants "dernier" (2802); the slot (doute..droit) does not allow it'),
 '1751':('B','Wurtemberg','twice'),'138':('B','-ission',''),'2415':('B','commande-',''),'274':('B','Lithuanie',''),
 '?2082':('D','-ance',''),'1616':('B','vers',''),'2831':('B','-dict-',''),
 '3847':('O','','outside the code range; sense wants "dit" (2847)'),
 '665':('W','Ogiński','sentence (grand Général, Lithuania); an O proper name after the last O words; order cannot fix which'),
 '1111':('B','réflexions',''),'?1385':('D','sujet',''),'?2887':('D','Duc',''),'?3018':('D','-s',''),
 '1300':('W','serment','sentence; strict order would put serment after sérieux (1301)'),
 '3001':('O','','twice, a person; sense wants "lui" (301)'),'?3381':('D','.','punctuation'),'?2043':('D','actuel-',''),
 '?3130':('D','estim-','key value is T'),'3224e':('B','fam-',''),'2228c':('B','Bes-',''),'?2481':('D','convers-','key value is T'),
 '1374d':('B','sta-',''),'2074a':('B','ami-',''),'754':('B','perm-',''),
 '1381':('O','','sentence end; sense wants a full stop (3381)'),'1411c':('B','sus-',''),'2103':('B','applanir',''),
 '3126':('B','essentiels',''),'?1308':('D',"s'il",''),'1607a':('B','-va-',''),}
for d in G:
    for c,v in NULLS.items(): G[d].setdefault(c,v)
