"""Prints the README sword table (markdown) from swords.S plus date / find place / holder. Drboglav's dates where W09 gives none."""
from swords import S
M={ # key:(date, find place, holder)
'Fyris 74':('later half 12th c. (W09)','River Fyris, Uppsala, Sweden','Uppsala Univ. Museum UMF/B 74'),
'Karlstad':('12th-13th c. (W09)','Tullholmsviken, Karlstad, Sweden','Värmlands Museum 17001-34945'),
'Berlin W 897':('second half 13th c. (Drboglav); 14th (Wegeli)','Germany','DHM Berlin W 897'),
'Berlin W 879':('second half 13th c. (Drboglav)','not noted','DHM Berlin W 879'),
'Marburg':('not noted','not noted','Marburg'),
'Berlin W 1830':('not noted','not noted','DHM Berlin W 1830'),
'St Omer 568':('mid 13th c. (Drboglav)','St Omer, France','St Omer museum 568'),
'Oldenburg (Altenesch)':('before 1234','Altenesch, Germany','Oldenburg'),
'Witham':('mid to second half 13th c.','River Witham, Lincoln, England','British Museum 1858,1116.5'),
'Alphen':('c. 1200','Alphen, Netherlands','see targets/alphen1200'),
'St Omer 2486':('not dated','St Omer, France','St Omer museum 2486'),
'Gottlieben':('13th c.','Gottlieben, Switzerland','Landesmuseum Zürich 2257'),
'Sakrow-Paretz':('late 13th to first half 14th c.','Sakrow-Paretz canal, Germany','formerly Märkisches Provinzialmuseum Berlin IV 1114'),
'Lauske':('first half 14th c.','Lauske, Germany','formerly Märkisches Provinzialmuseum Berlin IV 1192'),
'Berlin AD 7370':('late 13th to 14th c.','Germany','formerly Zeughaus Berlin AD 7370'),
'Jeetzel':('13th-14th c.','River Jeetzel, Germany','formerly Zeughaus Berlin AB 7373'),
'Stettin':('not noted','Pomerania?','formerly Stettin museum'),
'Rouen':('first half 13th c.','Rouen, France','Rouen museum'),
'Haus Offer':('13th-14th c.','Haus Offer near Münster, Germany','not noted'),
'Helsinki, Weg. 47':('first half 13th c.','Finland','Helsinki'),
'Izyaslavl':('second quarter 13th c.','Izyaslavl, Ukraine','not noted'),
'Kherson':('first half 13th c.','Kherson region, Ukraine','not noted'),
'Finland, D III.11':('first half 13th c.','Finland','not noted'),
'Finland, D VI.9':('late 12th to early 13th c.','Finland','not noted'),
'Passeln, D VI.1':('late 12th to early 13th c.','Passeln, Latvia','not noted'),
'Passeln, D VI.2':('13th c.','Passeln, Latvia','not noted'),
'Lithuania, Utena':('late 12th to early 13th c.','Lithuania','UKM 2812'),
'England, Oakeshott pl.6B':('mid 13th c.','England','not noted'),
'Neubrandenburg':('mid 13th c.','Neubrandenburg area, Germany','not noted'),
'Makaretska Dacha':('mid 13th c.','Makaretska dacha, Chernihiv region, Ukraine','not noted'),
'Lithuania, D VIII.3':('late 12th to early 13th c.','Lithuania','not noted'),
'France, Gay':('c. 1230','France?','not noted'),
'Post 1918 fig.4':('second half 13th c.','West Germany','not noted'),
'Riga V8433':('second half 13th to early 14th c.','Latvia','Riga, LVM V8433:1'),
'Poland, Glosek 60':('second half 13th to early 14th c.','Poland','Głosek no. 60'),
'Latvia, D VIII.11':('second half 13th to early 14th c.','Latvia','not noted'),
'GDR, G.-K. 10':('late 13th to first half 14th c.','East Germany','Głosek-Kajzer no. 10'),
'GDR, G.-K. 9':('late 13th to first half 14th c.','East Germany','Głosek-Kajzer no. 9'),
'GDR, G.-K. 19':('late 13th to first half 14th c.','East Germany','Głosek-Kajzer no. 19'),
'Passeln, D IX.8':('late 13th to first half 14th c.','Passeln, Latvia','not noted'),
'Near Leszno, G.-K. 11':('last quarter 13th c.','near Leszno, Poland','Głosek-Kajzer no. 11'),
'Latvia, D IX.13':('late 13th to first half 14th c.','Latvia','lost in restoration'),
'Latvia, D II.19':('not noted','Latvia','Riga, LVM 1788'),
'Pernik':('12th c. (type)','Pernik, Bulgaria','see note'),
}
P={'Berlin W 897':'Erben 1918: HENRICVS DVX; W09: German EHR/NEHR + SDX','Berlin W 879':'W09: EHR/NEHR + SDX','Marburg':'W09: EHR/NEHR + SDX',
'Fyris 74':'W09: SCS, SDX, rest open','Karlstad':'W09, tentatively: German EHRT IS SDX C NERT IS SDX, "venerate Jesus ... protect Jesus"; also weighed ERICVS DVX and left it','Berlin W 1830':'W09: SCS, MTINIVS (Martinius)?','Oldenburg (Altenesch)':'Rütning (local reading); not accepted',
'Witham':'many online, none accepted','Pernik':'Mihailov 1985, IH(ESVS) formulas; Dentschewa 2005, Lombardic; disputed','Rouen':'Drboglav 1984 only; PATER stands in it'}
def main():
    assert set(M)==set(S),set(M)^set(S)
    print('| Blade | Letters (side 1 / side 2) | No. | Date | Find place | Holder | Source | Readings proposed |\n|---|---|---|---|---|---|---|---|')
    for k,(s,src) in S.items():
        d,p,h=M[k]; print('| %s | `%s` | %d | %s | %s | %s | %s | %s |'%(k,s.replace('/',' / '),len(s.replace('/','')),d,p,h,src,P.get(k,'Drboglav 1984 only')))
main()
