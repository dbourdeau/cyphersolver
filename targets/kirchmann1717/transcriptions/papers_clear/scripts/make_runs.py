"""make_runs.py: revised run readings of the eight papers (21 Dec 2026). Starts from the filed run files and replaces the runs whose
word division or words were wrong, as found by joining them with the clear text and the plain texts of the time. The key, the
transcription and the counter are unchanged. Writes reading/papers_runs.tsv and reading/READING_CHANGES_papers.tsv."""
from pathlib import Path
H=Path(__file__).resolve().parent.parent; K=H.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717'
N={
('0059R','0'):"<Kirchmann>",
('0059R','4'):"[?] <les Etats de Suede>",
('0059R','7a'):"<la Cour de Prusse>",
('0059R','18'):"faciliter une desce-",
('0060L','1'):"-nte en <la Scanie>",
('0060L','6'):"s autres alliez",
('0060L','7'):"-roient <Guerre> en",
('0060L','8'):"-at d en",
('0060L','9'):"du <le Roi de Prusse> sous",
('0060L','16'):"poltronne pour s oser",
('0060R','10'):"sur le cote",
('0060R','13'):"tenoient avec une <Armee> de <50> <1000> hommes",
('0060R','22'):"parer ses forces et de faire tete a l",
('0060R','23'):"et a l autre <Armee>",
('0061L','11'):"dependance dont <le Czaar>",
('0061L','12'):"laisser sortir <le Roy de Pologne>",
('0061L','17'):"epuise par une longue <Guerre> pour y vouloir songer",
('0061L','19'):"toute sa concurrance qu une tran-",
('0061L','20'):"-le possession dans son royaume",
('0061R','8'):"de <la Cour de Vienne> que de <la France>",
('0061R','12'):"le <Congress> pour une <Paix generale> n ait pas lieu et",
('0061R','14'):"la direction du premier",
('0062L','3'):"conserver le titre de roy pour Stanislas et luy fixer une pension",
('0062L','18'):"<le Czaar> feroit un accommodement avec <le Roi de Suede> a notre exclusion",
('0062R','1'):"<le Roy de Pologne>",
('0053L','3'):"nous mettre dabord de la partie",
('0084L','8'):"les gard-",
('0084R','1'):"-er encore <6> mois",
('0053L','4'):"en pourparler auec <le Czaar> peut etre lauroit on trouue plus traitable",
('0053L','6'):"lon declarat de la part de <la Suede> au <le Czaar> quon souhaitoit de se raccommoder aussi auec nous et qu apres etre conuenu sous main auec nous on chargeat <le Czaar> meme de nous en faire la proposition",
('0056R','1'):"la declaration faite a <Vienne> ny soit fort goutee si elle est positiue",
('0056R','2'):"comme le ministere en <la Suede> en a ete dauis",
('0056R','3'):"que <le Roy de Suede> uouloit bien que <l'Empereur> parut a <Brunswic> comme <Mediateur> mais non comme chef de lempire qui sera donc le plenipotentiaire du <le Roy de Suede> au <Congres> de <paix> iespere que ce sera <le B. de Gortz>",
('0056R','4'):"<Hambourg> qu il ira de <la France> en <la Suede>",
('0056R','6'):"liaisons qu il croit que nous auons auec les cours d <l'Angleterre> et de <la Cour de Prusse> ne nous en empecherons pas puisqu elles ne sont pas dune nature a nous faire de-",
('0058L','1'):"-pendre delles plus que notre interet ne le demande comment est ce que <le B. Goertz de Suede> est auec la cour de cassel elle se donne touiours de grands mouuements pour detacher quelques uns des alliez",
('0058L','3'):"sparr qui y est le hait plus que personne",
('0058L','4'):"la dite cour ne paroit pas etre de ses",
('0058L','5'):"<le Roi de Suede> ne <Traite>roit pas auec <la Cour de Prusse>",
('0058L','6'):"detacher principalement <le Roy de Prusse> quoique hettler ait aussi sonde le terrain a la cour du <le Czaar> <le B. de Gortz> sait que de notre cote",
('0058L','7'):"uoulu prendre dautre canal que le sien",
('0058L','8'):"preter loreille aux insinuations du <Landgrave de Cassel>",
('0068R','3'):"nous uoyons que lon continue de nous conter",
('0068R','5'):"un effort pour acheuer de mettre <le Roi de Suede> a la raison",
('0068R','6'):"nous nen sommes plus empechez par <les Confederez>",
('0068R','7'):"<le B. de Gortz> a tort sil croit",
('0068R','8'):"raisonnement quil uous a tenu que <les Etats de Suede> nous feroit",
('0068R','10'):"-s affaires du <le Roi de Suede>",
('0068R','12'):"la b-",
('0069L','1'):"-onne harmonie entre les alliez dacheuer de le reduire laquelle harmonie ne sauroit manquer de se retablir entre eux",
('0069L','2'):"un peu derangee presentement",
('0069L','3'):"<Goertz>",
('0069L','4'):"<le Roy>",
('0069L','5'):"stanislas aiant de nouueau aigri <le Roy de Pologne> par la correspondance quil a entretenu",
('0069L','6'):"auec <les Confederez>",
('0069L','7'):"des que ie serai a <Varsovie>",
('0069L','8'):"<Mr d'Ilgen> me uint uoir hier auec un air tout emu pour",
('0069L','9'):"<Goertz> etoit par-",
('0069R','1'):"-ti de <la Haye> sous pretexte daller en <la France> mais quon lasseuroit en meme tems quil netoit alle qua <Amsterdam> et quil sy tenoit deguise et cache",
('0083R','2'):"un honnete homme de nos amis me dit quil a lu en original une relation de loelhoefel du <20> <6> <Decembre> ecrite dun bout a lautre de sa propre main",
('0084L','5'):"uenir une <la Diete> en <3> mois dici cum omnibus solennitatibus consuetis et cum libera uoce uetandi",
('0085L','2'):"-s armes contre eux",
('0085L','3'):"une conference chez les iesuites elle auoit indique les moiens de maintenir larticle du <Traitte> qui les regarde tel quil etoit arrete et quelle animoit leueque de cuiauie contre eux",
('0085R','3'):"<le Roi de Prusse> luy aiant ote",
('0085R','5'):"subsister sans les aumones",
('0086L','1'):"-ment soutenir le <Traite> dont uous auiez ete les plenipotentiaires",
('0086R','2'):"V.E. luy faisoit tort que tous les <Ministre>s polonois et nommement leueque de cuiauie meme luy rendoient le temoignage quil ne leur auoit iamais",
('0088R','2'):"loelhoefel mandoit a <la Cour de Prusse> que <S.E. le Feldmarechal C. de Flemming> eut ete informee du contenu de sadite relation <Mr d'Ilgen>",
('0088R','3'):"par quel canal elle mauroit ete communique en y de rendre certain onnete homme malheureux",
('0089R','2'):"meme auant dentrer que <le Roy> etoit de tres mauuaise humeur",
('0091R','2'):"nos gens auoient trop pille en <la Pologne> et quils auoient pousse par la les polonois a se confederer hors de saison",
('0092R','2'):"souuerain comme il le seroit",
('0092R','4'):"<le Roy de Pologne>",
('0094L','2'):"nous coupiez entierement de la mer baltique et uos successeurs moins de nos amis peut etre que <le Roi de Prusse> nous auroient fait creuer",
('0095L','1'):"-re",
('0095L','2'):"<le Roy de Prusse>",
('0095L','3'):"tems futurs que les presents",
('0095R','1'):"<Mr d'Ilgen>",
('0096L','1'):"<le C. Dehnhoff>",
('0096R','1'):"ses collegues",
('0096R','2'):"loelhoefel",
('0096R','3'):"<Vienne> <S.E. le Feldmarechal C. de Flemming> deuinera facilement lautrice",
('0096R','4'):"faut quelle singere dans les affaires",
('0096R','5'):"correspondence qui nous pourroit un iours",
('0107R','1'):"withwort",
('0109R','1'):"[?]",
('0110L','1'):"nen fasse rien",
('0110R','1'):"paroitre a <le C. Virmond> qui est chez uous",
('0110R','2'):"laisse ici un de ses <Secret> aires que ie luy puisse dire les choses les plus connues pour les mander a <le Baron de Manteuffel> luy meme et sil y a quelque affaire <Secret>e sur le tapis que ien fasse un petit recit en chiffre et que son <Secret> aire",
('0110R','3'):"le copier en chiffre en ma presence et de me rendre mon brouillon",
}
old={};order=[]
for f in('N1','jan1717','k2','cov','0068R'):
    for l in open(K/f'reading/{f}_runs.tsv',encoding='utf-8'):
        if l.startswith('0'):
            p,r,t=l.rstrip('\n').split('\t'); old[p,r]=t; order.append((p,r))
