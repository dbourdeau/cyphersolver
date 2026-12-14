"""Test transit guarantees and the June court's two readings for muc."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import sys
from endings import compare
from savoy import BASE, HERE, matches, rows, letters, LOT2

EDITS = {
    "132r.04": ("<(s|t)(d|e)>", "{le}"),
    "132r.06": ("<caspo> {y} <(d|e)e(s|t)pondi(f|s)s(d|e)>", "{campo†} {y} {respondiole†}"),
    "132r.08": ("se {duro}", "{seguro†}"),
    "132r.09": ("esa bien {escrevir} me a mi <pidiet(a|s|c)>", "{era} bien {escrevir} me a mi {pidiese†}"),
    "132r.10": ("me dize que {se}", "me dize que {le}"),
    "132r.12": ("<sanyana(r|y)> <dixe(s|t)> es", "{manyana} {y} {dixeles}"),
    "132r.14": ("<sev(a|s|c)(r|y)a> {Mantua} que <(s|t)es>", "{levar} {a} {Mantua†} que {les}"),
    "132r.15": ("<(r|y)odania> me <dieten>", "{rogava†} me {diesen†}"),
    "132r.16": ("<se dvros> con ellos", "{seguros†} con {el} {los}"),
    "132r.19": ("con <pan(r|y)(a|s|c)>", "{conpanya}"),
    "132r.20": ("<se dvros> por sus {tierras} <ha(s)ste>", "{seguros†} por sus {tierras} {hasta}"),
    "132r.21": ("{Mantua†} no {y} que {ellos†} me <sasian(f|s)ia>-", "{Mantuano†} {y} que {ellos†} me {salian} {fia-}"),
    "132r.22": ("do {y} es que {pasarian†} <se dvra> mente <(f|s)o(s|t)(s|t)(r|y)(f|s)>",
                "{dores} que {pasarian†} {seguramente†}. {Mostre†}"),
    "132r.23": ("con <(r|y)(d|e)n(s|t)a(r|y)> me {y} {dixeron} me <escrevie(s|t)(f|s)a>",
                "{contentarme†} {y} {dixeron} me {escreviese†} {a}"),
    "132r.25": ("se {sian}", "{serian}"),
    "132r.28": ("<muc>", "{opinion†}"),
    "132r.29": ("<ha(s)san>", "{haran}"),
    "132v.05": ("<havi>", "{quando}"),
    "132v.07": ("<v(r|y)(m|r)a(r|y)v(d|e)(r|y)nia>", "{Ulma†} {y} {vernia}"),
}


def check():
    a, b = rows(9610), rows(9610, True)
    assert a["132r.03"][-7:] == b["132r.03"][-7:] == "oo m A Q n t4 xa".split()
    assert a["132r.06"][6:10] == "z n Q ao".split()
    assert b["132r.09"][-7:] == "ao ai oo ai y Lo P".split()
    assert b["132r.14"][13:19] == "g B n t4 q m".split()
    assert a["132r.28"][-5:] == b["132r.28"][-5:] == "ho n pol muc nuf".split()
    assert rows(9614)["209r.04"][-3:] == ["gad","muc","xig"]
    assert rows(9614)["209v.13"][5:9] == ["vum","muc","ao","3"]
    assert rows(9640)["139r.15"][12:15] == ["xig","pol","muc"]
    assert a["132r.07"][6:12] == a["132r.21"][1:7] == "Q n t4 Yo m Z".split()
    assert b["132r.07"][6:12] == rows(9614)["210r.19"][4:10] == "B n t4 Yo m Z".split()
    assert b["132r.21"][1:7] == "B n t4 xo? m Z".split()
    assert b["132r.04"][:5] == "cud pol 9 vud Q".split()
    assert b["132r.19"][13:19] == "xa ao n & g Z".split()
    assert a["132v.04"][2:8] == "xa ao n t4 g Z".split()
    assert a["132r.21"][-3:] + a["132r.22"][:3] == b["132r.21"][-3:] + b["132r.22"][:3]
    assert a["132v.05"][-5:] == "sam vic def gad Z".split()
    assert b["132v.05"][-5:] == "lam vic def gad y".split()
    assert b["132v.07"][8:12] == "m 9 P? n".split()
    assert a["132v.07"][8:12] == "m g B n".split()
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    for span, word, changes in [
        (b["132r.04"][14:16], "le", {}),
        (b["132r.06"][11:21], "respondiole", {8:"o"}),
        (b["132r.08"][:6], "seguroalli", {2:"g"}),
        (b["132r.09"][4:7], "era", {}),
        (b["132r.10"][-2:], "le", {}),
        (b["132r.12"][:13], "estamanyanaydixeles", {}),
        (b["132r.14"][7:13], "levara", {}),
        (b["132r.14"][-2:], "les", {}),
        (b["132r.15"][:11], "rogavamediesen", {3:"g",5:"u",10:"s"}),
        (b["132r.16"][6:15], "segurosconellos", {2:"g"}),
        (b["132r.19"][13:19], "conpanya", {}),
        (b["132r.20"][-4:], "hasta", {1:"ha"}),
        (a["132r.21"][:8], "elmantuano", {2:"m"}),
        (b["132r.21"][13:] + b["132r.22"][:4], "mesalianfiadoresque", {}),
        (b["132r.22"][12:18], "seguramente", {2:"g"}),
        (b["132r.22"][18:], "mostre", {6:"e"}),
        (b["132r.23"][:8], "contentarme", {}),
        (b["132r.23"][15:22], "escreviesealos", {3:"s",4:"e"}),
        (b["132r.25"][11:17], "serianen", {}),
        (b["132r.29"][:4], "haran", {1:"ha"}),
        (a["132v.07"][12:19], "yvernia", {}),
    ]:
        rest = word.replace("v","u")
        for i, token in enumerate(span, 1):
            choices = letters(LOT2, token) if token in LOT2 else [key.get(token,"?").split()[0]]
            if i in changes:
                choices = [changes[i]]
            part = next((v for v in choices if rest.startswith(v.replace("v","u"))), None)
            assert part, (word, rest, token, choices)
            rest = rest[len(part):]
        assert not rest, (word, rest)
        print(*span, "=", word, changes)
    muc = list(matches(["muc"]))
    assert muc == [(9610,"132r.28",18),(9614,"209r.04",20),(9614,"209v.13",7),(9640,"139r.15",15)]
    for n, ref, j in muc + list(matches(["nuc"])):
        print(n, ref, j, *rows(n)[ref])
    clerk = (BASE/"R9613_decifrado_f206.txt").read_text()
    assert "no era desviarse nada" in clerk and "tiene esta opinion" in clerk
    assert "perder nada" in (BASE/"R9635_reading.md").read_text()


if __name__ == "__main__":
    check()
    with TemporaryDirectory() as tmp:
        compare(Path(tmp))
        original = (Path(tmp)/"R9610_endings.txt").read_text()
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
        assert revised == (HERE/"R9610_banisio.txt").read_text()
