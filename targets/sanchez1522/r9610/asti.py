"""Local readings in the petition and the news from Ast. No global substitutions."""
from pathlib import Path
import re
import sys
from savoy import BASE, HERE, LOT2, letters, matches, rows

EDITS = {
    "65r.07": ("<psvxacion> de <dvaiade>", "<psvxacion> de {guiage†}"),
    "65r.08": ("<asordvr> lo", "{atorgar†} lo"),
    "65r.11": ("enbian <zin>", "{enbian†} {artilleria†}"),
    "65v.26": ("<escvran>", "{escusan†}"),
    "66r.01": ("<nid> <pre> esto{s} <nsdr>es", "{ve†}. {Pregunteles†}"),
    "66r.10": ("<verniaa>", "{vernia} {a}"),
    "66r.11": ("<dvdaten> en el{los}", "{dudasen†} en {ello†}"),
    "66r.12": ("<dud> personalmente {y} que en <ass>-", "{viene†} personalmente {y} que en {Ast†}"),
    "66r.13": ("infantes <nuissa> <zin> ... en <sidn>-",
               "infantes {y} {mucha} {artilleria†}. {Entien-}"),
    "66r.14": ("do de muy cierto que la <vrreca> con <inca> {mucho} que <rer> venir",
               "do de muy cierto que {Lautrec†} <n xa ai & z n> {mucho} {querer} venir"),
    "66r.25": ("<nid> <z>es", "{vezes†}"),
    "66v.24": ("<asordan>", "{atorgan†}."),
    "67r.05": ("Dixeres me a <a> ten", "{Dixeles†} me <n a> {sen†}"),
    "67r.07": ("de la <snneroasr> me", "de {las} {nuevas†} {y} me"),
    "67r.08": ("<rdra> con esta <pdr>", "{sera†} con esta. <pdr>"),
}


def check():
    m,j = rows(9607),rows(9614)
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    def test(seq, expected, changes=None):
        parts = expected.split()
        assert len(parts) == len(seq), (seq, parts)
        found = {}
        for i,(t,p) in enumerate(zip(seq,parts)):
            opts = letters(LOT2,t) if t in LOT2 else [key.get(t)]
            if p not in opts:
                found[i] = (t,p)
        assert found == (changes or {}), (seq,found)
        print(*seq, "=>", "".join(parts).replace("-",""), found)
    assert list(matches(["no"])) == [(9607,"66r.13",15),(9614,"209r.09",8)]
    assert list(matches(["rod"])) == [(9614,"209r.09",9)]
    assert list(matches(["zin"])) == [(9607,"65r.11",8),(9607,"66r.13",16)]
    assert key["no"] == "nuissa?" and key["nuf"] == "no"
    assert "cosas de mucha importancia y\n45 qualidad" in (BASE/"R9613_decifrado_f206.txt").read_text()
    assert j["209r.09"] == "ho lu gad g xeb Q xig no rod & z ai n 9 g m Z q ai xof 3".split()
    test(j["209r.09"],"que por se r cosa s de mucha importa n c i a y q u a l i da d",
         {7:("no","mucha"),8:("rod","importa"),13:("9","y"),14:("g","q"),17:("q","l")})
    assert "xa no vub" in (BASE/"R9593_signs.txt").read_text()
    assert m["65r.11"][4:10] == "vil Z t4 zin g B".split()
    assert m["66r.13"][11:19] == "rac Q g no zin ll #t #o".split()
    assert len(list(matches(["dud"]))) == 7
    for code in ("no","zin","nid","dud"):
        for n,ref,pos in matches([code]):
            print(n,ref,pos,*rows(n)[ref][max(0,pos-4):pos+4])
    assert list(matches("n Yo # g oo".split())) == [(9607,"65r.08",8),(9607,"66v.24",10)]
    test(m["65r.11"][4:9],"enbia - n artilleria y",{1:("Z","-"),3:("zin","artilleria")})
    test(m["66r.13"][11:16],"infante s y mucha artilleria",{3:("no","mucha"),4:("zin","artilleria")})
    test(m["65r.07"][10:17],"g u - i a g e",{0:("oo","g"),2:("n","-"),5:("oo","g")})
    test(m["65r.08"][7:15],"a t o r g a r lo",{4:("oo","g"),5:("m","a")})
    test(m["66v.24"][9:16],"a t o r g a n",{4:("oo","g")})
    test(m["65v.26"][16:22],"es c u s a n",{3:("g","s")})
    test(m["66r.01"][9:19],"ve p r e gu n t e l es",
         {0:("nid","ve"),4:("vom","gu"),8:("g","l")})
    test(m["66r.25"][11:14],"ve z es",{0:("nid","ve")})
    test(m["66r.10"][10:15],"ver n i a a")
    test(m["66r.11"][:11],"d u d a s e n en el l o",{4:("Lo","s"),9:("g","l")})
    test(m["66r.12"][-3:]+m["66r.13"][:6],"a s t s o n llega do s")
    test(m["66r.13"][-5:]+m["66r.14"][:1],"en t i e n do")
    test(m["66r.14"][5:11],"la u t r e c",{2:("g","t")})
    test(m["66r.14"][-6:],"que r e r veni r")
    test(m["67r.05"][2:6],"dix e l es",{2:("g","l")})
    test(m["67r.05"][9:12],"s e n",{0:("Lo","s")})
    test(m["67r.07"][15:],"de la s n u e u - a s y me",
         {4:("&","u"),6:("g","u"),7:("#","-")})
    test(m["67r.08"][16:22],"s e r a con esta",{0:("g","s")})
    test(m["67r.11"][8:11],"a h i")
    assert m["66r.02"][2:9] == "& m y g # n Q".split()


if __name__ == "__main__":
    check()
    original = (HERE/"R9607_fingi.txt").read_text()
    revised = original
    for ref,(old,new) in EDITS.items():
        line, = [s for s in revised.splitlines() if s.startswith(ref+" ")]
        assert line.count(old) == 1, ref
        revised = revised.replace(line,line.replace(old,new))
    print("rows",len(revised.splitlines()),"angle groups",[len(re.findall(r"<[^>]+>",s)) for s in (original,revised)])
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(revised)
    else:
        assert (HERE/"R9607_ast.txt").read_text() == revised