new=dict(old); new.update(N); order+= [k for k in N if k not in old]
P=['0059R','0060L','0060R','0061L','0061R','0062L','0062R','0044R','0045L','0053L','0056R','0058L','0068R','0069L','0069R','0081L','0081R','0083R','0084L','0084R','0085L','0085R','0086L','0086R','0087L','0088R','0089L','0089R','0091R','0092L','0092R','0094L','0094R','0095L','0095R','0096L','0096R','0107R','0108L','0109R','0110L','0110R']
order=[k for k in order if k[0] in P]; order.sort(key=lambda k:(P.index(k[0]),int(k[1].rstrip('a')),k[1]))
O=H/'pkg/reading'
with open(O/'papers_runs.tsv','w') as f:
    f.write("# Run readings of the eight papers, revised 21 Dec 2026 (scripts/make_runs.py; changes in READING_CHANGES_papers.tsv). Conventions of count_reading.py: '-x' at the start of a run = the end of a word begun before it; 'x-' at the end = continued in the next run.\npage\trun\treading\n")
    for k in order: f.write(f'{k[0]}\t{k[1]}\t{new[k]}\n')
with open(O/'READING_CHANGES_papers.tsv','w') as f:
    f.write('page\trun\tfiled 20 Dec 2026\trevised 21 Dec 2026\n')
    for k in order:
        if old.get(k)!=new[k]: f.write(f"{k[0]}\t{k[1]}\t{old.get(k,'(not read)')}\t{new[k]}\n")
print(len(order),'runs',sum(old.get(k)!=new[k] for k in order),'changed or new')
