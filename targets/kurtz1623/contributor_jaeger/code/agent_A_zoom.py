# Detailtafeln: je Kachel 390x~150 px, 4fach
import sys
from PIL import Image, ImageDraw
def sheet(name,items,w=390,h=130,s=4):
    out=Image.new('RGB',(w*s,len(items)*(h*s//1+6)),(255,0,0)); d=ImageDraw.Draw(out)
    for i,(p,x,y,lab) in enumerate(items):
        im=Image.open(f'bilder/16231212_f{p}.jpg').convert('RGB')
        x=max(0,x); 
        c=im.crop((x,y,x+w,y+h)).resize((w*s,h*s),Image.LANCZOS); out.paste(c,(0,i*(h*s+6))); d.text((5,i*(h*s+6)+3),f'{lab} p{p} x={x} y={y}',fill=(220,0,0))
    assert max(out.size)<=1600,out.size
    out.save(f'crops/A/Z{name}.jpg',quality=92)
sheet('a',[(1,2000,2240,'wolten-Klecks'),(2,2130,1250,'nit+Klecks'),(2,2150,1500,'edition Rand')])
sheet('b',[(2,1660,1770,'chiausen'),(2,2150,1860,'guetter Rand'),(2,2150,2015,'visirs Rand')])
sheet('c',[(2,2150,2970,'jarlich 0'),(3,190,460,'von vor e.May.'),(3,1650,520,'worden')])
sheet('d',[(3,400,1440,'schoenen'),(3,600,1640,'demnach'),(3,600,2065,'gottes')])
sheet('e',[(3,1760,2130,'fall'),(3,920,2240,'sicher'),(3,2180,2850,'Bonacina Ende')])
sheet('f',[(4,200,790,'villeicht'),(4,1650,1050-310,'machen'),(4,350,2200,'zu V')])
sheet('g',[(4,2170,2320,'anderst Rand'),(4,1300,2320,'stekhet'),(4,2170,2100,'des 14 Rand')])
sheet('h',[(3,2180,1400,'entzwischen Rand'),(3,2180,1930,'mit Rand'),(3,2180,2210,'haben Rand')])
sheet('i',[(3,2180,2330,'vorzu Rand'),(4,2170,1370,'ausz. Rand'),(2,2150,1280,'x')])
sheet('j',[(4,1640,700,'machen'),(3,700,2060,'gottes'),(5,2184,1070,'werde Rand')])
sheet('k',[(4,2174,2190,'ueber anderst'),(4,2174,2300,'anderst Rand'),(2,2149,3110,'geldt Rand')])
sheet('l',[(5,1600,830,'beduerfftig Ende'),(3,1500,1320,'friden'),(4,1780,2070,'obristen visier')])
sheet('m',[(2,420,1740,'e.May.'),(2,2149,1750,'wenig Rand'),(2,60,1750,'ben an')])
sheet('n',[(2,1200,1610,'6 Anfang'),(4,1330,1290,'18 Anfang'),(4,130,1450,'geldt')])
sheet('o',[(3,480,480,'3a SCHLEIFE'),(3,1440,540,'tentiert'),(3,2180,500,'dan 13')])
