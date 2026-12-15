# Quelle der Abschrift A (von Hand aus den Vergroesserungen gelesen). Kurzformen -> kanonische IDs; schreibt daten/abschrift_1212_A.txt
import sys; sys.path.insert(0,'code')
from agent_A_lines import L
M={'V':'[VENUS]','DU':'[DREI_U]','DO':'[DREI_O]','d':'[D]','dT':'[D_T]','Q':'[QUAD]','E':'[E_REV]','H3':'[GATTER3]','CR':'[C_REV]',
'H2':'[GATTER2]','C':'Lc','=':'[GLEICH]','T':'[TAU]','t':'Lt','x':'Lx','m':'Lm','n':'Ln','p':'Lp','h':'Lh','f':'Lf','q':'Lq','W':'[OMEGA]',
'O':'[KREIS]','OP':'[KREIS_PKT]','+':'[KREUZ]','II':'[GEMINI]','PI':'[PI]','MM':'[MM]','Z':'[OXO]','Y':'[BOGEN]',
'EM':'[ZWINGE]','BG':'[DREI_GROSS]','ST':'[STERN]','VK':'[V_KREIS]','&':'[SCHLEIFE]','M':'[MARS]','OH':'[O_GATTER]','HO':'[GATTER_O]'}
def conv(s):
    out=[]
    for tok in s.split():
        if tok in '|/': out.append(tok); continue
        k,i=tok.split(':',1); q=''
        if i!='??' and i.endswith('?'): i,q=i[:-1],'?'
        out.append(f'{k}:{M.get(i,i)}{q}')
    return out
def bbox(line,xa,xb):
    p,x0,yl,x1,yr=L[line]; f=1/0.43
    y=lambda x:(yl+(yr-yl)*((x*0.43-x0)/(x1-x0)))*f
    a,b=y(xa),y(xb); return p,(xa,int(min(a,b)-45),xb,int(max(a,b)+60))
