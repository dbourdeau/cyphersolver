# lecture allemande 135-166 : pages sans chiffre jointes depuis la transcription reglee (marges apres la page) ; passages chiffres ecrits a la main d'apres le decodage
import re
P={}
for l in open('fige/24apr1726-135.txt',encoding='utf-8'):
    m=re.match(r'^(\d{3}[LR])\.(\w+): ?(.*)$',l.rstrip('\n'))
    if m: P.setdefault(m[1],{})[m[2]]=m[3]
def net(s):
    s=re.sub(r'\[struck:[^\]]*\]','',s); s=re.sub(r'\[\+([^\]]*)\]',r'\1',s); s=s.replace('[margin]','(*)')
    s=s.replace('dß','daß').replace('wß','was').replace('ÿ','y').replace('ß','ss')
    s=re.sub(r'\{([^}]*)\}',r'\1',s); s=re.sub(r'([\w]+)\?',r'[?\1]',s); s=s.replace('...','[...]')
    return re.sub(r'\s+',' ',s).strip()
def joint(L):
    o=''
    for s in map(net,L):
        if not s: continue
        if re.search(r'\w[-="]$',o): o=re.sub(r'[-="]$','',o)+s
        else: o+=(' ' if o else '')+s
    return o
def page(p,a=None,b=None):
    d=P[p]; t=[(int(k),v) for k,v in d.items() if k.isdigit()]
    s=joint([v for k,v in t if (a is None or k>=a) and (b is None or k<=b)])
    m=joint([v for k,v in d.items() if k[0]=='m' and k!='m0'])
    return s,m
lab=lambda p:f"[{int(p[:3])} {'left' if p[3]=='L' else 'right'}]"
H={}
H['140R']="""zwar als ein Kayl. Minister: sondern allein aus sich selbsten, wie bereits vorleiffig ghist berichtet, subridendo vermeldet, das man bey dermahliger vermehrung der trouppen alle drey Monath zu derer Musterung einen Comissarium in Bayrn abzuordnen hette.

Negst disem haben Sye Ihro drl. gegen mir angeführet, das (bey denen abgeleibten Churfl. drl. H. A. **der Saint-Saphorin** geraume Zeit **zu münchen** sich befund[en]:) nach denen nachrichten aus Engeland Selbigem Parlament"""
H['141L']="""beygebracht worden seye, dass nun **frankreich** vnd **Engelland von Eur Churf. Drl.** bereits souil, als versicheret; wo dann Sye Ihro drl. weithers meldeten, dass man alhier auch etwas wisse; mit dem hiesig: **{französisch}** **und engl[isch]en minister {ich}** auch tractieret habe.

Wie nun ich niemahl gezweiflet: vnd Eur churfl. drl. vorleiffig vnthgst berichtet, dass **die mit** ersagten **ministers von mir** vorgehabte **negotiation nit verborgen**"""
H['141R']="""bleiben könne: vnd ich erachtet, dass hierübert gleichwohl etwas vorgestöllet werdten solte; vnd es nit gänzlich zu dissimulieren seye; so habe anfenglich gegen Ihnen Ihro drl. vermeldet, dass bey sogedachten **ministers in uisiten** vnd **bei dem essen** ich mich: vnd **dieselbige** zu tisch **bei mir**, wie es vnter den frembden Ministris pflege beobachtet zu werdten, sich **befunden**, wo dann auch die reden von"""
H['151L']=page('151L',1,18)[0]+""" **beder negotiationen** halber über dass bereits vorleuffig:"""
H['155L']="""werdte; weilen aber dero geweste Agent [?Jereum] sich nit alhier befindet; so seind auch die acta solchen process dermahl nit zu handen zubringen: und wird Er solche vermuethlich, ehe: und beuor Ihme sein ruckhstendiger sold entrichtet, schwerlich abfolgen lassen wollen.

Was sonsten das alhiesig: Kayl. Conferentz: Ministerium bey obgedachten bedingnuspuncten dem ansehen nach angenem befunden, dörffte wohl in zweyen Umbständten bestehen; als nemlich, das hierbey Eur churfl. drtl. wegen **eines heurat** zwischen **bayern**"""
H['155R']="""und **I.K.M. eltisten {frau} tochter keine anwerbung** gethan: immassen, weilen dissfalls bereits auf **spanien**: und **lothringen** ein antrag: od. wohl gahr ein engagement, ob zwar dises **der Sinzendorff** gdist bewuster massen nit gestendig sein will, ob handen sein solle; so wurdte **I.K.M.** schwer gefallen sein, sich hierübert aigentlich zuerklären: mag auch dises wohl die Ursach gewesen sein, das oberwehnter Graf von Sünzendorf gleich bey anfangs [?vorgedachter]"""
H['156L']="""negotiation gegen mir zum zweyten mahl, bereits [...] berichter massen, vermeldet, das man über angeführte bedingnuspuncten schon reden könne.

Der Zweite: sogedachte Umbstandt aber dörffte in deme bestehen, das, weilen Eur churfl. drl. auch absonderlich in die stipulanda gebracht, das Ihro Kayl. Mtl. wegen dess Sachsen Lauenburgl. process die Justiz gegen Chur Braunschweig ohne weithere absicht angedeuen lassen wolten, hierdurch der alhiesige Hof souil mehrers sich gesicheret achten wirdt, das **Eur Churf. Drl. mit Engelland**: und folglich **hannover keine bindnus zu** machen gedenkhen."""
o=[]
for p in P:
    if p=='164L': continue
    if p in H: o.append(lab(p)+' '+H[p]); continue
    s,m=page(p); o.append(lab(p)+' '+s+(f' (margin: {m})' if m else ''))
