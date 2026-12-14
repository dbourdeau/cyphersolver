"""Check the two first-person passages against the deposited sign streams."""
from itertools import product
from pathlib import Path
import re
import sys
from savoy import BASE, HERE, LOT2, letters, matches, rows

EDITS = {
    "65r.01": ("<lud>", "{presente†}"),
    "65r.08": ("por don de <vxvzdan>", "por {donde} {iuzgan†}"),
    "65r.09": ("<azen> infante <riaa>", "{azen} {infanteria} <Z>"),
    "65r.10": ("con <pran> aqui {y} {embiaron} para enbiar lo a su {tierras}",
               "{conpran} aqui {trigo†} para enbiar lo a {sus} {tierras} {y}"),
    "65r.11": ("la{s} tambien enbian <zin> <rmvnicvxfn>; es", "la{s} {y} tambien enbian <zin> {y} {municiones†}"),
    "65r.12": ("<guc>mente", "{secretamente†}"),
    "65r.13": ("a mal <ardssariabonraca> mi <bo> la <oeg> no", "a {Malatesta†} <g ai n b # &> {y} {a} {Camilo†} <rug oeg? nuf>"),
    "65r.14": ("<fac>an", "{tengan†}"),
    "65r.15": ("<ci>", "{doze†}"),
    "65r.16": ("{dia}, {armadas} han <zerbizcfch> os no <pvd>do",
               "{dia}. {Y} {mandan} {hazer} {bizcochos†}. No {puedo}"),
    "65r.17": ("que se {ha} ahora es <sd> con <rinvar>", "que {sea} ahora {este} {continuar†}"),
    "65r.18": ("<repvracion>", "{reputacion†}"),
    "65r.19": ("<yan> ha <naporsa>do", "<yan> {han} {aportado}"),
    "65r.20": ("en <riendf>", "{entiendo†}"),
    "65r.21": ("de mi{lan} son venidos, que no {se} <dei>an por se <com>",
               "de {miedo†} son venidos, que no {se} {tenian†} por {se-†}"),
    "65r.22": ("{y} os en <nof> parte", "{guros†} en {ninguna†} parte"),
    "65r.23": ("<ridma> <tel> {cerca} de aqui su{s} <caroa>", "{tiera†} {firme†} {cerca} de aqui su{s} {cava-†}"),
    "65r.24": ("<bos> {y} armas. {Hasta} {agora} no ha <aporra>do", "{llos†} {y} armas. {Hasta} {agora} no ha {aportado†}"),
    "65r.25": ("<rvdesa>. Tres dias ha que <f> <rig> a los de esta republica {sin}-",
               "{cuenta†}. Tres dias ha que <P rig> a los de esta republica {fin-†}"),
    "65r.26": ("{tiendo} que <rdeia> cartas del campo de vuestra magestad {y} me havi-",
               "{giendo†} que {tenia†} cartas del campo de vuestra magestad {y} me {havi-}"),
    "65r.27": ("{an} {dicho} que el{los} havian pues so gente su{ya} de <pidr>",
               "{savan†} que el{los} havian {puesto} gente su{ya} de {pie} {y}"),
    "65r.28": ("<caroabo> para la {defension} de {Cremona} que havian pues <rf>",
               "{cavallo†} para la {defension} de {Cremona} {y} que havian {puesto†}"),
    "65v.01": ("<dug> tambien {y} que <sdeiana> {Lautrech} con su gente; esto todo {sin}-",
               "{vituallas†} tambien {y} que {tenian†} {a} {Lautrech} con su gente. Esto todo {fin-†}"),
    "65v.02": ("{tio} por que", "{gi†} por que"),
}


