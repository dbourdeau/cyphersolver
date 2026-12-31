"""Rough spelling-to-sound rules for French: writes a corpus with one letter per sound (26 sounds)."""
import re,sys,pathlib,unicodedata
H=pathlib.Path(__file__).resolve().parent.parent
S=['a','an','é','in','i','o','on','u','un','eu','ou','p','k','g','d','t','m','v','j','ch','r','l','n','b','s','z']
L={s:chr(97+i) for i,s in enumerate(S)}
W={'et':'é','est':'é','es':'é','les':'l é','des':'d é','mes':'m é','tes':'t é','ses':'s é','ces':'s é','un':'un','une':'u n','eu':'u','au':'o','aux':'o','y':'i','tous':'t ou','tout':'t ou','plus':'p l u','que':'k','qui':'k i','deux':'d eu','huit':'u i t','monsieur':'m eu s i eu','femme':'f a m','moi':'m ou a','ai':'é','aie':'é','vingt':'v in','je':'j','ne':'n','de':'d','le':'l','me':'m','te':'t','se':'s','ce':'s'}
V='aeiouyàâéèêëîïôöùûüœæ'
R=[('eaux?$','o'),('eau','o'),('aux$','o'),('au','o'),('oin','ou in'),('oy(?=['+V+'])','ou a i'),('oi','ou a'),('œu|oeu','eu'),('eu|eû','eu'),('ou|où|oû','ou'),
('(?:ain|aim|ein|eim)(?!['+V+'nm])','in'),('ien(?!['+V+'nm])','i in'),('(?:in|im|yn|ym)(?!['+V+'nm])','in'),('emment$','a m an'),('(?:an|am|en|em)(?!['+V+'nm])','an'),('(?:on|om)(?!['+V+'nm])','on'),('(?:un|um)(?!['+V+'nm])','un'),
('aient$','é'),('ai|ei|aî','é'),('ay(?=['+V+'])','é i'),('er$|ez$|et$','é'),('ail$','a i'),('eil$','é i'),('aill','a i'),('eill','é i'),('ill','i i'),
('tion','s i on'),('ch','ch'),('ph','f'),('th','t'),('gn','n i'),('gu(?=[eiéèêy])','g'),('ge(?=[aoôâ])','j'),('g(?=[eiéèêy])','j'),('gg?','g'),('qu?','k'),('cc?(?=[eiéèêy])','s'),('ç','s'),('cc?k?','k'),
('(?<=['+V+'])s(?=['+V+'])','z'),('ss?','s'),('x(?=.)','k s'),('ent$',''),('es$|e$',''),
('e(?=[bcdfglmnprstvz]{2})','é'),('[éèêë]','é'),('e(?=[rlctfx]$)','é'),('e',''),('[aàâ]','a'),('[iîïy]','i'),('[oôö]','o'),('[uùûü]','u'),
('bb?','b'),('dd?','d'),('ff?','f'),('jj?','j'),('ll?','l'),('mm?','m'),('nn?','n'),('pp?','p'),('rr?','r'),('tt?','t'),('v','v'),('z','z'),('k','k'),('w','v')]
R=[(re.compile(a),b) for a,b in R]
def word(w):
    if w in W: return W[w].split()
    w=re.sub('(?<=['+V+'bcdfglmnpqrstvz])[tdspxz]+$','',w) if len(w)>2 and not w.endswith(('ez',)) and not re.search('e[st]$|ent$',w) else w
    i=0; out=[]
    while i<len(w):
        for a,b in R:
            m=a.match(w,i)
            if m and m.end()>i: out+=b.split(); i=m.end(); break
        else: i+=1
    return out
if __name__=='__main__':
    o=[]
    for f in sorted((H/'corpus').glob('fr[0-9]*.txt')):
        t=unicodedata.normalize('NFC',f.read_text(encoding='utf8',errors='replace')).lower().replace('’',"'")
        prev=''
        for w in re.findall("[a-zàâçéèêëîïôöùûüœæ]+",t):
            p=[x for x in word(w) if x!='f' ] if 'f' not in word(w) else None   # f has no sign in the notices: drop the word
            if p: o.append(''.join(L[x] for x in p))
    (H/'corpus/phon.sp').write_text(' '.join(o)); (H/'corpus/phon.ns').write_text(''.join(o)); print(len(o),'words')
