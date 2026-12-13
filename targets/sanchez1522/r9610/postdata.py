"""Reunite the two May branches and test the postscripts on f. 66."""
from pathlib import Path
import re
import sys
import crema
from savoy import BASE, HERE, matches, rows

EDITS = {
    "65r.05": ("<rag>", "{junto†}"),
    "65v.09": ("<serrian> <rag>s", "{se} {yrian} {juntos†}"),
    "66r.15": ("se <dvn>", "{segun†}"),
    "66r.16": ("lo de <xaran> venir si {mucho} lo <rvidrf> ... <rdei> en-",
               "lo {dexaran} venir si {mucho} lo {quiere†}. {Teni-†}"),
    "66r.17": ("do es <criso>. Ha <ssarvie> recebido cartas de <prosierf>",
               "{endo} {escrito} {hasta} {aqui†} {e} recebido cartas de {Prospero†}"),
    "66r.18": ("<cv>; yo {y} es {treslado} se{ra} con esta lo que el me dize, que me <acra>-",
               "{cuyo} {treslado} se{ra} con esta. Lo que el me dize, que me {agra-†}"),
    "66r.19": ("<rfzca> con <bom>s no de lo <sepe> dido", "{dezca†} con <bom>s no de lo <Q y> {pedido}"),
    "66r.26": ("<soraabuc>s", "{soldados†}"),
    "66r.28": ("<zih>s", "{amigos†}"),
    "66v.01": ("o como {y}es {respondieron} me que en todo como <zih>s",
               "o como. {Y} {respondieron} me que en todo como {amigos†}"),
    "66v.05": ("<rag>s con franceses en", "{juntos†} con franceses. En"),
    "66v.06": ("<posdasaa> parte me {escrive†} {Prospero};", "{posdata} {a} parte me {escrive†} {Prospero},"),
    "66v.07": ("hablar <rerdrespon>dido que a vuestra magestad ha se{r}-",
               "hablar. {Les†} {e} {respondido} que a vuestra magestad ha {sey-}"),
    "66v.10": ("<hfvi>da {Cremona} yo <rdrcia> por bien de dezir {les} estos",
               "{hovida†} {Cremona} yo {ternia†} por bien de {dezir} {a} estos"),
    "66v.11": ("{quiere} dello saber", "{quiere} {dellos} saber"),
    "66v.12": ("<sidma> en el estado de <pul> <sar>-", "{tierra†} en el estado de {Milan†} {sal-†}"),
    "66v.13": ("<vo> aquellas tres <tem>s", "{vo} aquellas tres {fortalezas†}"),
    "66v.14": ("{valer}<re>", "{valerle†}"),
    "66v.15": ("<riendnsredva> con el{los} en <sonc>es se", "{tienen†} {tregua†} con el. {Y} {entonces} se"),
    "66v.16": ("{y}es {podra} dezir {y} lo que dize {Prospero} en su <poss>-",
               "{les†} {podra} {dezir} lo que dize {Prospero} en su {post-}"),
    "66v.17": ("da sa; si vuestra magestad <mendarerpodria> ser que el mi<edf>",
               "{data}, si vuestra magestad {mandare†}. {Y} {podria} ser que el {miedo†}"),
    "66v.18": ("{y}es <hvxzierd> dezir {y} lo que <hog>e <pem>; esto yo lo <xec><rf>",
               "{les†} {hiziese†} {dezir} lo que {queremos†}. Esto yo lo {consultare†}"),
    "66v.19": ("dixere; en-", "dixere. {En}"),
    "66v.20": ("{tre} tanto <rdme>dio vuestra magestad me mendara", "{este†} {medio} vuestra magestad me {mandara†}"),
}


