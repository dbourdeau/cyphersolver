"""Compare the Corfu report with the June court copy. No global replacements."""
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from savoy import BASE, HERE, LOT2, build, letters, matches, rows

EDITS = {
    "65r.05": ("muy <sud> de miedo", "muy {grande} miedo"),
    "65v.23": ("<tac>", "{escrive†}"),
    "66r.12": ("<tac>", "{escrive†}"),
    "66v.06": ("<tac>", "{escrive†}"),
    "66v.27": ("<cfssansi>-", "{Costanti-†}"),
    "66v.28": ("no <brf> dizen <sdner>", "{noble†} dizen {tener}"),
    "67r.02": ("<sidnecidnsve> la <scinrv> en <ra> galeras <ssosif>es",
               "{tiene} {cient} {velas}, {cinquenta†} galeras {sotiles†}"),
    "67r.03": ("<rcvxnrv> en <sadrvcftarrcinco> mi{l} <rep> la <bra>-",
               "{y} {cinquenta†} <drvcftar> {y} {cinco} mi{l} <rep> {labra-}"),
    "67r.04": ("n en la {dicha} armada {y} que haze muy <sud>es <fvdrcf> por <rie>-",
               "{n} en la {dicha} armada {y} que haze muy {gran} {esfuerço†} por {tie-†}"),
    "67r.05": ("ma. Dixeres me a <a> ten la carta en que <der>es <tac> <nr>",
               "{ra}. Dixeres me a <a> ten la carta en que <de> {les†} {escriven†} {y}"),
    "67r.07": ("un su <mario>", "un {sumario}"),
    "67r.09": ("<radvsa>", "{Ragusa†}"),
    "67r.10": ("se <dvnvfra> vuestra magestad por las del con<sor>",
               "{segun†} {vera†} vuestra magestad por las del {consol†}"),
    "67r.13": ("con<sor> de <cffsanri> no <bre>", "{consol†} de {Costantinoble†}"),
    "67r.14": ("<babior>es <tac> que no cree por es <rdanrosarda>",
               "<babio> {les†} {escrive†} que no cree por {este†} {anyo} {salga†}"),
    "67r.16": ("<sud> de", "{grande}"),
}


def check():
    m, j = rows(9607), rows(9614)
    assert list(matches(["sud"])) == [(9607,"65r.05",7), (9607,"67r.04",13), (9607,"67r.16",11)]
    assert [r for _, r, _ in matches(["tac"])] == ["65v.23","66r.12","66v.06","67r.05","67r.14"]
    for code in ("sud", "fud", "tac"):
        for n, ref, pos in matches([code]):
            print(n, ref, pos, *rows(n)[ref][max(0,pos-5):pos+7])
    court = (BASE/"R9613_decifrado_f206.txt").read_text()
    for phrase in ("mas tiempo", "un gran postigo", "su consul de Constantinoble",
                   "mucho dinero en gran manera", "postrimero esfuerço"):
        assert phrase in court
    assert j["209r.10"][-2:] == ["ped","fud"]
    assert j["209r.23"][:9] == "dal fud ao # Q Yo ai OO #".split()
    assert j["210r.12"][10:15] == "ni vo vog fud pod".split()
    assert j["210r.13"][4:11] == "ta P m 4 g z #".split()
    assert j["210r.06"][2:18] == "gam xa Q # 9 xig z # Q Yo n & q ai nuf b".split()
    assert m["67r.13"][7:25] == "gam xa Q # g xig z P P Yo n & g ai nuf b g y".split()
    assert m["67r.04"][11:] == "ne sud ta P m 3 g z P lu g ai y".split()
    assert m["65r.05"][5:11] == "ne sud xig pol y vuc".split()
    assert m["67r.16"][9:12] == "ta sud xig".split()
    assert m["67r.02"][14:] == "z ai & g m vog g n sib Q Q # Yo ai P ta".split()
    assert m["67r.03"][:18] == "g z m o t4 g m vog Yo n oo g m z P Lo n g".split()
    assert m["67r.14"][15:] == "lu ta g 3 n t4 g # Q n g oo Z".split()
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    treasure = "xig dal Yo 3 Q # g # xel fen".split()
    assert list(matches(treasure)) == [(9610, "133v.03", 12)]
    assert rows(9610, True)["133v.03"][11:21] == treasure
    for seq, word in [
        (treasure, "deuntesorodelturco"),
        (m["67r.02"][:14], "tienecientvelas"),
        (m["67r.03"][18:25], "ycincomi"),
        (m["67r.03"][-4:] + m["67r.04"][:3], "labranenla"),
        (m["67r.07"][8:15], "unsumario"),
        (m["67r.14"][18:23], "eanyo"),
    ]:
        rest = word.replace("v", "u")
        for token in seq:
            choices = letters(LOT2, token) if token in LOT2 else [key[token]]
            hit = next((s for s in choices if rest.startswith(s)), None)
            assert hit, (token, choices, rest)
            rest = rest[len(hit):]
        assert not rest
        print(*seq, "=", word)


if __name__ == "__main__":
    check()
    with TemporaryDirectory() as tmp:
        original = build(Path(tmp))
    revised = original
    for ref, (old, new) in EDITS.items():
        line, = [s for s in revised.splitlines() if s.startswith(ref+" ")]
        assert line.count(old) == 1
        revised = revised.replace(line, line.replace(old, new))
    print("angle groups", [len(re.findall(r"<[^>]+>", s)) for s in (original, revised)])
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(revised)
    else:
        assert (HERE/"R9607_corfu.txt").read_text() == revised
