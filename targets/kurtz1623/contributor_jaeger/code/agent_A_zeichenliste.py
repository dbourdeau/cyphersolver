# schreibt daten/zeichenliste.md und crops/A/zeichentafel.jpg
from PIL import Image,ImageDraw
Z=[('Ziffern',[
('2',1,340,2173,'Ziffer 2 mit geradem, langem Fußstrich, allein stehend.','Nicht mit 25/27 verwechseln: dort folgt 5 oder 7 dicht dahinter. „2 7“ (e f) und „27“ (a) trennt nur Abstand und Sinn.'),
('4',1,426,2185,'Ziffer 4, geschlossen, mit langem Abstrich, der oft nach rechts ausschwingt.','In 14 und 45 Bestandteil eines zweiziffrigen Zeichens.'),
('5',1,1506,2060,'Ziffer 5 mit nach rechts gezogener Fahne, unten oft Tintenpunkt.','Allein t; mit 0 dahinter 50; nach 2 bzw. 4 gehört sie zu 25/45.'),
('7',1,969,2380,'Ziffer 7 mit gewelltem Kopfstrich, Abstrich nach links.','Nach 2 dicht angeschlossen = 27.'),
('9',1,1936,2055,'Rundes, geschlossenes Köpfchen, Abstrich biegt in weitem Bogen nach links, oft mit Punkt endend.','Gegen `Lq`: dort schmales, spitzes Köpfchen und gerader schräger Abstrich mit Haarstrich zurück nach oben. Wichtigste Verwechslungsgefahr der Chiffre (d gegen s).'),
('10',1,876,2380,'1 und 0 eng verbunden.','Gegen 100: nur ein Ring. Gegen 1 + [KREIS]: kommt nicht vor.'),
('12',1,1627,2060,'1 und 2 eng, die 2 meist mit Anstrich aus der 1.',''),
('13',1,794,2380,'1 und 3 eng verbunden, 3 oft mit Punkt am Fuß.','Gegen 33: erste Ziffer ist ein glatter Strich.'),
('14',2,2034,1288,'1 und 4 eng verbunden.','Am Zeilenende gelegentlich mit Schnörkel.'),
('25',1,899,2173,'2 und 5 eng, 5 mit Fahne.','Gegen „2 5“ (e t): nur Abstand und Sinn; Zweifelsfall in Stelle 19 („stekhet“).'),
('27',1,2013,2050,'2 und 7 eng verbunden.','Siehe 2.'),
('30',2,201,1441,'3 und 0.','Gegen 33 und 50 eindeutig.'),
('33',1,1563,2060,'Zwei gleich große 3 dicht nebeneinander.',''),
('45',2,692,1564,'4 und 5 eng.','„4 5“ als t t kommt nicht vor.'),
('50',1,691,2279,'5 und 0, die Fahne der 5 berührt die 0.',''),
('100',1,1517,2284,'1 und zwei Ringe, gelegentlich ligiert.','An der Blattkante kann der zweite Ring fehlen.')]),
('Buchstabenformen',[
('Lc',2,301,1316,'Großes, nach rechts offenes C.','Gegen [C_REV]: dort Öffnung links.'),
('Lf',1,2268,2042,'Langes f/ſ mit kräftigem Querstrich auf Mittelhöhe und Unterlänge nach links.','Gegen `Lt` und [KREUZ]: lange Ober- und Unterlänge.'),
('Lh',1,535,2375,'h mit langer, nach rechts gebogener Oberlänge.','Gegen `Ln`: Oberlänge.'),
('Lm',1,750,2279,'Kleines m, drei Bögen.','Gegen `Ln`: ein Bogen mehr. Gegen [MM]: dort zwei kleine m übereinander.'),
('Ln',1,1594,2284,'Kleines n, zwei Schäfte.','Siehe `Lm`, `Lh`.'),
('Lp',1,2081,2047,'p mit kleiner Schlinge und langer schräger Unterlänge, dazu Haarstrich zurück nach oben rechts.','Gegen `Lx`: dort keine lange Unterlänge, dafür Punkt links unten.'),
('Lq',1,803,2277,'q-/g-Form mit schmalem, spitzem Köpfchen; gerader schräger Abstrich, Haarstrich zurück nach oben.','Siehe 9. Gegen [VENUS]: kein Querstrich in der Unterlänge.'),
('Lt',2,1240,1536,'Kleines t mit Querstrich und deutlichem Fußhaken nach rechts.','Gegen [KREUZ]: dort gerader Schaft ohne Fußhaken. Gegen [TAU]: dort liegt der Balken obenauf.'),
('Lx',1,2222,2046,'x/χ mit Tintenpunkt am linken unteren Ende.','Siehe `Lp`.')]),
('Sonderzeichen mit Buchstabenwert',[
('[VENUS]',1,572,2193,'Venuszeichen: spitzes Oval mit Stiel und Querstrich darunter.','Siehe `Lq`, [D]. Der Querstrich kann doppelt gesetzt sein (2 Belege: Stelle 6 „einem“, Stelle 18 „bey“).'),
('[D]',1,390,2165,'d-förmig: Oval mit geradem, nach oben rechts stehendem Schaft (δ/♁-artig) ohne Pfeil.','Gegen [MARS]: keine Pfeilspitze. Gegen [KREIS]: Schaft. Wird der Schaft von der Auflösung überdeckt, ist er leicht zu übersehen.'),
('[D_T]',3,545,592,'Wie [D], aber der Schaft endet oben in einem Querbalken (T).','Gleicher Wert wie [D]; vermutlich nur Schmuckform, überwiegend am Wortende. Gegen [MARS]: Balken statt Pfeilspitze.'),
('[DREI_U]',1,801,2173,'Kleines Dreieck, Spitze unten.','Gegen [DREI_O]: Ausrichtung.'),
('[DREI_O]',1,912,2272,'Kleines Dreieck, Spitze oben, rechte Seite steil, Fuß rechts überstehend.','Gegen [DREI_GROSS]: nur normale Zeilenhöhe.'),
('[QUAD]',1,997,2175,'Quadrat/Rechteck.',''),
('[KREIS]',1,1086,2175,'Leeres, schräges Oval.','Gegen [KREIS_PKT]: kein Punkt/Strich innen.'),
('[KREIS_PKT]',2,1404,1299,'Oval mit Punkt oder kurzem Strich innen.','Siehe [KREIS].'),
('[E_REV]',1,1159,2277,'Gespiegeltes C mit zusätzlichem inneren Bogen, wie ein doppellinig gezogenes „ɔ“.','Gegen [C_REV]: innerer Bogen vorhanden, dadurch „gefüllter“ Kopf.'),
('[C_REV]',2,1863,1279,'Einfaches, nach links offenes C (ɔ), Tintenpunkt am Fuß.','Siehe [E_REV], `Lc`, [BOGEN].'),
('[GATTER2]',2,1890,1164,'Zwei senkrechte Striche mit einem Querbalken.','Gegen [GATTER3]: Zahl der Striche. Gegen [O_GATTER]/[GATTER_O]: kein Ring.'),
('[GATTER3]',2,1804,1279,'Drei senkrechte Striche mit einem Querbalken.','Siehe [GATTER2].'),
('[GLEICH]',1,656,2169,'Zwei waagrechte Balken.',''),
('[TAU]',1,1147,2175,'Großes T, Balken liegt oben auf.','Gegen [KREUZ]: kein Schaft über dem Balken.'),
('[OMEGA]',2,578,1441,'Ω-artiger Bogen auf waagrechter Linie, oft weit nach links und rechts ausgezogen.',''),
('[KREUZ]',2,876,1428,'Gerades Kreuz, Schaft oben und unten ohne Haken.','Gegen `Lt`: kein Fußhaken. Zwei abweichende Belege (u in „chiausen“, h in „machen“) sind wohl Verschreibungen für `Lt` und [TAU].'),
('[GEMINI]',2,2052,1526,'Zwei senkrechte Striche zwischen oberem und unterem Balken (Ⅱ, Zwillingszeichen).','Gegen [GATTER2]: zwei Balken.'),
('[PI]',2,151,2060,'Großes Π, rechter Schaft mit waagrechtem Fuß nach rechts.',''),
('[MM]',2,879,2187,'Zwei kleine m übereinander.','Siehe `Lm`.'),
('[OXO]',2,1651,1673,'Zwei kleine Ringe, waagrecht verbunden, in der Mitte ein senkrechter Strich (o+o).','Gegen [KREUZ]: Ringe an beiden Enden.'),
('[BOGEN]',2,956,1803,'Nach unten offener Bogen, links eingerollt (⌒).','Gegen [C_REV]: Öffnung unten, kein Punkt am Fuß.')]),
('Wortzeichen',[
('[ZWINGE]',2,537,1812,'Große, zweimal rechtwinklig gebrochene Linie: links Schaft nach unten, rechts Schaft nach oben, beide mit Querfuß.','Unverwechselbar, überragt die Zeile.'),
('[DREI_GROSS]',3,725,1551,'Großes, gleichseitiges Dreieck, Spitze oben, deutlich über Zeilenhöhe.','Gegen [DREI_O]: rund doppelte Größe, steht allein.'),
('[STERN]',4,1884,2141,'Sechsstrahliger Stern aus drei gekreuzten Balken mit Querstrichen an den Enden.','Einziger Beleg.'),
('[V_KREIS]',4,538,2256,'Großes V, darüber ein kleiner, dunkler Ring.','Einziger Beleg; Wert aus der Stellung erschlossen. Ob der Ring zum Zeichen gehört, ist offen.')]),
('Blender (neben 13, 14, 25, 100)',[
('[SCHLEIFE]',1,1759,2064,'Hohe Schlinge mit Querschlinge, &-artig, Unterlänge nach rechts ausschwingend.',''),
('[MARS]',1,973,2259,'Marszeichen: Oval mit Schaft und Pfeilspitze nach oben.','Siehe [D], [D_T]. Die Pfeilspitze liegt oft weit über der Zeile, zwischen den Wörtern der Auflösung.'),
('[O_GATTER]',1,1850,2047,'Ring, rechts angeschlossen zwei Striche mit Querbalken (O#).','Gegen [GATTER2]: Ring links.'),
('[GATTER_O]',1,2430,2263,'Zwei Striche mit Querbalken, rechts angeschlossen ein Ring (#O).','Spiegelbild von [O_GATTER], nur am Zeilenende belegt; vielleicht dasselbe Zeichen.')])]
tsv={r.split('\t')[0]:r.rstrip('\n').split('\t') for r in open('daten/schluessel_A.tsv')}
o=['# Zeichenliste der Kurtz-Chiffre, Brief vom 12.12.1623 (Abschrift A)','',
'Koordinaten: ungefähre Mitte des Zeichens in Pixeln (x, y) in `bilder/16231212_f<Seite>.jpg`. Werte und Häufigkeiten stammen aus `daten/schluessel_A.tsv` (Stellen 1 bis 24); `-` = Blender. u/ü/v, i/j sowie Umlaut und Grundvokal unterscheidet die Chiffre nicht. Bildtafel aller Beispiele: `crops/A/zeichentafel.jpg`.','']
ids=[]
for t,l in Z:
    o+=['## '+t,'','| ID | Form | Unterscheidung | Beispiel | Wert(e) |','|---|---|---|---|---|']
    for i,p,x,y,f,u in l:
        ids.append((i,p,x,y)); r=tsv[i]
        un=f' (davon {r[3]} unsicher)' if r[3]!='0' else ''
        o.append(f'| `{i}` | {f} | {u or "-"} | facs_{p}, {x}, {y} | {r[1]}{un} |')
    o.append('')
