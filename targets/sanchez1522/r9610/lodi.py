"""Check Lodi, the fleet range and the Knin postscript using the two passes."""
from pathlib import Path
import re
import sys
from savoy import HERE, BASE, LOT2, letters, matches, rows
from enclosure import keyed

EDITS = {
    "132v.15": ("de lo <(a|s|c)ibasa> se el", "de {Lodi†}. {Llamase†} el"),
    "132v.16": ("<z_g_#_P_y> {es}", "{Crose†}. {Es}"),
    "133v.15": ("<cid>", "{xxii†}"),
    "133v.19": ("<nog>", "{numero†}"),
    "133v.22": ("<sec>", "{general†}"),
    "133v.25": ("<pvba> aqui", "{Pulla†}. Aqui"),
    "134r.04": ("la {costa} <ores> parti-", "la {costa}. {Oy} {es} {parti-}"),
    "134r.05": ("do {y} <da> {a} {Ferrara} {entiendo†} que ha <bic> el <soc(f|s)",
                "{do} {y} {va†} {a} {Ferrara}. {Entiendo†} que ha {dicho†} el {soco-†}"),
    "134r.06": ("(m|r)o>", "{rro†}"),
    "134r.08": ("<lud> los de esta {republica} me han <bil do> un <s>",
                "{presente†} los de esta {republica} me han {enbiado} un <Q>"),
}


def check():
    a, b = rows(9610), rows(9610, True)
    key = dict(line.split("\t")[:2] for line in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in line and not line.startswith("#"))
    assert a["132v.15"][:14] == b["132v.15"][:14]
    assert list(matches("pac Z ai".split())) == [(9610,"132v.15",10)]
    assert list(matches("pac z ai".split())) == [(9607,"67v.02",18),(9647,"258v.01",20)]
    assert a["132v.15"][12:17] == "b n Q n gad".split()
    assert a["132v.16"][4:9] == "Z g # B 4".split()
    assert a["133v.25"][9:14] == b["133v.25"][9:14] == "gel ao m b n".split()
    assert rows(9607)["67v.04"][8:12] == "m Z b n".split()
    assert a["133v.19"][17:20] == ["veg","nog","xig"] and "nog" not in b["133v.19"]
    march = keyed("R9593_signs.txt", "")
    assert march["27v.18"][6:9] == ["veg","nog","xig"]
    assert march["27v.19"][-4:] == ["ca","ꝫ","ce","pol+s"]
    assert a["133v.22"] == b["133v.22"]
    assert a["133v.22"][8:12] == "gam yag sec xig".split()
    for t in (a,b):
        assert t["133v.15"][11:14] == ["xig","cid","xig"]
        assert t["133v.20"][-8:-3] == "xig cag Z ceg suf".split()
        assert t["134r.04"][-4:] + t["134r.05"][:4] == "# g ta muf vuc g da Z".split()
        assert t["134r.10"][-8:-2] == "gel q t4 ai & n".split()
    assert a["132r.10"][12] == b["133v.04"][-1] == "bic"
    assert b["132r.10"][12] == a["133v.04"][-1] == "vic"
    assert b["134r.05"][18] == a["134r.05"][18] == "bic"
    assert a["134r.08"][-4:] == ["bil","vuc","dal","Q"]
    assert b["134r.08"][-4:] == ["vil","vuc","dal","Q"]
    for span, word, changes in [
        (a["132v.15"][:12], "delaperdidadelodi", {6:"d",11:"d"}),
        (b["132v.15"][12:18], "llamaseel", {1:"ll",3:"m"}),
        (b["132v.16"][:10], "rodelacrosees", {}),
        (a["133v.25"][9:14], "sobrepulla", {4:"ll"}),
        (a["134r.04"][-4:]+a["134r.05"][:2], "oyespartidoy", {}),
        (a["134r.05"][-4:]+a["134r.06"][:2], "socorro", {4:"o",5:"rr"}),
        (b["134r.08"][-4:-1], "enbiadoun", {}),
        (a["134r.10"][-8:-2], "sobretnina", {}),
    ]:
        rest = word
        for i, token in enumerate(span, 1):
            options = letters(LOT2, token) if token in LOT2 else [key[token].split()[0]]
            if i in changes:
                options = [changes[i]]
            part = next((s for s in options if rest.startswith(s)), None)
            assert part, (word, i, rest, token, options)
            rest = rest[len(part):]
        assert not rest, (word, rest)
        print(*span, "=", word, changes)
    for code in ("bic","bil","da","cid","nog","sec","cag","ceg"):
        print(code, list(matches([code])))
    # Stop the hypothetical continuous series before the known word cig.
    seq = ["c"+v+s for s in ("","b","d","f","g") for v in "aeiou"]
    trial = dict(zip(seq[:seq.index("cig")], range(10,32)))
    assert key["cig"] == "ya"
    for tok, val, roman in [("cab",15,"xv"),("cad",20,"xx"),("cef",26,"xxvi"),("cif",27,"xxvii")]:
        assert trial[tok] == val and key[tok].split()[0] == roman
    assert trial["cid"] == 22 and trial["cag"] == 30 and trial["ceg"] == 31
    print("Conditional only", trial)
    assert "pac`+s `cag" in (BASE/"edition/r9635_f20r.md").read_text()
    assert "19 xx mil ducados luego" in (BASE/"R9635_decifrado_f22r.txt").read_text()
    print("R9635 f.20r.22 conflicts with interpolation", trial["cag"], "vs 20")


if __name__ == "__main__":
    check()
    original = (HERE/"R9610_bergamo.txt").read_text()
    revised = original
    for ref, (old, new) in EDITS.items():
        line, = [s for s in revised.splitlines() if s.startswith(ref+" ")]
        assert line.count(old) == 1, ref
        revised = revised.replace(line, line.replace(old, new))
    assert [s.split()[0] for s in revised.splitlines()] == list(rows(9610))
    print("angle groups", [len(re.findall(r"<[^>]+>", s)) for s in (original,revised)])
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(revised)
    else:
        assert revised == (HERE/"R9610_lodi.txt").read_text()
