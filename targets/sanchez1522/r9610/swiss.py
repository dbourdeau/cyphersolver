"""Test the debt paragraph and audit gim and feb without changing the key."""
from pathlib import Path
import re
import sys
from savoy import BASE, HERE, LOT2, letters, matches, rows

EDITS = {
    "67r.16": ("<rviero>", "{quiero†}"),
    "67r.17": ("suyos", "{suyços†}"),
    "67r.18": ("<serpada>dos se <dvn> dizen <rvi> si <erone>",
               "{ser} {pagados†}, {segun†} dizen, {quisieron†} {e}"),
    "67r.19": ("{y}es <hizvxdt> en una obligacion",
               "{les†} {hiziesen†} una {obligacion†}"),
    "67r.20": ("<ddv>da", "{deuda}"),
    "67r.21": ("<orvi> si <dt> <feb> <serna> mas <dificvrrad> por que <rdrna>",
               "{o} {quisies[e]†}, {tanto} {terna} mas {dificultad†} por que {terna†}"),
    "67r.22": ("<padar>", "{pagar†}"),
}


def check():
    m = rows(9607)
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    feb = (BASE/"edition/r9635_f20r.md").read_text()
    assert "`deg` `ho` `feb`" in feb
    court = (BASE/"R9635_decifrado_f22r.txt").read_text()
    assert "tanto tardavan" in court and "todos los suyos" in court
    assert "[?sus pagos]" in (BASE/"R9613_decifrado_f206.txt").read_text()
    assert list(matches(["gim"])) == [(9607,"67r.17",10), (9610,"133r.19",20),
                                      (9614,"209v.24",16), (9647,"257r.13",13)]
    march = [s for s in (BASE/"R9593_signs.txt").read_text().splitlines() if "gim" in s.split()]
    assert [s.split()[0] for s in march] == ["27v.13","27v.15","27v.18","27v.20"]
    print(*march, sep="\n")
    assert list(matches(["feb"])) == [(9607,"67r.21",8), (9640,"139v.16",10)]
    for code in ("gim","feb"):
        for n,ref,pos in matches([code]):
            print(n,ref,pos,*rows(n)[ref])
    assert rows(9610,True)["133r.19"][-5:] == "pol gim ho xig t4".split()
    assert "nad feb yon zud fen" in (BASE/"dudout/R9640_signs_pass2_fable.txt").read_text()

    def test(seq, expected, exceptions=None):
        parts = expected.split()
        assert len(parts) == len(seq), (seq, parts)
        changes = {}
        for i, (t, p) in enumerate(zip(seq, parts)):
            choices = letters(LOT2, t) if t in LOT2 else [key.get(t)]
            if p not in choices:
                changes[i] = (t, p)
        assert changes == (exceptions or {}), (seq, changes)
        print(*seq, "=>", "".join(parts).replace("-",""), changes)

    a,b,c,d,e,f,h = (m["67r.%02d"%k] for k in range(16,23))
    test(a[16:22], "q u i e r o", {0:("g","q")})
    test(b[10:15], "se parti e s en", {3:("Lo","s")})
    test(c[2:16], "se r p a g a do s se g u n dize n", {4:("oo","g"),9:("oo","g")})
    test(c[16:], "q u i si e r o n e", {0:("g","q")})
    test(d[:9], "h i z i - e r o n", {3:("m","i"),4:("o","-")})
    test(d[12:22], "l es h i z i - e s en",
         {0:("g","l"),5:("m","i"),6:("o","-"),8:("Lo","s")})
    test(d[22:], "un a obliga c i o n", {5:("P","o")})
    test(e[:7], "de d e u da de dinero")
    test(e[15:], "h o u i e s e", {5:("Lo","s")})
    test(f[:8], "o q u i si e s tanto", {1:("g","q"),6:("Lo","s"),7:("feb","tanto")})
    test(f[8:14], "t e r n a mas")
    test(f[14:23], "di f i c u l t a d", {5:("g","l"),6:("g","t")})
    test(f[23:]+h[:7], "por que t e r n a mas que p a g a r", {2:("g","t"),11:("oo","g")})


if __name__ == "__main__":
    check()
    original = (HERE/"R9607_ispruc.txt").read_text()
    revised = original
    for ref, (old, new) in EDITS.items():
        line, = [s for s in revised.splitlines() if s.startswith(ref+" ")]
        assert line.count(old) == 1
        revised = revised.replace(line, line.replace(old, new))
    assert [s.split()[0] for s in original.splitlines()] == [s.split()[0] for s in revised.splitlines()]
    print(len(original.splitlines()), "rows, angle groups", [len(re.findall(r"<[^>]+>", s)) for s in (original, revised)])
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(revised)
    else:
        assert (HERE/"R9607_swiss.txt").read_text() == revised