miss=set(tsv)-{i[0] for i in ids}-{'ID','??'}; assert not miss,miss
o+=['## Nicht als Chiffrezeichen gezählt','',
'- `??`: drei Stellen ohne sichere Form (Stelle 2 „wolten“, Stelle 11 „demnach“, Stelle 12 „Gottes“).',
'- p mit Querstrich durch die Unterlänge am Ende der Zeile „Bonacina“ (facs_3, etwa 2340, 2860): vermutlich Klartextkürzung „per“.','']
open('daten/zeichenliste.md','w').write('\n'.join(o))
n=9;c=175;T=Image.new('RGB',(n*c,((len(ids)-1)//n+1)*(c+14)),'white');d=ImageDraw.Draw(T)
for k,(i,p,x,y) in enumerate(ids):
    r=85 if i in('[ZWINGE]','[STERN]','[DREI_GROSS]') else 43
    g=Image.open(f'bilder/16231212_f{p}.jpg').convert('RGB').crop((x-r,y-r,x+r,y+r)).resize((c-4,c-4),Image.LANCZOS)
    X,Y=k%n*c,k//n*(c+14); T.paste(g,(X,Y+14)); d.text((X+3,Y+1),i,fill=(200,0,0))
assert max(T.size)<=1600; T.save('crops/A/zeichentafel.jpg',quality=92); print(len(ids))