def check():
    m = rows(9607)
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    def test(seq, expected, changes=None):
        parts = expected.split()
        assert len(parts) == len(seq), (seq, parts)
        found = {}
        for i,(t,p) in enumerate(zip(seq,parts)):
            choices = letters(LOT2,t) if t in LOT2 else [key.get(t)]
            if p not in choices:
                found[i] = (t,p)
        assert found == (changes or {}), (seq,found)
        print(*seq, "=>", "".join(parts).replace("-",""), found)

    a = m["65r.25"][-3:]+m["65r.26"][:5]
    b = m["65v.01"][-3:]+m["65v.02"][:2]
    assert a == "P ai & oo ai y t4 vuc".split() and b == "P ai t4 oo ai".split()
    assert list(matches(a)) == [(9607,"65r.25",25)]
    assert list(matches(b)) == [(9607,"65v.01",24)]
    assert m["65v.02"][2:7] == "lu ho pac # g".split()
    assert key["vuc"] == "do" and key["lu"] == "por"
    pairs = []
    for initial, middle in product(letters(LOT2,"P"),("d","g","t")):
        def render(seq):
            return "".join(initial if t=="P" else middle if t=="oo" else
                           key[t] if t in key else letters(LOT2,t)[0] for t in seq)
        pairs.append((render(a),render(b)))
    print("paired alternatives", pairs)
    assert ("fingiendo","fingi") in pairs and ("sintiendo","sinti") in pairs
    assert all(right != "sintio" for _,right in pairs)
    assert list(matches(["sam","Q","n"])) == [(9607,"65r.26",25),(9610,"132r.24",11),
        (9610,"132v.12",9),(9640,"141r.08",12),(9647,"257r.28",1)]
    assert rows(9610)["132r.24"][10:15] == "sam Q n Q vog".split()
    assert rows(9610)["132v.12"][8:12] == "sam Q n vuc".split()
    assert rows(9640)["141r.08"][11:15] == "sam Q n xof".split()
    assert rows(9647)["257r.28"][:4] == "sam Q n vuc".split()
    for num,r,i in matches(["sam","Q","n"]):
        flat = [(ref,j,t) for ref,seq in rows(num).items() for j,t in enumerate(seq,1)]
        offset = flat.index((r,i,"sam"))
        print(num,r,*(t for _,_,t in flat[offset:offset+7]))
    assert list(matches("g 3 4 ai n".split())) == [(9607,"65r.21",15),(9607,"65r.26",7)]
    assert m["65v.01"][4:10] == "Yo 3 4 ai n t4".split()
    r = {i:m[f"65r.{i:02}"] for i in range(8,29)}
    test(r[8][-7:], "i - u z g a n", {0:("m","i"),1:("o","-"),4:("oo","g")})
    test(r[9][16:24],"a z e n infante r i a")
    test(r[10][:11],"con p r a n aqui t r i g o",{9:("oo","g"),10:("P","o")})
    test(r[11][8:19],"y m u n i c i - o n es",{6:("m","i"),7:("o","-"),8:("P","o")})
    test(r[13][:8],"a mal a t e s t a",{3:("g","t")})
    test(r[13][14:21],"y a c a mi l o",{5:("b","l")})
    test(r[16][3:],"y m a n da n ha(s) z e r b i z c o c h os no p u e do",{14:("P","o")})
    test(r[17][5:23],"que se a a h o r a es t e con t i n u a r",{12:("g","t")})
    test(r[18][13:23],"r e p u t a c i o n",{4:("g","t")})
    test(r[19][9:18],"ha(s) n a p o r t a do")
    test(r[20][-7:],"en t i e n d o",{1:("g","t"),6:("P","o")})
    test(r[21][:8],"que de mi e do s o n",{3:("P","e")})
    test(r[21][-3:]+r[22][:5],"por se gu r os en ninguna parte",{2:("com","gu"),6:("nof","ninguna")})
    test(r[24][15:22],"a p o r t a do",{4:("g","t")})
    test(r[25][:6],"c u e n t a",{0:("g","c"),3:("4","n")})
    test(r[26][-1:]+r[27][:6],"haui s a u - a n",{3:("g","u"),4:("#","-")})
    test(r[27][13:16],"pues t o")
    test(r[28][-3:],"pues t o",{1:("g","t"),2:("P","o")})
    test(r[27][20:]+r[28][:8],"de p i e y de c a u - a ll o",{8:("g","u"),9:("#","-"),11:("b","ll")})


if __name__ == "__main__":
    check()
    original = (HERE/"R9607_postdata.txt").read_text()
    revised = original
    for ref,(old,new) in EDITS.items():
        line, = [s for s in revised.splitlines() if s.startswith(ref+" ")]
        assert line.count(old) == 1, ref
        revised = revised.replace(line,line.replace(old,new))
    print("rows",len(revised.splitlines()),"angle groups",[len(re.findall(r"<[^>]+>", s)) for s in (original,revised)])
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(revised)
    else:
        assert (HERE/"R9607_fingi.txt").read_text() == revised
