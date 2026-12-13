"""Test the Savoy title, the May m o pairs and the reported reply."""
from tempfile import TemporaryDirectory
from pathlib import Path
import sys
import re
from cremona import BASE, HERE, RECORDS, LOT2, letters, produce, rows

EDITS = {
    "65v.06": ("<erasarvx>do", "{era} {salido†}"),
    "65v.09": ("{estavan} por cierto <serrian> <rag>s el {bassador} de <ravos>-",
               "{tenian†} por cierto <serrian> <rag>s el {bastardo} de {Savo-†}"),
    "65v.10": ("<rar> los otros capitanes a Francia, que ya <rvana> la <bvdrsa> de",
               "{ya} {y} los otros capitanes a Francia, que ya {yvan} a la {buelta†} de"),
    "65v.11": ("<rdchopdro>. No me <cdrsifvxcaron>", "{Lecho†}. {Pero} no me {certificaron†}"),
    "65v.12": ("{y} es escrevi<aandrdadrisvx> que el {bassador}",
               "{les†} {escrevia} {Andrea} {Griti†} que el {bastar-}"),
    "65v.13": ("do de <savorard> havia enbiado a dezir que <sdeiardsr>",
               "{do} de {Savoya} {le†} havia enbiado a dezir que {tenia†} {letr-†}"),
    "65v.14": ("as de Francia", "{as} de Francia"),
    "65v.15": ("<smons>es", "{montes}"),
    "65v.16": ("dixeres", "{dixeles†}"),
    "65v.17": ("<dra> todo <mdnsirarfincion>es franceses {assi}", "{era} todo {mentira} {y} {finciones} {francesas} {y}"),
    "66r.11": ("<andreadrisvxr>es", "{Andrea} {Griti†} {les†}"),
    "66v.02": ("<rimvxsacion>", "{limitacion†}"),
    "66v.08": ("en <bvxa>do", "{enbiado†}"),
    "66v.19": ("<donvxoanr> se <dvire>", "{don} {Ioan†} {y} {seguire†}"),
    "66v.21": ("{bassador} de <sa>-", "{bastardo} de {Sa-}"),
    "66v.22": ("<roora> la <pabiszar> los otros capitanes <sonr>dos con",
               "{voya†}, la {Palisza†} {y} los otros capitanes {son} {ydos} con"),
    "66v.23": ("<sarvo> con <avso>. {Lautrech} no es <r>do", "{salvo†} {conduto†}. {Lautrech} no es {ydo}"),
    "66v.24": ("<memoran>-", "{Memoran-}"),
    "66v.25": ("<ci>; dizen que <dud> aqui por ver la <sidma>; bien se que <azen>",
               "{ci} dizen que {viene} aqui por ver la {tiera}. Bien se que {azen}"),
    "66v.26": ("<aarecarcasas> para estos que <dud>n", "{adreçar†} {casas} para estos que {vienen}"),
    "67r.12": ("ha <ncdrsi>-", "{han} {certi-}"),
    "67r.13": ("<fvxca>do", "{ficado†}"),
    "67r.24": ("<ardr> en las", "{ayer} en la {t-}"),
    "67r.25": ("<ar> de vino aqui <nvdaoa> de la <soma> da de <pvx>-",
               "{arde} vino aqui {nueva†} de la {tomada} de {Pi-†}"),
    "67r.26": ("<cidason>", "{cigaton†}"),
    "67r.19": ("<hizvxdron>", "{hizieron†}"),
}


def matches(pattern):
    for n in RECORDS:
        tokens = [(ref, i, s) for ref, seq in rows(n).items() for i, s in enumerate(seq, 1)]
        for i, (ref, j, _) in enumerate(tokens):
            if [v[2] for v in tokens[i:i+len(pattern)]] == pattern:
                yield n, ref, j


def check():
    may = rows(9607)
    title = "b n Q Yo n g vuc xig".split()
    assert list(matches(title)) == [(9607, "65v.09", 18), (9607, "65v.12", 25),
                                    (9607, "66v.21", 15), (9610, "133r.17", 1)]
    assert rows(9610, True)["133r.17"][:8] == title
    assert may["65v.13"][2:8] == "Q n m # g n".split()
    assert may["66v.22"][20:] == "Q # & g vuc Q xa".split()
    assert may["66v.23"][:10] == "Q n g m # xa Z m Yo #".split()
    assert may["65v.12"][10:22] == "n t4 3 g 3 n oo g ai Yo m o".split()
    assert may["66r.11"][14:26] == "n t4 3 g y n oo g ai Yo m o".split()
    assert may["65v.11"][11:20] == may["67r.12"][-5:] + may["67r.13"][:4]
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    assert may["67r.25"][-3:] + may["67r.26"][:7] == "ao m o z ai oo n Yo # &".split()
    assert may["67r.25"][7:13] == "t4 m 3 Z # n".split()
    assert may["65v.09"][17:25] == may["65v.12"][24:] + may["65v.13"][:2]
    print("dud", list(matches(["dud"])))
    assert len(list(matches(["dud"]))) == 7
    assert may["66v.26"][:18] == "n Z g y z n g z n Q n Yo mil vom Q ho dud &".split()
    for ref, seq, word in [
        ("66v.24–25", may["66v.24"][-7:] + may["66v.25"][:2], "memoranci"),
        ("66v.25", may["66v.25"][6:15], "aquiporverlatiera"),
        ("66v.26", may["66v.26"][7:16], "casasparaestosque"),
        ("67r.24–25", may["67r.24"][-7:] + may["67r.25"][:7], "ayerenlatardevinoaqui"),
        ("67r.25", may["67r.25"][13:21], "delatomadade"),
        ("67r.26", may["67r.26"][7:17], "queserendieron"),
        ("65v.09", may["65v.09"][17:25], "bastardode"),
        ("65v.13", may["65v.13"][2:8], "savoya"),
        ("65v.17", may["65v.17"][:24], "queeratodomentirayfincionesfrancesas"),
        ("65v.15", may["65v.15"][10:15], "montes"),
        ("66v.22", may["66v.22"][20:26], "sonydos"),
        ("65v.11", may["65v.11"][5:9], "pero"),
        ("65v.10", may["65v.10"][12:18], "yayvana"),
    ]:
        rest = word
        for token in seq:
            choices = letters(LOT2, token) if token in LOT2 else [key[token]]
            hit = next((s for s in choices if rest.replace("v","u").startswith(s.replace("v","u"))), None)
            assert hit, (ref, token, choices, rest)
            rest = rest[len(hit):]
        assert not rest
        print(ref, word)
    pairs = list(matches(["m", "o"]))
    print("all pairs", pairs)
    assert sum(n == 9607 for n, _, _ in pairs) == 21
    for n, ref, j in pairs:
        if n == 9607:
            print(ref, j, *may[ref][max(0,j-5):j+5])


def build(folder):
    result = []
    original = produce(folder)
    for line in original.splitlines():
        ref = line.split()[0]
        if ref in EDITS:
            a, b = EDITS[ref]
            assert line.count(a) == 1, ref
            line = line.replace(a, b)
        result.append(line)
    assert len(result) == 146 and EDITS.keys() <= rows(9607).keys()
    revised = "\n".join(result)+"\n"
    print("angle groups", [len(re.findall(r"<[^>]+>", s)) for s in (original, revised)])
    return revised


if __name__ == "__main__":
    check()
    with TemporaryDirectory() as tmp:
        text = build(Path(tmp))
        if len(sys.argv) == 2:
            Path(sys.argv[1]).write_text(text)
        else:
            assert (HERE/"R9607_savoy.txt").read_text() == text
