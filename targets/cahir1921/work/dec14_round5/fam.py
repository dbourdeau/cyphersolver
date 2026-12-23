"""Round 5 candidate family for Brig. Tipp: every string within three edits of PAKSTER (streamed, deduplicated by
square), and two-word phrases from a fixed vocabulary (VOCAB, regimental, place, military and officers' surnames)."""
import pf
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def edits1(w):
    out = set()
    for i in range(len(w) + 1):
        for c in A:
            out.add(w[:i] + c + w[i:])
            if i < len(w): out.add(w[:i] + c + w[i+1:])
    for i in range(len(w)):
        out.add(w[:i] + w[i+1:])
        if i < len(w) - 1: out.add(w[:i] + w[i+1] + w[i] + w[i+2:])
    out.discard(''); return out
VOCAB = ['TIPPERARY','TIPP','CAHIR','CLONMEL','KILLENAULE','CASHEL','FETHARD','THURLES','TEMPLEMORE','MULLINAHONE','CARRICK','SUIR',
 'GALTEE','GALTEES','NENAGH','ROSCREA','LIMERICK','WATERFORD','KILKENNY','FERMOY','CORK','CURRAGH','DUBLIN','ENGLAND','IRELAND',
 'BRITAIN','LONDON','ALDERSHOT','SALISBURY','PLYMOUTH','DOVER','HOLYHEAD','KINGSTOWN','OXFORD','OXFORDS','OXFORDSHIRE','BUCKS',
 'LIGHT','INFANTRY','GREEN','HOWARDS','ROYAL','KINGS','OWN','REGIMENT','BRIGADE','DIVISION','BATTALION','COMPANY','SQUADRON',
 'TROOPS','ARMY','FIELD','GENERAL','STAFF','HEADQUARTERS','SIXTH','SIXTEENTH','SECOND','FIRST','THIRD','SOUTHERN','MUNSTER',
 'CASTLE','BARRACKS','CAMP','TRUCE','TREATY','PEACE','WAR','VICTORY','CHRISTMAS','DECEMBER','NOVEMBER','WINTER','SNOW','FROST',
 'HOME','SWEET','GOD','SAVE','KING','QUEEN','EMPIRE','UNION','JACK','LION','ROSE','SHAMROCK','THISTLE','ST','GEORGE','PATRICK',
 'ANDREW','DAVID','MARY','JOHN','PARK','STAR','SUN','MOON','BLUE','RED','WHITE','BLACK','SILVER','GOLD','PACK','PACKS','STER',
 'PAK','PALS','PAL','MASTER','PLASTER','PASTER','PACKSTER','POSTER','PARKS','STREET','SQUARE','SPRING','MARKET','BRIDGE',
 'STRICKLAND','MACREADY','HIGGINSON','CHERRY','KELLY','VANDELEUR','BOYD','JEUDWINE','TUDOR','WILSON','CHURCHILL','GREENWOOD',
 'LLOYD','COLLINS','VALERA','GRIFFITH','BARTON','DUGGAN','CHILDERS','BRUGHA','MULCAHY']
def squares():
    seen = {}
    def add(w):
        sq = pf.square(w)
        if sq not in seen: seen[sq] = w
    add('PAKSTER')
    e1 = edits1('PAKSTER')
    for w in e1: add(w)
    e2 = set()
    for w in e1: e2 |= edits1(w)
    for w in e2: add(w)
    for w in e2:
        for v in edits1(w): add(v)
    for a in VOCAB:
        add(a)
        for b in VOCAB: add(a + b)
    return seen