def check():
    m, j = rows(9607), rows(9614)
    court = (BASE/"R9613_decifrado_f206.txt").read_text()
    assert "en este medio se podia hazer una tregua" in court
    assert j["209r.11"][-8:] == "vog ta Yo 3 Q 4 vu #".split()
    assert j["209r.12"][12:18] == "q g 4 OO m Z".split()
    assert "si consultado entre ellos" in court
    assert j["208r.17"][-3:] == ["xec","vuc","vol"]
    assert "Teniendo escrito hasta aqui recebi ayer" in (BASE/"R9641_reading.md").read_text()
    assert "Teniendo escrita esta recebi ayer" in (BASE/"R9641_decifrado_f187.txt").read_text()
    assert [r for _,r,_ in matches(["rag"])] == ["65r.05","65v.09","66v.05"]
    assert [r for _,r,_ in matches(["zih"])] == ["66r.28","66v.01"]
    assert "zih?" in rows(9647)["258r.07"]
    sites = list(matches(["xog"]))
    assert len(sites) == 8
    assert [(n,r) for n,r,pos in sites if rows(n)[r][pos] != "g"] == [(9647,"258v.09")]
    assert j["208v.04"][-3:] == ["xog","g","gam"]
    assert j["209r.01"][:4] == ["xog","g","q","q"]
    assert j["210r.24"][8:13] == ["xig","xog","g","pac","zem"]
    for phrase in ("y dezir su parecer","y dezir y qui","de dezirlo aqui"):
        assert phrase in court
    for code in ("xog","rag","zih","pul","hog","xec"):
        for n,r,pos in matches([code]):
            print(n,r,pos,*rows(n)[r][max(0,pos-4):pos+3])
    def span(ref, signs, gloss, end=None):
        source = m[ref]+(m[end] if end else [])
        tokens = signs.split()
        offsets = [i for i in range(len(source)) if source[i:i+len(tokens)] == tokens]
        assert len(offsets) == 1, (ref, signs, offsets)
        print(ref, offsets[0]+1, signs, "=>", gloss)
    span("65v.09","gad g g ai n t4 rag Q","se yrian juntos")
    span("66r.16","g 3 4 ai vog vuc ta z g ai Yo # suf Q Yo n g m ai y hug vuc","teniendo escrito hasta aqui e recebido","66r.17")
    span("66r.17","ao g # q ai y g P z m cem fug rug vuc","Prospero cuyo treslado","66r.18")
    span("66r.18","n z g Z g P A z n","agradezca","66r.19")
    span("66r.22","Q # g Z n vuc Q","soldados")
    span("66r.26","Yo # g Z n bu c Yo","soldados")
    span("66r.28","yon zih Q # yon y g ta ao # t4 vu 3 g # & pef ho vog faf yon zih Q",
         "como amigos o como y respondieron me que en todo como amigos","66v.01")
    span("66v.06","ao # Q 3 n Yo Z n mof","posdata a parte")
    span("66v.07","sug g g y g 3 g y Yo tt # & vu vuc","hablar les e respondido")
    span("66v.12","Yo ai 3 B n vog veg vum vuc xig pul Q n g m # zom Z Q fug tem Yo",
         "tierra en el estado de Milan salvo aquellas tres fortalezas","66v.13")
    span("66v.15","g ai y t4 3 t4 Yo g y oo m Z xa veg g vog Yo # & z ta","tienen tregua con el y entonces")
    span("66v.16","ao # Q Yo xof Yo n","postdata","66v.17")
    span("66v.17","pol y 3 P g ta X m o A ai y g 3","miedo les hiziese","66v.18")
    span("66v.18","hog y pem vom cem pac xec g P","queremos esto yo lo consultare")
    span("66v.19","vuo y g P vog ta g 3 B y vu #","dixere en este medio","66v.20")


def merge():
    base = (HERE/"R9607_corfu.txt").read_text().splitlines()
    left = (HERE/"R9607_crema.txt").read_text().splitlines()
    right = (HERE/"R9607_swiss.txt").read_text().splitlines()
    assert len(base) == len(left) == len(right) == 146
    result = []
    for a,b,c in zip(base,left,right):
        assert a.split()[0] == b.split()[0] == c.split()[0]
        assert a in (b,c), (a,b,c)
        result.append(c if a == b else b)
    assert sum(a != b for a,b in zip(base,left)) == len(crema.EDITS)
    return "\n".join(result)+"\n"


if __name__ == "__main__":
    check()
    original = merge()
    revised = original
    for ref, (old,new) in EDITS.items():
        line, = [s for s in revised.splitlines() if s.startswith(ref+" ")]
        assert line.count(old) == 1, ref
        revised = revised.replace(line,line.replace(old,new))
    print("angle groups after merge and after edits", [len(re.findall(r"<[^>]+>", s)) for s in (original,revised)])
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(revised)
    else:
        assert (HERE/"R9607_postdata.txt").read_text() == revised
