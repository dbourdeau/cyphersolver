"""Check the two fleet figures, the watchers and the Montmorency passage."""
from pathlib import Path
import re
import sys
from savoy import HERE, BASE, LOT2, letters, matches, rows

EDITS = {
    "132v.25": ("<sod>", "{govierno†}"),
    "133r.22": ("<pe>", "{llego†}"),
    "133r.23": ("<dud>", "{viene†}"),
    "133r.24": ("{y} es ha dicho {y} estos dizen que {trahe} es que se que <b(a|s|c)>", "{les} ha dicho {y} estos dizen que {trahe} es que se {quexa†}"),
    "133r.28": ("<re(f|s)(d|e)dien>", "{remedien†}"),
    "133v.05": ("<dud>", "{viene†}"),
    "133v.06": ("un <(a|s|c)>", "{una†}"),
    "133v.07": ("<espiar do> <sa>", "{espia} {y} {dos} {a}"),
    "133v.08": ("{y} <aibsi> {entrava} al <dvno> del <sod>", "{a} {ver} {si} {entrava} {alguno†} del {govierno†}"),
    "133v.10": ("<a con i>", "{ahi}"),
    "133v.11": ("<adora> no han <deg> <entr(f|s)ar> persona <nof> de <nid> <ci(f|s)>",
                "{agora†} no han {visto} {entrar} persona {ninguna†} de {negociacion†}"),
    "133v.12": ("<guc>", "{secreta†}."),
    "133v.13": ("<gid> {velas} por <far>", "{sesenta†} {velas} por {mar†}."),
    "133v.17": ("<ha(s)da> cosa de <(f|s)o(f|s)", "{haga†} cosa de {mom-†}"),
    "133v.18": ("(d|e)n(s|t)o(r|y)(d|e)d> aqui", "{ento} {y} {ahun} aqui"),
    "133v.25": ("<sod> dizen que el Turco {yra} sobre <pvba> aqui <(f|s)v(r|y)io>",
                "{govierno†} dizen que el Turco {yra} sobre <pvba> aqui {mu-†}"),
    "133v.26": ("un {procurador}", "{rio} un {procurador}"),
    "133v.28": ("han <(a|s|c)o(f|s)en> en <cado>", "han {començado†}"),
    "134r.02": ("<vi(f|s)io(s|t)(r|y)a> {hora} por <ens los> <az(f|s)n(f|s)o>",
                "{vieios†} {y} {ahora} por <ens> {los} {azen†} {mo-†}"),
    "134r.03": ("<cos(f|s)on(s|t)(f|s)o(r|y)ench> fue a <(r|y)(d|e)(r|y)(a|s|c)> se",
                "{ços}. {Montmorenci†} fue {ayer} {a} se"),
    "134r.04": ("<ha(s)(r|y)e echo>", "{ha} {le} {echo}"),
}


def check():
    a, b = rows(9610), rows(9610, True)
    for word, count in {"gid":1, "pe":1, "pi":3, "guc":3, "sod":5, "nof":5,
                        "ruc":1, "dud":7, "deg":3}.items():
        hits = list(matches([word]))
        assert len(hits) == count
        for n, ref, pos in hits:
            print(word, n, ref, pos, *rows(n)[ref][max(0,pos-5):pos+5])
    assert a["133r.22"] == b["133r.22"]
    assert a["133v.13"][:10] == b["133v.13"][:10] == "veg fen nuf zen g ai n ped xig gid".split()
    assert b["133v.13"][10:13] == b["133v.14"][-3:] == ["mid","rug","Q"]
    assert a["133v.13"][10:14] == a["133v.14"][-4:] == ["m","3","rug","Q"]
    assert a["133v.06"][-2:] == ["dal","Z"] and b["133v.06"][-2:] == ["dal","y"]
    assert a["133v.07"][:9] == b["133v.07"][:9]
    assert b["133v.11"][-4:] == ["nid","z","ai","Q"]
    assert a["133v.11"][-4:] == ["nid","z","ai","P"]
    assert a["133v.12"][:4] == b["133v.12"][:4] == "nef lal nef guc".split()
    assert a["133v.25"][-2:] == b["133v.25"][-2:] == ["P","m"]
    assert a["133v.26"][:3] == b["133v.26"][:3]
    assert a["133v.26"][14:21] == "Q n & P n g z".split()
    assert b["133v.26"][14:21] == "Q n & P n g Z".split()
    assert a["133v.27"][-3:] == ["cu","pol","g"]
    assert b["133v.27"][-2:] == ["cu","pol"]
    assert a["133v.04"][8:10] == b["133v.04"][8:10] == ["cu","pol"]
    assert a["133v.28"] == b["133v.28"]
    assert b["134r.03"][4:16] == "n? P # & Yo P # g y t4 Z mo".split()
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    assert key["goc"] == "secreto" and key["nef"] == "ni" and key["nuf"] == "no"
    for span, word, changes in [
        (a["133r.23"][5:10], "porespia", {}),
        (b["133r.24"][:2], "les", {}),
        (a["133r.28"][:6], "remedien", {3:"m"}),
        (a["133v.06"][-2:] + a["133v.07"][:9], "unaespiaydosala", {}),
        (b["133v.08"][2:5], "aversi", {}),
        (b["133v.08"][11:16], "algunodel", {2:"g"}),
        (b["133v.10"][:6], "porversiahi", {}),
        (b["133v.11"][:5], "agora", {2:"g"}),
        (b["133v.11"][9:15], "entrarpersona", {}),
        (a["133v.13"][10:18], "velaspormar", {6:"m"}),
        (a["133v.14"][-8:], "cientvelas", {}),
        (b["133v.17"][-3:] + b["133v.18"][:7], "momentoyahunaqui", {1:"m",3:"m"}),
        (a["133v.25"][-2:] + a["133v.26"][:3], "murio", {1:"m"}),
        (a["133v.28"][11:18], "comencado", {3:"m"}),
        (a["134r.02"][3:14], "vieiosyahora", {2:"e"}),
        (a["134r.02"][-8:] + a["134r.03"][:3], "losazenmocos", {5:"e",7:"m"}),
        (a["134r.03"][4:15], "montmorenci", {1:"m",5:"m",11:"i"}),
        (a["134r.03"][15:22], "fueayerase", {}),
        (b["134r.04"][8:13], "haleechola", {1:"ha",4:"echo"}),
    ]:
        rest = word.replace("v","u")
        for i, token in enumerate(span, 1):
            choices = letters(LOT2, token) if token in LOT2 else [key[token].split()[0]]
            if i in changes:
                choices = [changes[i]]
            hit = next((s for s in choices if rest.startswith(s.replace("v","u"))), None)
            assert hit, (word, rest, token, choices)
            rest = rest[len(hit):]
        assert not rest, (word, rest)
        print(*span, "=", word, changes)


if __name__ == "__main__":
    check()
    original = (HERE/"R9610_banisio.txt").read_text()
    revised = original
    for ref, (old, new) in EDITS.items():
        line, = [s for s in revised.splitlines() if s.startswith(ref+" ")]
        assert line.count(old) == 1, ref
        revised = revised.replace(line, line.replace(old, new))
    assert [s.split()[0] for s in revised.splitlines()] == list(rows(9610))
    print("angle groups", [len(re.findall(r"<[^>]+>", s)) for s in (original, revised)])
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(revised)
    else:
        assert revised == (HERE/"R9610_envoy.txt").read_text()
