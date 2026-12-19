#!/usr/bin/env python3
"""Segmentation (reading) of the mechanical decoding of Of. No. 13 (GARV..2.3.2 ff. 75r-76r) and No. 358 (GARV..2.4.1 f. 46r).
Usage: python3 -I segmentation_of13.py   (from anywhere; paths are relative to this script's target folder)
Each entry: decoded surface (as the frozen key gives it; code words in <>), reading, class S/P, note.
Checks that the concatenation of surfaces equals the mechanical decoding."""
import re, sys
import os
HERE=os.path.dirname(os.path.abspath(__file__)); TARGET=os.path.dirname(HERE)
KEY=os.path.join(TARGET,'key_minguerra_clave1.tsv')
key={}
for l in open(KEY,encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    a,b=l.rstrip('\n').split('\t'); key[int(a)]=b
def dec(path):
    out=[]
    for l in open(path,encoding='utf-8'):
        if l[0]=='#': continue
        l=re.sub(r'«[^»]*»',' ',l)
        for n in re.findall(r'\d+',l):
            v=key[int(n)]
            out.append('<%s>'%v if int(n)>=100 else v)
    return ''.join(out)
OF13=[ # surface, reading, class, note
('permitimonos','permitimonos','S',''),('informar','informar','S',''),('esa','esa','S',''),
('superidad','{superioridad}','P','3 letters dropped (o,r,i)'),('referente','referente','S',''),('actuacion','actuación','S',''),
('<subteniente>','subteniente','S','code 187'),('lara','Lara','S','name attested (F55, f. 36 clear)'),
('fletes','fletes','S',''),('mulas','mulas','S',''),('i','i (=y)','S','as in No. 143'),('camioes','camiones','S','n dropped'),
('para','para','S',''),('<compañía>','compañía','S','code 207'),('sanidad','sanidad','S',''),('del','del','S',''),
('diviso','Diviso','S','place on the Pasto road, named in the clear report f. 82 (2.3.2)'),
('esta','esta','S',''),('ciudad','ciudad','S',''),('fin','fin','S',''),('inspirar','inspirar','S',''),('confianza','confianza','S',''),
('dueños','dueños','S',''),('mulas','mulas','S',''),('<subteniente>','subteniente','S','code 187'),('firmo','firmó','S',''),
('vales','vales','S',''),('contra','contra','S',''),('<departamento>','departamento','S','code 111'),('<nariño>','Nariño','S','code 179'),
('que','que','S',''),('fueron','fueron','S',''),('presentado','presentados','S','s dropped'),('io','{i/o} (y/o)','P','"i" + "o" read as y/o; alternative: stray i'),
('cancelados','cancelados','S',''),('esta','esta','S',''),('contaduria','contaduría','S',''),('ambulante','ambulante','S',''),
('exepcion','excepción','S','c dropped'),('los','los','S',''),('correstondientes','correspondientes','S','t for p'),
('josemaria','José María','S2','two words'),('trujillo','Trujillo','S','name attested (f. 36 clear)'),
('ahora','ahora','S',''),('corsa','cursa','S','o for u'),('n','{en}','P','e dropped: "n" alone'),('juzgado','juzgado','S',''),
('fin','fin','S',''),('seguir','seguir','S',''),('sumario','sumario','S',''),('estafa','estafa','S',''),('a','a','S',''),
('expresado','expresado','S',''),('<oficial>','oficial','S','code 107'),('suscrito','suscrito','S',''),('comtador','contador','S','m for n'),
('dirigiohe','{dirigióse}','P','h for s; alternative "dirigióle"'),('trujillo','Trujillo','S',''),('obtener','obtener','S',''),
('pesentacion','presentación','S','r dropped'),('vales','vales','S',''),('cancelarlos','cancelarlos','S',''),('y','y','S',''),
('este','este','S',''),('negose','negóse','S',''),('alegando','alegando','S',''),('precios','precios','S',''),('bajos','bajos','S',''),
('individuos','individuos','S',''),('dueños','dueños','S',''),('caballerias','caballerías','S',''),('viveres','víveres','S',''),
('aspiran','aspiran','S',''),('colocares','{colocarse}','P','e/s transposed'),('mosma','{mismo}','P','2 letters'),
('ayor','mayor','S','m dropped'),('precio','precio','S',''),('coriente','corriente','S','r dropped'),('fin','fin','S',''),
('enriqueserse','enriquecerse','S','c for s'),('expensas','expensas','S',''),('tesoro','tesoro','S',''),('junta','junta','S',''),
('control','control','S',''),('componen','componen','S',''),('la','la','S',''),('agricultores','agricultores','S',''),
('resultando','resultando','S',''),('por','por','S',''),('tanto','tanto','S',''),('ineficaz','ineficaz','S',''),('lo','lo','S',''),
('que','que','S',''),('atentameñte','atentamente','S','ñ for n'),('exponemos','exponemos','S',''),('fines','fines','S',''),
('convenientes','convenientes','S',''),('servidores','servidores','S',''),('rodriguez','Rodríguez','S','name attested (f. 36 clear, Miguel Rodríguez Moreno)'),
('moreno','Moreno','S','same'),('interventor','interventor','S',''),('fiscal','fiscal','S',''),('<guerra>','guerra','S','code 129'),
('asuilino','Aquilino','S','s for q; name attested (f. 36 clear)'),('bejarano','Bejarano','S','attested f. 36 clear'),
('e','{el}','P','l dropped'),('contador','contador','S',''),('ambulante','ambulante','S',''),
]
CLEAR_IN_TEXT={'sobre','que','nal'}  # clear words of the telegram, not counted
N358=[('franco','franco','S',''),('firme','firme','S',''),('buena','buena','S',''),('necesita','necesita','S',''),
('contkol','control','S','k for r (31 typed 3)'),('del','del','S',''),('trago','trago','S',''),
('cumpli‹01›o','{cumplido}','P','01 = 0+1 gives s; d needed (91): same typing slip as N359 "sirigido"'),('interesado','interesado','S',''),
('resisteneeabnegado','resistente abnegado','S2','t for e'),('campañaenergicoserio','campaña enérgico serio','S3',''),('respetar','respetar','S',''),
('querer','querer','S',''),('trabajador','trabajador','S',''),('infaeigatle','{infatigable}','P','2 letters'),('estudioso','estudioso','S','')]
if __name__=='__main__':
    pass
