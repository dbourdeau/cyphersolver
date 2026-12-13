"""Test the Crema office, transit passage and closing report in the May transcript."""
from pathlib import Path
import sys
import re
from savoy import HERE, BASE, LOT2, letters, matches, rows

EDITS = {
    "65v.18": ("<sel> {y} es tambien en que con <izieten>", "{dixe†} {les†} tambien en que {hiziesen†}"),
    "65v.21": ("<bis> sobre el{los} un <sronpdsa> al <pos>es <sad>", "{bio†} sobre {ello†} un {tronpeta} al {potestad}"),
    "65v.25": ("<posdssad>", "{potestad}"),
    "66r.21": ("fue <re>", "{fuere}"),
    "66r.22": ("<dug> <soraa>do <srmentavxer> os <patfn>-",
               "{vituallas†}, {soldados†} {y} {mensaieros†} {pasen†}"),
    "66r.23": ("<rvaran> se <dvr> os {y} si{n} es <cfrsa> por todo su do<ri>-",
               "{y} {vayan} {seguros†} {y} si{n} {escorta†} por todo su {domi-†}"),
    "66r.24": ("<evxo> si{n} que franceses {y} es ha{y}an da<nro> ni <vio>-",
               "{nio†} si{n} que franceses {les†} {hagan†} {danyo} ni {vio-}"),
    "66r.26": ("su <ssoraa> <bu> <c>s", "{sus} <soraabuc>s"),
    "66r.27": ("{y}es dixe que me con<izieten>", "{les†} dixe que me {hiziesen†}"),
    "67r.08": ("con<izvdr> en", "{hizieren†}"),
    "67r.23": ("<rriaamanrva>", "{yria} {a} {Mantua†}"),
    "67r.24": ("<rafemarara> <tog>{y} de alli a <him>", "{y} {a} {Ferara} {y} {a} <tog> {y} de alli a {Roma†}"),
    "67r.27": ("<sdner>", "{tener}"),
    "67v.01": ("<sdnian> si no quando <ri>-", "{tenian} si no <lam> {ti-†}"),
    "67v.02": ("<rosdrvft> os {y} que havian enbiado a lo <ci>", "{ros} {gruesos†} {y} que havian enbiado a {Lodi†}"),
    "67v.04": ("<harsarirvabaoero>;", "{harta} {vituala†}, {pero†}"),
    "67v.07": ("{y}es <sel>", "{les†} {dixe†}"),
}


def check():
    may, june = rows(9607), rows(9614)
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    assert key["lam"] == "quando" and key["lom"] == "quatro"
    assert list(matches(["sel"])) == [(9607,"65v.18",13),(9607,"67v.07",17)]
    assert may["65v.18"][-8:-1] == may["66r.27"][6:13] == "xa ai A ai y Lo y".split()
    assert june["208r.16"][13:20] == "xa ai A mo 4 Lo vog".split()
    assert june["208r.21"][6:13] == "x ai A mo 4 Lo 3f?".split()
    court = (BASE/"R9613_decifrado_f206.txt").read_text()
    assert "lo hi\n12 ziessen" in court and "que hiziesse" in court
    assert may["67r.08"][8:16] == "xa ai A m o 3 g vog".split()
    assert may["65v.24"][11:19] == "xa ai A m oo Lo y g".split()
    assert may["65v.21"][:8] == "b ai Q gel veg g # dal".split()
    assert may["65v.22"][:5] == "z g y B n".split()
    assert may["66r.24"][9:19] == "g ta suf oo n t4 xof t4 g #".split()
    assert may["66r.27"][:4] == "g ta vuo y".split()
    assert may["65v.18"][12:15] == ["sel","g","ta"]
    assert may["67v.07"][14:17] == ["g","ta","sel"]
    assert may["65v.21"][17:24] == "ao # Yo ta Yo n oo".split()
    assert may["65v.25"][10:18] == "ao # Yo 3 Q Yo n oo".split()
    assert may["66r.22"][16:23] == "Lo n m o y g mod".split()
    assert may["66r.26"][-9:] == "Q Yo # g Z n bu c Yo".split()
    assert may["66r.23"][-3:] + may["66r.24"][:4] == "vuc g ai 4 m o #".split()
    assert may["67v.01"][-3:] == ["lam","g","ai"]
    seq = "gad oo m g mod".split()
    assert list(matches(seq)) == [(9607,"66r.23",7),(9610,"132r.16",7),(9610,"132r.20",6)]
    assert rows(9610,True)["132r.16"][6:11] == rows(9610,True)["132r.20"][5:10] == seq
    for p in ("xa ai A", "gad oo m g mod", "lam", "lom"):
        print(p, list(matches(p.split())))
    # Local exceptions replace specific signs at one-based positions within each span.
    for span, word, changes in [
        (may["65v.21"][8:17], "tronpetaal", {}),
        (may["65v.21"][17:24], "potestad", {}),
        (may["65v.25"][10:18], "potestad", {}),
        (may["66r.22"][5:16], "soldadosymen", {3:"l",4:"d"}),
        (may["66r.22"][23:], "pasen", {3:"s",4:"e"}),
        (may["66r.23"][:6], "yvayan", {}),
        (seq, "seguros", {2:"g"}),
        (may["66r.23"][14:20], "escorta", {3:"o"}),
        (may["66r.24"][12:19], "gandanyo", {1:"g"}),
        (may["67r.27"][:5], "tener", {}),
        (may["67v.01"][13:19], "tenian", {}),
        (may["67v.01"][-2:] + may["67v.02"][:3], "tiros", {1:"t"}),
        (may["67v.02"][3:9], "gruesos", {1:"g",4:"e",5:"s"}),
        (may["67v.02"][16:22], "alodipormas", {3:"d"}),
        (may["67v.04"][2:16], "rtavitualapero", {4:"v",6:"t",9:"l",11:"p"}),
    ]:
        rest = word.replace("v","u")
        for i, token in enumerate(span, 1):
            choices = letters(LOT2, token) if token in LOT2 else [key[token].split()[0]]
            if i in changes:
                choices = [changes[i].replace("v","u")]
            hit = next((s for s in choices if rest.startswith(s)), None)
            assert hit, (span, i, token, choices, rest)
            rest = rest[len(hit):]
        assert not rest, (span, rest)
        print(*span, "=", word, changes)


if __name__ == "__main__":
    check()
    original = (HERE/"R9607_corfu.txt").read_text()
    result = original
    for ref, (old, new) in EDITS.items():
        line, = [s for s in result.splitlines() if s.startswith(ref+" ")]
        assert line.count(old) == 1, ref
        result = result.replace(line, line.replace(old, new))
    assert len(result.splitlines()) == 146
    print("angle groups", [len(re.findall(r"<[^>]+>", s)) for s in (original, result)])
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(result)
    else:
        assert result == (HERE/"R9607_crema.txt").read_text()
