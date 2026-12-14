"""Check the repeated horse stem, the Bergamo report and the king's instructions."""
from pathlib import Path
import re
import sys
from savoy import HERE, BASE, LOT2, letters, matches, rows

EDITS = {
    "132v.13": ("<d el (s|t)ie(r|y)> hombre", "{gentil†} hombre"),
    "132v.14": ("<(r|y)(r|y)iveo(r|y)cho>", "{Trivulcio†}"),
    "132v.15": ("<ca(r|y)oabe>", "{cavalle-†}"),
    "132v.16": ("<(r|y)o> de la <(a|s|c)(r|y)o(m|r)ees> {Italia} no partio", "{ro} de la <z_g_#_P_y> {es} {italiano†}. Partio"),
    "132v.18": ("<Andrea Griti: an(a|s|c)(r|y)(f|s)ad(r|y)i(s|t)h> con <(f|s)o(r|y)(f|s)es>",
                "{Andrea†} {Griti†} {conformes†}"),
    "132v.19": ("<pug> {sustancia†} {diziendo} {ser} que ho-", "{mesma†} {sustancia†} {diziendoles} que {to-}"),
    "132v.20": ("{viessen†}", "{viesen†}"),
    "132v.24": ("ellos <tien(f|s)>", "{el} {los} {tiene†}"),
    "132v.25": ("<a(r|y)ido(s|t)(r|y)s>", "{amigos†} <g xo>"),
    "132v.26": ("<ha(s)se(r|y)do>", "{ha} {seydo}"),
    "132v.28": ("el <(r|y)os> no <to> lo", "{ellos†} no {solo}"),
    "133r.02": ("{y} es <(r|y)odava> en todo <dieten>", "{les} {rogava†} en todo {diesen†}"),
    "133r.03": ("{traher} {ha} <mad>", "{traheria†} {orden†}"),
    "133r.04": ("esto me todo <se(r|y)do> <(a|s|c)e>", "esto me {ha} {seydo} {de†}"),
    "133r.05": ("<a(s|t)ie(r|y)(f|s)ado> se", "{afirmado†} <gad>"),
    "133r.10": ("{y} es <(r|y)e(a|s|c)vi(r|y)ho> la {vtrech}", "{les} {requirio†} {Lautrech}"),
    "133r.11": ("que <(r|y)i>-", "{queri-}"),
    "133r.12": ("<an> {guardar} sus {tierras} el dicho {Lautrecha} los",
                "{an} {guardar} sus {tierras}. El dicho {Lautrech} {a} los"),
    "133r.13": ("<be(r|y)da(r|y)o>", "{Bergamo†}"),
    "133r.14": ("<caroabos>", "{cavallos†}"),
    "133r.15": ("<con si d(f|s)>", "{consigo†}"),
    "133r.16": ("<caroabos> es {ydo}", "{cavallos†}. Es {ydo}"),
}


def check():
    may, a, b = rows(9607), rows(9610), rows(9610, True)
    stem = "z n g # n b".split()
    assert list(matches(stem)) == [(9607,"65r.23",22),(9607,"65r.28",2),
                                   (9610,"132v.15",19),(9610,"133r.16",6)]
    assert may["65r.23"][-5:] + may["65r.24"][:2] == stem+["mod"]
    assert may["65r.28"][1:8] == stem+["#"]
    assert a["132v.15"][-7:-1] == b["132v.15"][-7:-1] == stem
    for trans in (a,b):
        assert trans["133r.16"][5:12] == stem+["mod"]
        assert trans["133r.14"][2:9] == "z n g # Z b mod".split()
        assert trans["133r.13"][0] == "caf"
        assert trans["133r.11"][-3:] + trans["133r.12"][:2] == "ho g ai n t4".split()
    assert a["133r.13"][6:13] == "b 4 g oo n g #".split()
    assert b["133r.13"][6:13] == "b y g oo n Q #".split()
    assert a["132v.14"][3:13] == "g g ai m 4 # g z mo #".split()
    assert b["132v.14"][3:13] == "g g ai m g # 9 z mo #".split()
    for name, trans in (("first", a), ("second", b)):
        pairs = [(ref, i+1) for ref, seq in trans.items()
                 for i in range(len(seq)-1) if seq[i:i+2] == ["g","#"]]
        print(name, len(pairs), "g # pairs", pairs)
    assert a["132v.18"][5:16] == "n t4 Z g P n oo g ai Yo mo".split()
    assert b["132v.16"][4:11] == "z g # P y ta ref".split()
    assert b["132v.16"][11:14] == "nuf muf #".split()
    assert list(matches(["fol"])) == [(9610,"133r.14",2)]
    for token in ("pug","mad","fol"):
        for n, ref, i in matches([token]):
            print(n, ref, i, *rows(n)[ref])
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    for span, word, changes in [
        (may["65r.27"][-5:]+may["65r.28"][:1], "depieyde", {}),
        (b["132v.13"][5:11], "gentilhombre", {1:"g",2:"en"}),
        (b["132v.14"][3:7]+["g#"]+b["132v.14"][9:13], "trivulcio", {1:"t",5:"u",8:"i"}),
        (stem[:2]+["g#"]+stem[4:]+["mod"], "cavallos", {3:"u",5:"ll"}),
        (a["132v.18"][16:22], "conformes", {5:"m"}),
        (b["132v.19"][9:] + b["132v.20"][:2], "diziendolesquetoviesen", {16:"s"}),
        (a["132v.24"][11:19], "ellostiene", {8:"e"}),
        (b["132v.25"][2:8], "amigos", {2:"m",4:"g"}),
        (a["132v.26"][:4], "haseydo", {1:"ha"}),
        (a["132v.28"][10:17], "ellosnosolo", {2:"l"}),
        (b["133r.02"][:8], "lesrogava", {5:"g",7:"u"}),
        (b["133r.02"][10:14], "diesen", {3:"s"}),
        (b["133r.03"][11:19], "traheria", {7:"i"}),
        (b["133r.04"][15:], "estomehaseydode", {3:"ha",7:"d"}),
        (b["133r.05"][2:9], "afirmado", {5:"m"}),
        (b["133r.10"][:17], "lesrequiriolautrech", {5:"q",9:"i"}),
        (a["133r.11"][-3:] + a["133r.12"][:4], "querianguardar", {}),
        (a["133r.12"][14:]+a["133r.13"][:1], "lautrechalosxxv", {}),
        (b["133r.13"][6:13], "bergamo", {4:"g",6:"m"}),
        (a["133r.15"][-4:] + a["133r.16"][:5], "consigocient", {3:"g",4:"o"}),
        (a["133r.16"][12:15], "esydo", {}),
    ]:
        rest = word.replace("v","u")
        for i, token in enumerate(span, 1):
            choices = letters(LOT2, token) if token in LOT2 else [key.get(token,"?").split()[0]]
            if i in changes:
                choices = [changes[i]]
            hit = next((s for s in choices if rest.startswith(s.replace("v","u"))), None)
            assert hit, (word, rest, token, choices)
            rest = rest[len(hit):]
        assert not rest, (word, rest)
        print(*span, "=", word, changes)


if __name__ == "__main__":
    check()
    original = (HERE/"R9610_envoy.txt").read_text()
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
        assert revised == (HERE/"R9610_bergamo.txt").read_text()