t='''# Report of Mörmann to the Elector Karl Albrecht, Vienna, 24 April 1726, second page of sheet 41 to the end, with a postscript of the same day (BayHStA, Gesandtschaft Wien 159, images 135 left-166 left)

**Bold** = in cipher. {word} = probable: it needs a value given from the context (grade D). [word] = supplied or corrected, not what the numbers give. [?word] = doubtful in the clear text; [...] = not legible. Spelling as in the draft; joined words are ours. Cancelled words are left out. On the pages with cipher (140 right, 141, 151 left, 155, 156 left) the marginal additions are put in their place; on the others they follow the page, (*) marking the sign in the text. The text follows on from image 134 right. The report closes on image 163 right, "Wormit p. Wien den 24. April 1726", between cancelled lines; the postscript is on images 164 right-166 left. 164 left is blank.

'''+'\n\n'.join(o)+'\n'
open('lecture/24apr1726-135.md','w',encoding='utf-8').write(t)
open('lecture/25apr1726.md','w',encoding='utf-8').write('''# Postscript of Mörmann to the Elector Karl Albrecht, Vienna, 25 April 1726 (BayHStA, Gesandtschaft Wien 159, images 166 right-167 right)

**Bold** = in cipher. {word} = probable: it needs a value given from the context (grade D). [word] = supplied or corrected, not what the numbers give. [?word] = doubtful in the clear text; [...] = not legible. Spelling as in the draft; punctuation and joined words are ours. Cancelled words are left out.

[166 right] P. S. Auch p. Vnter andern Discursen, welche verwichen mit **dem Saint-Saphorin** ich gehabt, hat derselbe gegen mir auch ein: und andermahl vermeldet, wie dass die abgeleibte Churl. drl. H. A. Ihme auch unter andern zuuernemmen geben, dass Selbe eine absonderliche: und best aussgeführte praetension **auf oesterreich** zu stöllen haben: und ob zwar wohl bekant, dass wann auch **auf bayern** mit **der kaiserlichen wirde** angetragen werdten wolte, [?selber] doch solche auss abgang **der** [167 left] **mitl nit** annemmen könte, wan aber **I.K.M. ohne printzen sterben** solten: und hernach **bayern von oesterreich** sich bemächtigen könte; so were sodan **bayern** in dem standt, besagt **kaiserliche wirde anzunemmen**; ob nun zwar nit zu zweifflen, dass Eur Churfl. drl. hieruon bereits ohne dass gdist informiert sein werdten; so habe doch nit ermanglen wollen, Eur Churl. drl. solches vnthgst zuberichten.

Nun ist [?zuleintzhen], dass von all: derley sachen [?obgedachter] **Saint-Saphorin** gegen **die** [167 right] **kaiserliche minister**: und die einige, so mit disem **sie minister** reden lassen, **nichts milde**; als anheut Ihne bey dem Venetianisch Pottschaffter ich angetroffen, hat Er sich gleich an mich addressirt; deme auch alle höfflichkeit, umb zu keinen verdruss: und andern, so diser verursachen könte, anlass zugeben, bezeiget. Wienn den 25 April 1726.
''')