S=[]
def st(nr,klar,zeilen,notiz): S.append((nr,klar,zeilen,notiz))
st('1','etwan darauß entstehen möcht,',[
('1a',1420,2485,'e:V t:5 w:33 a:12 n:DU | -:& -:OH | d:9 a:27 r:p a:12 u:x s:f | -:13 -:25'),
('1b',305,1361,'e:2 n:d t:4 s:f t:4? e:V h:= e:2 n:DU | -:25 | m:Q e:V c:O h:T t:4 e:2 | -:&')],
'„darauß“ endet auf nur ein s-Zeichen (Lf). „möcht“ ist „mechte“ geschrieben: e-Zeichen [VENUS] für ö und ein zusätzliches e (2) am Ende. Das zweite t in „entstehen“ ist verkleckst/überschrieben, Grundform 4 erkennbar.')
st('2','disem disordine remediren wolten,',[
('1c',655,2475,'d:50 i:m s:q e:2 m:DO | -:M | d:9 i:m s:q o:E r:p d:9 i:m n:DU e:2 | -:100 | r:n e:V m:DO e:2 d:9 i:m r:p e:2 n:d | w:33 o:E? l:H3? ?:?? e:2 n:DU | -:HO')],
'„wolten“: Das o-Zeichen hat rechts einen kleinen Zusatzkringel, [GATTER3] hat einen überlangen ersten Strich (Korrektur). Das Zeichen für t liegt unter einem Klecks und ist nicht lesbar, nur ein nach links unten auslaufender Schwanz ist sichtbar.')
st('3','große gefahr gerathen wehre',[
('1d',510,2125,'g:h r:p o:E s:f s:q e:2 | -:13 | g:10 e:V f:7 a:12 h:T r:p | -:25 | g:h e:2 r:n a:27 t:4 h:= e:V n:DU | -:M | w:33 a:27 r:p e:V | -:100')],
'ß = zwei s-Zeichen (Lf Lq); zwischen beiden ein feiner Haken, als Verbindungsstrich gewertet. „wehre“ ist in der Chiffre „ware“ (33 27 Lp [VENUS]): a statt e, kein h.')
st('4','den Türkhen die werckh mit den worten offtermalen nit über ainstimben,',[
('2a',1285,2410,'-:25 | d:9 e:2 n:DU | -:& | t:5 u:x r:p k:H2 e:2 n:d | -:25 | d:9 i:m e:V | -:HO'),
('2b',80,2400,'w:33 e:2 r:p k:C h:= | -:13 | m:Q i:m t:4 | -:13 | d:9 e:2 n:d | -:100 | w:33 o:E r:p t:5 e:2 n:d | -:M | o:E f:OP f:7 t:4 e:2 r:p m:DO a:12 l:H3 l:CR e:2 n:d | -:14 | n:DU i:m t:4 | -:HO?'),
('2c',80,1095,'u:x b:30 e:2 r:n | -:100 | a:27 i:W n:d s:q t:4 i:m m:DO b:+ e:2 n:d | -:25')],
'„Türken“ mit einem k-Zeichen ohne h; „werkh“ ohne c; „offtermallen“ mit ll. Vor dem letzten Blender der zweiten Zeile eine geschwärzte Stelle (Streichung oder Klecks), das Blenderzeichen ist deshalb nur teilweise sichtbar. ü und u haben dasselbe Zeichen.')
st('5','in der still abschrifften von solcher expedition',[
('2c',1945,2495,'-:100 | i:m n:d | d:9 e:2 r:p | -:25'),
('2d',105,2520,'s:f t:4 i:W l:H3 | -:14 | a:12 b:+ s:q c:45 h:= r:n i:m f:OP f:7 t:5 e:2 n:d | -:13 | v:t o:E n:DU | s:q o:E l:H3 l:CR i:m c:O h:T e:V r:n | -:14 | e:2 x:II p:PI e:2 d:9 i:m t:4? i:W o:E n:d?')],
'„stil“ mit einem l; „sollicher“ statt „solcher“. In „expedition“ ist das t (4) von einem Fleck/Loch beschädigt, das letzte n liegt an der Blattkante und ist rechts angeschnitten.')
st('6','das zwar die schreiben an e. May. , so sy bey einem chausen in wenig tagen fortzuschiekhen willens, in guetter, paßierlicher formb begriffen, des visirs zu Ofen plenipotenz',[
('2e',1235,2520,'-:25 | d:9 a:27 s:q | -:14 | z:Z w:33 a:12 r:p | -:14 | d:9 i:m e:V | s:f c:45 h:= r:p e:2 i:m /'),
('2f',125,2520,'b:30 e:2 n:d | a:27 n:DU | {e.May.}:EM | s:q o:E | s:f y:Y | b:+ e:2 y:Y | -:100 | e:V i:m n:d e:2 m:Q | -:14 | c:45 h:T i:m a:12 u:+? s:f e:2 n:d | -:25 | i:m n:d | w:33 e:2 n:DU i:W g:h'),
('2g',90,2520,'-:& | t:4 a:27 g:10 e:2 n:d | -:OH | f:7 o:E r:p t:4 | z:Z u:x s:q c:O h:= i:m k:C h:T e:2 n:d | -:13 | w:33 i:m l:H3 l:CR e:V n:d s:q | -:14 | i:m n:d | g:10 u:x e:2 t:4 e:V r:p | -:100?'),
('2h',115,2530,'p:PI a:12 s:q s:f i:m r:p l:CR i:W c:45 h:= e:V r:n | -:100 | f:7 o:E r:n m:Q b:+ | -:14 | b:+ e:V g:h r:n i:m f:7 f:OP e:V n:DU | d:9 e:V s:q | -:25 | v:x i:m s:f i:m r:p s:q | -:13?'),
('2i',80,1455,'z:Z u:t | o:E f:7 e:2 n:d | -:OH | p:PI l:CR e:V n:DU i:m p:MM o:E t:5 e:2 n:d z:Z | -:25 -:&')],
'Wortzeichen [ZWINGE] = „Eur Matt.“ (e. May.). „chiausen“ mit zusätzlichem i; das u-Zeichen dort hat keinen Fußhaken und gleicht [KREUZ] (sonst b), erwartet wäre Lt. „schikhen“ ohne e; „gueter“ mit einem t; „passirlicher“ ohne e. Zwischen „begriffen“ und „des“ steht im Bild ein unverschlüsseltes „aber“, das der gelieferte Editionstext nicht hat. Die Blender am Ende der Zeilen „gueter“ und „visirs“ sind von der Blattkante angeschnitten (sichtbar „10“ bzw. „1“ und linker Teil einer 3). p hat zwei Zeichen ([PI], [MM]).')
st('7','den großen visier offentliche abschrifft',[
('2j',700,2515,'v:t o:E n:DU | -:13 | d:50 e:2 m:DO | g:10 r:n o:E s:q s:f e:V n:DU | v:x e:2 z:Z i:m e:2 r:p | -:100 | o:E f:7 f:OP e:2 n:d t:4 l:H3 i:W c:O h:= e:V'),
('2k',95,870,'-:OH | a:27 b:30 s:q c:45 h:T r:n i:m f:7 f:OP t:4 | -:&')],
'Vor „den“ steht chiffriert „von“ (mit sehr blasser Auflösung darüber), das im Editionsklartext der Stelle fehlt. „dem“ statt „den“. Der Titel ist hier „vezier“ geschrieben (Lx 2 [OXO] Lm 2 Lp).')
st('8','das dem visier anbe volhen würdet dahin zu trachten, damit das present hinfüro jahrlich durch einen jarlichen abgesandten und in einem bestimbten geldt von e. May. geraicht werde, destewegen ich dan fast von allen visiern tentiert worden,',[
('2l',1430,2525,'-:100 | d:50 a:12 s:q | d:9 e:2 m:Q | v:t i:m s:f i:m r:p | -:13 | a:12 n:DU b:30 e:2 /'),
('2m',120,2520,'v:x o:E l:H3 h:= e:2 n:d | w:33 u:x r:p d:9 e:2 t:4 | -:14 | d:50 a:27 h:= i:m n:d | z:Z u:x | t:5 r:n a:12 c:O h:T t:4 e:V n:d | -:M | d:9 a:27 m:Q i:m t:4 | -:25 | d:50 a:27 s:q'),
('2n',120,2539,'p:PI r:p e:V s:q e:2 n:DU t:5 | -:13 | h:= i:m n:d f:7 u:x r:p o:E | i:m a:27 r:p l:H3 i:m c:O h:T | -:100 | d:9 u:x r:p c:45 h:= | e:V i:m n:d e:2 n:DU | i:W a:12 r:n l:H3? i:m c:OP? h:= /'),
('2o',130,2535,'e:2 n:DU | -:14 | a:27 b:+ g:h e:2 s:q a:12 n:d t:4 e:V n:d | -:OH | u:x n:DU d:9 | i:m n:d | -:M | e:2 i:m n:d e:V m:Q | -:& | b:30 e:2 s:q t:4 i:m m:Q b:+ e:2 n:d | g:10 e:2 l:H3 t:4'),
('3a',195,2490,'v:x o:E n:d? | {e.May.}:EM | -:& | g:h e:2 r:p a:12 i:m c:O h:= t:4 | -:25 | w:33 e:V r:p d:9 e:2 | -:100 | d:50 e:V s:q t:4 w:33 e:2 g:h e:V n:DU | -:25 | i:m c:O h:= | d:9 a:12 n:d | -:13'),
('3b',220,2405,'f:7 a:12 s:f t:5 | v:x o:E n:dT | a:12 l:H3 l:CR e:2 n:d | -:14 | v:t i:m s:q i:W r:p n:dT | -:OH | t:4 e:V n:d t:5 i:m r:n t:4 | -:M | w:33 o:E r:n d:9 e:V n:DU | -:25 -:100 -:14 -:&')],
'„visir“ ohne e; „iarlich“ ohne h; „abgesanten“ ohne d; „bestimben“ ohne t; „gelt“ ohne d; „destwegen“ ohne mittleres e; „visirn“ und „tentirt“ ohne e. j wird mit den i-Zeichen geschrieben (Lm, [OMEGA]). In „jarlichen“ ist [GATTER3] zugelaufen, und das c-Zeichen hat im Kreis einen Strich, gleicht also [KREIS_PKT] (sonst f). Das n in „von“ vor [ZWINGE] ist durch Unterlängen der Zeile darüber gestört. Am Schluss vier Blender hintereinander. Die Zeilen 3a/3b liegen auf facs_3.')
st('9','das die Türckhen der zeit also gesinnet, das sy den friden mit e. Mt. mit schönen, guetten wortten gern erhalten, entzwischen aber des Bethlem successus consideriern',[
('3c',1540,2478,'d:9 a:27 s:q | d:50 i:m e:V | t:4 u:x r:p k:H2 e:2 n:DU | -:13 | d:9 e:2 r:n | -:100'),
('3d',186,2395,'z:Z e:V i:m t:4 | a:12 l:H3 s:f o:E | -:14 | g:10 e:2 s:q i:m n:DU n:d e:V t:5 | d:50 a:12 s:f | s:q y:Y | d:9 e:V n:DU | f:7 r:p? i:m d:9 e:2 n:dT | m:Q i:m t:4 | {e.May.}:EM | m:DO i:m t:4 | -:13 -:14'),
('3e',235,2545,'s:q c:O h:= o:E n:d e:2 n:DU | g:10 u:x e:2 t:5 e:V n:d | -:100 | w:33 o:E r:n t:4 e:2 n:d | g:10 e:2 r:p n:d | e:V r:n h:T a:12 l:CR t:4 e:V n:dT | e:V n:DU t:5 z:Z w:33 i:m s:f c:O h:= e:2 n:d'),
('3f',245,1785,'a:12 b:+ e:2 r:n | -:& | d:9 e:2 s:q | {Bethlen}:BG | s:q u:x c:O c:O e:2 s:q s:f u:t s:q | c:45 o:E n:DU s:q i:m d:9 e:2 r:n i:m r:n n:d')],
'Liegt auf facs_3 (Schlüsselblock nennt facs_2). „Türken“ ohne ch; „gueten“, „worten“ mit einem t; „considerirn“ ohne e. ö in „schonen“ = o-Zeichen; das n-Zeichen dort ist dunkel nachgezogen. Zwischen „schönen“ und „guetten“ ein unverschlüsseltes „und“. Wortzeichen: [ZWINGE] = Eur Mt., [DREI_GROSS] = Bethlem/Bethlen. Das r in „friden“ ist verkleckst.')
st('10','erwartten,',[
('3f',1940,2510,'e:2 r:p w:33 a:12 r:n t:4 e:V n:dT | -:14')],
'Liegt auf facs_3. „erwarten“ mit einem t. Das letzte n ist eine flach gezogene Form von [D_T].')
st('11','sich demnach demselben gemäß reguliern wol ten,',[
('3g',365,2500,'s:q i:m c:O h:= | -:25 | d:9 e:2 m:Q ?:?? n:DU a:12 c:O h:T | -:100 | d:9 e:2 n:d s:q e:V l:H3 b:+ e:2 n:DU | g:h e:2 m:DO a:12 s:q | r:n e:V g:10 u:t l:CR i:m r:p n:d | w:33 o:E l:H3 /'),
('3h',240,540,'t:4 e:2 n:d | -:25 -:14')],
'Liegt auf facs_3. In „demnach“ steht zwischen [QUAD] und [DREI_U] ein überzähliges, mehrfach überstrichenes Zeichen (wohl ein getilgtes Lp). „denselben“ statt „demselben“; „gemas“ mit einem s-Zeichen; „regulirn“ ohne e.')
st('12','das sy sich mit einer rechtschaffenen macht dem Bethlen apponiern, darauß zu verhoffen, das ihme mit der hülf Gottes in kürze ein nambhaffter abbruch geschehen möcht, auf welchen fall e. Mt. vor dem Türckhen wol sicher sein, im widrigen aber haben sy sich so woll vor denselben alß von den Bethlen vorzu sehen.',[
('3i',245,2470,'d:50 a:27 s:q | s:f y:Y | s:f i:m c:O h:= | m:Q i:m t:4 | e:2 i:m n:d e:V r:n | r:p e:2 c:O h:T t:4 s:q c:45 h:= a:12 f:7 f:OP e:2 n:d e:V n:DU | -:100 | m:DO a:12 c:O h:= t:5 | -:25 -:14'),
('3j',245,2545,'d:9 e:2 m:Q | {Bethlen}:BG | o:E p:PI p:MM o:E n:DU i:m r:p n:d | d:50 a:12 r:p a:27 u:x s:q | z:Z u:x | v:x e:2 r:p h:= o:E f:7 f:OP e:V n:d | d:9 a:12 s:q | i:m h:T m:DO e:V | m:Q i:W t:4 | -:13'),
('3k',245,2550,'d:50 e:V r:n | h:= u:t l:H3 f:7 | g:10 o:E t:4 ?:?? e:2 s:f | i:W n:DU | k:C u:t r:p z:Z e:2 | e:V i:m n:DU | n:DU a:12 m:Q b:30 h:= a:27 f:7 f:OP t:4 e:2 r:n | a:27 b:+ b:+ r:p u:x c:O h:T'),
('3l',265,2435,'g:h e:V s:q c:45 h:= e:2 h:= e:V n:DU | m:Q o:E c:O h:T t:5 e:V | a:27 u:x f:7 | -:13 | w:33 e:V l:H3 c:O h:= e:V m:Q | f:OP a:12 l:H3 l:CR | {e.May.}:EM | v:t o:E r:p | d:9 e:V n:d | -:100'),
('3m',245,2572,'t:5 u:x r:n k:H2 e:2 n:DU | -:25 | w:33 o:E l:H3 | s:q i:m c:O? h:= e:2 r:n | s:f e:V i:m n:DU | i:m m:DO | w:33 i:m d:9 r:p i:W g:10 e:2 n:DU | a:27 b:+ e:2 r:n | h:= a:27 b:30 e:V n:d | -:14'),
('3n',250,2555,'s:q y:Y | s:f i:m c:O h:= | s:q o:E | w:33 o:E l:H3 l:CR | v:x o:E r:n | d:9 e:V n:DU s:q e:2 l:CR b:30 e:V n:d | -:14 | a:12 l:CR s:q | v:x o:E r:n | d:9 e:2 n:d | {Bethlen}:BG | -:14 | v:t o:E r:n z:Z u:t /'),
('3o',260,740,'s:f e:2 h:= e:V n:d | -:& -:M -:100')],
'Liegt auf facs_3. Die Chiffre hat „opponirn“ (o-Zeichen [E_REV]), nicht „apponiern“. „daraus“ mit einem s; „ihme“ voll ausgeschrieben; „mochte“ mit o-Zeichen und End-e; „welchem“ statt „welchen“; „den Türken“ statt „dem Türckhen“; „vor den Bethlen“ statt „von den“. Das zweite t in „Gottes“ ist ein gefülltes, schräges Oval mit Spitze nach oben, weder 4 noch 5 (Korrektur?), daher ohne ID. In „sicher“ ist das c-Zeichen innen verunklärt.')
st('13','damit mir durch den Bonacina wexl 3.000 reichs taller alspalt sollen richtig gemacht werden,',[
('3p',870,2305,'d:50 a:27 m:Q i:m t:4 | -:& | m:DO i:m r:p | -:M | d:50 u:x r:n c:O h:= | d:9 e:2 n:DU | b:30 o:E n:DU a:12 c:O i:m n:DU a:27'),
('3q',285,2527,'w:33 e:V x:II l:H3 | d:9 r:p e:V y:Y s:f s:q i:W g:h | t:4 a:12 u:x s:f e:V n:d t:5 | -:100 | r:n e:V i:m c:O h:= s:q | t:4 a:12 l:H3 l:CR e:2 r:n | a:12 l:CR s:q b:+ a:27 l:CR d:9 | -:14'),
('3r',280,1720,'s:q o:E l:H3 l:CR n:d | r:n i:m c:O h:T t:4 i:m g:h | g:10 e:V m:Q a:12 c:O h:T t:4 | w:33 e:V r:p d:9 e:2 n:DU | -:M -:OH')],
'Liegt auf facs_3. Die Zahl ist in Buchstaben chiffriert: „dreyssig tausent“ (9 Lp [VENUS] [BOGEN] Lf Lq [OMEGA] Lh | 4 12 Lx Lf [VENUS] [D] 5), also 30.000, nicht 3.000; auch die Auflösung über der Zeile ist ein ausgeschriebenes „dreysig… Tausent“. „alsbald“ statt „alspalt“; „solln“ ohne e. Nach „Bonacina“ steht am Zeilenende ein p mit langem Querstrich durch die Unterlänge, vermutlich die Klartext-Kürzung „per“ (per wexl); nicht als Chiffrezeichen gezählt.')
st('14','mit solchen geldt,',[
('4a',370,1340,'m:DO i:W t:4 | s:q o:E l:H3 l:CR i:m c:O h:= e:V m:Q | g:10 e:V l:H3 t:4 | -:25')],
'„sollichem“ statt „solchen“; „gelt“ ohne d. In derselben Zeile folgt eine weitere chiffrierte Stelle, siehe Zusatz Z1.')
st('15','tractation wegen des Bethlen amonierung vileicht einen guetten anfang machen khünnen.',[
('4b',100,2315,'-:14 -:13 | t:4 r:p a:12 c:O t:5 a:27 t:4 i:m o:E n:d | -:& -:M | w:33 e:V g:10 e:2 n:DU | -:100 | d:9 e:V s:q | -:OH | {Bethlen}:BG | a:27 m:Q o:E v:x i:m r:p u:t n:d g:h | -:25 -:14'),
('4c',90,2284,'v:t i:m l:H3 l:CR? e:V i:W c:O h:= t:4 | -:14 | e:V i:m n:DU e:2 n:d | g:10 u:t e:V t:5 e:2 n:d | -:13 | a:12 n:DU f:7 a:27 n:d g:10 | -:M | m:Q a:12 c:O h:+ e:2 n:d | -:& | k:C o:E n:d n:d e:2 n:DU')],
'Die Chiffre hat „amovirung“ (Lx = u/v), nicht „amonierung“. „villeicht“ mit zwei l, das zweite l-Zeichen beginnt mit einem schrägen Strich und ähnelt dadurch einer 5. „gueten“ mit einem t. In „machen“ steht für h deutlich ein Kreuz [KREUZ] (sonst b), wohl verschriebenes [TAU]. „konnen“ mit o-Zeichen, ohne h.')
st('16','schreibens vom Bonacina ,',[
('4d',1795,2490,'-:M -:13 | s:q c:O h:= r:p e:V i:m b:30 e:2 n:DU s:q | -:13'),
('4e',120,950,'v:t o:E m:DO | -:OH | b:30? o:E n:DU a:12 c:O i:W n:DU a:27 | -:13')],
'In „Bonacina“ ist die 0 von 30 überschrieben.')
st('17','nach Venedig',[
('4f',1895,2480,'n:DU a:12 c:45 h:T | -:14 | v:t e:V n:DU e:2 /'),
('4g',110,345,'d:9 i:m g:h | -:25')],'')
st('18','bey den Türckhen ohne geldt auf der handt ein wenigsten nichts außzurichten,',[
('4h',1365,2450,'-:25 | b:30 e:V y:Y? | d:9 e:V n:DU | t:4 u:x r:p k:C e:2 n:d | -:14 | o:E h:= n:d e:V | -:13'),
('4i',130,2550,'g:h e:V l:H3 t:4 | -:100 | a:12 u:x f:7 | d:9 e:2 r:n | h:T a:12 n:d d:50 | -:M | i:m m:Q | w:33 e:V n:d i:m g:10 s:q t:5 e:2 n:d | n:dT i:m c:O h:= t:4 s:f | a:12 u:t s:q z:Z u:x r:n i:m c:O h:= t:5 e:V n:DU | -:25')],
'„Türken“ ohne ch; „gelt“ ohne d; „hand“ ohne t. „im wenigsten“ (Lm [QUAD]) statt „ein wenigsten“. „auszurichten“ mit einem s. Das y-Zeichen in „bey“ ist dunkel über ein anderes, kreisförmiges Zeichen gesetzt.')
st('19','das ich dem obristen visier , auch des visiers zu Ofen agenten alhie ein zimbliches geldt present in die handt stekhe, will ich anderst baldt undt woll abgeferttigt werden, anderer täglichen present und außgaben darvon',[
('4j',1180,2525,'d:9 a:27 s:q | -:& -:M | i:m c:45 h:= | d:9 e:2 m:Q | {obristen_visier}:ST | -:25 | a:27 u:x c:O h:= | d:9 e:V s:q | -:14'),
('4k',110,2564,'v:t i:m s:f i:W r:p s:q | -:13 | {zu}:VK? | o:E f:7 e:V n:DU | -:M -:OH | a:27 g:h e:V n:DU t:4 e:2 n:DU | -:25 -:13 | a:27 l:H3 h:= i:m e:V | -:& | e:V i:m n:d | z:Z i:m m:Q b:30 l:CR i:W c:O h:= e:2 s:q | -:M'),
('4l',140,2564,'g:h e:V l:CR t:4 | p:PI r:n e:V s:q e:2 n:DU t:5 | i:m n:d | d:9 i:W e:V | h:= a:12 n:d d:9 | -:14 | s:q t:4 e:2 k:C h:= e:2 t:5? | -:25 | w:33 i:m l:CR | i:m c:45 h:T | a:12 n:DU d:9 e:2 r:p s:q t:4 | -:M'),
('4m',155,2564,'b:30 a:12 l:H3 d:9 | u:t n:DU d:50 | w:33 o:E l:CR | -:14 | a:27 b:+ g:10 e:V f:7 e:2 r:p t:5 i:m g:h t:4 | -:14 | w:33 e:V r:p d:9 e:2 n:DU | -:100 | a:27 n:d d:9 e:V r:n e:2 r:p | -:14'),
('4n',125,1715,'t:4 a:27 g:h l:CR i:m c:O h:= e:2 n:DU | p:PI r:n e:V s:q e:V n:DU t:5 | -:& | u:x n:DU d:9 | a:27? u:t s:f g:10 a:12 b:30 e:2 n:d')],
'Wortzeichen [STERN] = „obristen Visier“. Zwischen Blender 13 und „Ofen“ ein großes V mit kleinem Kreis darüber [V_KREIS]; darüber die Auflösung „zu“, einziger Beleg, Wert „zu“ daher nur aus der Stellung erschlossen. „visirs“ ohne e; „gelt“, „hand“, „bald“, „und“, „wil“, „wol“ kürzer als die Edition; „abgefertigt“ mit einem t. „stekhet“: am Ende 2 5 und danach 25; gelesen als e, t und Blender, möglich wäre auch zweimal Blender 25 („stekh“); die Auflösung endet im Bild auf -et. „darvon“ steht unverschlüsselt. Die 2 in „ausgaben“ (27) ist verunglückt. ß in „außgaben“ nur ein s-Zeichen (Lf).')
st('20','außer bemelten succurs',[
('4o',1005,2430,'a:12 u:x s:q s:f e:2 r:n | -:14 | b:30 e:V m:Q e:2 l:H3 t:5 e:V n:DU | -:25 | s:f o:E c:O c:O o:E r:p s:q | -:100')],
'Die Chiffre hat „soccors“ mit o-Zeichen (ital. soccorso), die Auflösung und die Edition „succurs“.')
st('21','obbesagten succurs bedürfftig,',[
('5a',185,1990,'-:& -:M | o:E b:+ b:30 e:V s:q a:12 g:h t:4 e:2 n:DU | -:13 | s:q o:E c:O c:O o:E r:p s:f | -:14 | b:+ e:V d:9 u:x r:n f:7 f:OP t:4 i:m g:10 | -:25')],
'Wieder „soccors“ mit o-Zeichen statt „succurs“.')
st('22','allein wenig',[
('5b',837,1670,'-:100 | a:12 l:H3 l:CR a:27 i:m n:d | w:33 e:V n:DU i:m g:h')],
'„allain“ statt „allein“.')
st('23','gar nichts richten,',[
('5b',1810,2515,'g:10 a:27 r:p | -:& | n:DU i:W c:O h:= t:4 s:q | -:100'),
('5c',205,610,'r:n i:m c:45 h:T t:4 e:V n:d')],'')
st('24','baldt in mangl gerathen werde.',[
('5c',835,2574,'-:M | b:30 a:27 l:H3 d:9 | i:W n:DU | m:Q a:12 n:d g:10 e:2 l:CR | -:13 | g:10 e:2 r:p a:12 t:5 h:= e:V n:DU | w:33 e:V r:p d:50 e:V | -:25')],
'„bald“ ohne t; „mangel“ mit e.')
Z=[('Z1','wexl brieff',[('4a2',1660,2460,'w:33 e:V x:II l:CR | b:30 r:p i:W e:V f:7 f:OP | -:25')],
'ZUSATZ, nicht in der Liste der Stellen 1 bis 24: auf facs_4 oben, nach „da mir der“; mit Auflösung „wexl brieff“ über der Zeile, in der Edition als Klartext gesetzt. Nicht in schluessel_A.tsv gezählt.')]
def build():
    o=['# Abschrift A, Brief vom 12.12.1623. Koordinaten: Pixel in bilder/16231212_f<seite>.jpg. Eine bbox-Zeile je Chiffrezeile; Wörter können über den Zeilenwechsel laufen.','']
    for nr,klar,zz,no in S+Z:
        ch=[];bbs=[];pg=[]
        for ln,xa,xb,t in zz:
            p,b=bbox(ln,xa,xb); pg.append(p); bbs.append((p,b))
            c=conv(t)
            if ch and ch[-1]!='/': ch.append('|')
            ch+=c
        for i,(p,b) in enumerate(bbs): o.append(f'# 1212/{nr} seite=facs_{p} bbox='+','.join(map(str,b)))
        o+=['KLAR: '+klar,'CHIF: '+' '.join(c for c in ch if c!='/'),'NOTIZ: '+(no or '-'),'']
    return '\n'.join(o)
if __name__=='__main__':
    open('daten/abschrift_1212_A.txt','w').write(build())
