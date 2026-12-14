"""Check Clisa against the frozen lot-3 alternatives and align two reports."""
from pathlib import Path
from itertools import product
from tempfile import TemporaryDirectory
import sys
from cremona import LOT3, letters
from savoy import BASE, HERE, matches, rows
from titles import trial

EDITS = {
    "209r.07": ("con la", "con la {limitacio-†}"),
    "209r.08": ("<tisistacion> honesta", "{n} {honesta†}"),
    "209v.27": ("{licencia}", "{licencia-}"),
    "209v.28": ("<do>", "{do}"),
    "210r.01": ("<citta>", "{Clisa†}"),
    "210r.20": ("{le} escrevi", "{le} {escrevio†}"),
    "210r.21": ("<haviste>", "{havisse}"),
    "210r.25": ("<sobichtate> a estos <ter> {respondiesen†}",
                "{solicitase†} a estos {le†} {respondiesen†}"),
    "210r.26": ("<recto>", "{recto[r]†}"),
    "210v.03": ("<deternia>", "{deternia}"),
    "210v.05": ("<rmientres>", "{y} {mientres}"),
    "258v.23": ("<hi(s|t)(m|r)al>", "{misma†} {y†}"),
    "258v.25": ("<hizvxet(f|s)> <dec(s|t)a(r|y)era>","{hiziese†} {declarar†} {a}"),
    "258v.24": ("esto {se} <(r|y)esponciero>", "{estos} {le†} {respondiero[n]†}"),
}


def check():
    j, nov = rows(9614), rows(9647)
    court = (BASE/"R9613_decifrado_f206.txt").read_text()
    assert "los de Rodas se de\n78 fiende valientemente y con daño de los turcos" in court
    assert "fuesse para offension con la limitacion" in court
    assert "que solicitasse a estos le respondiessen" in court
    assert "e yo avise a v. mad. no curare" in court
    assert "se deternia cinco dias en Mantua" in court
    assert "q→l" in (BASE/"dudout/R9614_reading.txt").read_text()
    assert "Lo→s" in (BASE/"dudout/R9614_reading.txt").read_text()
    plate = (BASE/"dudout/sign_check_2511/places.tsv").read_text()
    assert [int(x.split("\t")[1]) for x in plate.splitlines() if x.startswith("210r.01\t")] == [15,22]
    name = j["210r.01"][1:6]
    assert name == "z q ai Lo n".split()
    assert list(matches(name)) == [(9614,"210r.01",2)]
    opts = [letters(LOT3,t) for t in name]
    print("literal forms", *("".join(v) for v in product(*opts)))
    extra = {"q":"l","Lo":"s"}
    expanded = [list(xs)+([extra[t]] if t in extra else []) for t,xs in zip(name,opts)]
    forms = {"".join(v) for v in product(*expanded)}
    print("with q as l and Lo as s", *sorted(forms))
    assert len(forms) == 6 and "clisa" in forms
    for candidate, count in [("clisa",2),("rodas",5),("citta",2)]:
        misses = [(i,t,c) for i,(t,choices,c) in enumerate(zip(name,opts,candidate),2) if c not in choices]
        print(candidate, misses)
        assert len(misses) == count
    assert "rodas" not in forms and "citta" not in forms
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    def test(seq, target, exceptions=None):
        parts = target.split()
        assert len(parts) == len(seq), (seq,parts)
        found = {}
        for i,(t,p) in enumerate(zip(seq,parts)):
            choices = letters(LOT3,t) if t in LOT3 else [key.get(t)]
            if p not in choices:
                found[i] = (t,p)
        assert found == (exceptions or {}), (seq,found)
        print(*seq, "=>", "".join(parts), found)
    test(j["209r.07"][4:7],"fue s e",{1:("Lo","s")})
    test(j["209r.07"][11:]+j["209r.08"][:2],"l i m i t a c i o - n",{0:("q","l"),2:("Q","m"),9:("#","-")})
    test(j["209v.27"][-8:]+j["209v.28"][:1],"l i c e n c i a do")
    test(j["209v.28"][-2:]+j["210r.01"][:1],"lo s de")
    test(j["210r.01"][6:]+j["210r.02"][:9],"se de f i en de n u a l i e n t e mente y con da n y o de lo s turco s")
    assert list(matches("g 4 z Yo # g".split())) == [(9614,"210r.19",16),(9614,"210r.23",2)]
    assert j["210r.26"][5:11] == "g 4 z Yo # |".split()
    test(j["210r.20"][16:20],"l e escrevi o",{3:("P","o")})
    test(j["210r.21"][14:18],"haui s s e")
    assert j["210r.22"][:5] == "Z cu xel mog vuc".split()
    assert list(matches(["cu"])) == [(9610,"133v.04",9),(9610,"133v.27",19),(9614,"210r.22",2)]
    test(j["210r.25"][1:11],"s o l i c i t a s e",{2:("b","l"),5:("mo","i"),8:("Lo","s")})
    test(j["210r.25"][14:],"l e r es p o n di e s en",{0:("q","l"),9:("Lo","s")})
    assert list(matches("q 3 g ta ao # &".split())) == [(9614,"210r.25",15),(9647,"258v.24",12)]
    test(nov["258v.23"][-6:],"m i s m a y",{0:("X","m"),5:("9","y")})
    test(nov["258v.25"][1:17],"h i z i - e s e de c l a r a r a",
         {3:("m","i"),4:("o","-"),6:("Lo","s"),7:("P?","e"),10:("q","l"),13:("4","a")})
    test(nov["258v.24"][9:],"esto s l e r es p o n d i e r o",{2:("q","l"),9:("z","d")})
    test(j["210v.03"][:8],"se de t e r n i a")
    test(j["210v.05"][9:16],"y m i en t r es")


def build(folder):
    trial(folder)
    lines = []
    for num,first,last in [(9614,"209r.07","209r.08"),(9614,"209v.26","210r.03"),
                           (9614,"210r.18","210v.06"),(9647,"258v.23","258v.25")]:
        source = (folder/f"R{num}_extended.txt").read_text().splitlines()
        selected = [s for s in source if first <= s.split()[0] <= last]
        assert selected[0].startswith(first+" ") and selected[-1].startswith(last+" ")
        lines.extend(selected)
    for ref,(before,after) in EDITS.items():
        i, = [i for i,s in enumerate(lines) if s.startswith(ref+" ")]
        assert lines[i].count(before)==1,ref
        lines[i]=lines[i].replace(before,after)
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    check()
    with TemporaryDirectory() as td:
        result = build(Path(td))
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(result)
    else:
        assert result == (HERE/"klis_trial.txt").read_text()
