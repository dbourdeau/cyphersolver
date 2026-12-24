import read_test as T
S={
'4':{0:'gab',1:'quil seroit empresse de',2:'recevoir bestimmte',3:'zwey uhr',4:'conferenz',5:'stunde',7:'stdenenselben',8:'form des gespraechs',9:'legen',10:'t',11:'sezen',12:'chiffriren',13:'ten',14:'verzeihen',15:'dem',16:'post',17:'er'},
'5':{0:'den',1:'selbst',2:'fall',3:'commissaire ernannt',4:'behauptung',5:'garantie',6:'st',7:'ruirt',8:'ll',9:'ienen',10:'dessen',13:'rstellung beseitigen',14:'garantie',17:'handen',18:'dem westphaelischen',19:'geleitete',22:'autorisirt',23:'princip',25:'zelne',26:'glieder',27:'brandenburg',28:'gehet',33:'dem',34:'dem',35:'des',36:'blos',37:'s',38:'beschoenigung',39:'des',40:'igen',41:'verfahrens',42:'s',43:'erleichtert',44:'ge',45:'batavische'},
'11':{4:'gelegenheiten',5:'tenden',7:'leider',9:'den',10:'gepfl',11:'anzte',12:'gang',13:'diplo',14:'matischen',15:'schritte',16:'nommen',17:'saetzen',18:'be',19:'har',20:'lich',21:'keit',23:'gefehlten',24:'keit',25:'wurz',26:'eln gef',27:'asst',28:'streiten',30:'beiseitigen',31:'glieder',32:'zogen',33:'s',35:'gesprochen',36:'verw',37:'ike',38:'lt',43:'com',44:'ite',46:'ab',47:'wei',48:'ch',49:'en',50:'entscheidung',51:'s gericht',52:'un',53:'loes',54:'ba',55:'re',56:'entschiedener',57:'erneuerten',58:'s',59:'hoer',60:'en',61:'bekannte von abeln',62:'haerter',63:'mich',65:'k',68:'gehoerigem',69:'druk',70:'besondere',71:'gang',74:'gelegen',75:'dung',76:'courier',78:'sser',79:'bekannt',80:'ihn',81:'be',82:'lasnes',83:'posten',84:'chef',85:'ar garde',87:'duroc chef de',88:'garde des tuilleries',89:'elite'}}
last={'4':17,'5':46,'11':89}
o=open('segments2.tsv','w'); o.write('# dispatch.run\tpart\tcipher numbers\tsame stretch of the period clear, copied blind (umlauts as ae oe ue; j as i)\n')
for n,s in S.items():
    R=T.runs(f'Nr{n}-chiffre.txt'); half=len(s)//2
    for q,(i,t) in enumerate(s.items()): o.write(f"{n}.{i}\t{'T' if q<half else 'H'}\t{' '.join(R[i])}\t{t}\n")
    ex=[i for i in range(last[n]+1) if i not in s]; print(n,'runs covered by the clear',last[n]+1,'used',len(s),'left out',ex,'numbers left out',sum(len(R[i]) for i in ex),'used',sum(len(R[i]) for i in s))
