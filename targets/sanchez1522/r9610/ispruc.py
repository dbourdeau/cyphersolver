"""Compare May warning destinations and all three bolv- spellings."""
from pathlib import Path
import sys
import re
from savoy import BASE, HERE, LOT2, letters, matches, rows


def check():
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    m = rows(9607)
    def test(seq, expected, overrides=None):
        # Positions are zero-based within the displayed sequence.
        parts = expected.split()
        assert len(parts) == len(seq), (seq, parts)
        changes = {}
        for i, (t, p) in enumerate(zip(seq, parts)):
            choices = letters(LOT2, t) if t in LOT2 else [key.get(t)]
            if p not in choices:
                changes[i] = (t, p)
        assert changes == (overrides or {}), (seq, changes)
        print(*seq, "=>", "".join(parts), changes)
    a,b,c,d,e,f,h,i,j = (m["66r.%02d"%k] for k in range(1,10))
    test(a[-4:]+b[:9], "t e n i a n n u e v - a s",
         {2:("4","n"),9:("g","v"),10:("#","-")})
    test(c[7:12], "b o s n a")
    test(c[12:20], "b o l u i a n a", {2:("g","l")})
    test(d[6:9], "fue s e", {1:("Lo","s")})
    test(f[5:14], "a p e r c i b a n")
    test(d[10:17], "b o l u e r a", {2:("g","l")})
    test(m["66v.03"][-5:]+m["66v.04"][:5], "b o l u e r i a n a", {2:("g","l")})
    test(e[:11], "p o s t a do y haui s o dello")
    test(e[14:21], "r e g e n t es", {1:("ai","e"),2:("oo","g"),5:("g","t")})
    test(e[-3:]+f[:3], "i s p r u c")
    test(f[-5:], "no ha(s) ll e n", {2:("b","ll")})
    test(h[11:15], "escrevi r e a")
    test(h[15:21], "t r i e s t", {0:("g","t"),4:("g","s")})
    test(h[21:]+i[:5], "y a g o r i c i a", {2:("oo","g")})
    test(j[8:20], "la en c a m i n a r i a y")
    for code in ("vug", "bum", "nug"):
        print(code, list(matches([code])))


EDITS = {
    "66r.01": ("<sdei>-", "{teni-†}"),
    "66r.02": ("<annveroas>", "{an} {nuevas†}"),
    "66r.03": ("<bosnaborviana>", "{Bosna} {bolvian†} {a}"),
    "66r.04": ("fue te para <borvdra> estas {tierras} con <bum>-",
               "{fuese†} para {bolver†} {a} estas {tierras}. Con <bum>"),
    "66r.05": ("<possa>do {y} havi<so> dello a los <riddnr>es de <isp>-",
               "{posta} {doy} {haviso} dello a los {regentes†} de {Isp-}"),
    "66r.06": ("<rva> para que {apercibian} las {tierras}; no ha <ben>",
               "{ruc} para que {aperciban} las {tierras} {y} no {hallen†}"),
    "66r.07": ("lo escrevi <rearriersrado>", "lo {escrevire} {a} {Triest†} {y} {a} {Go-†}"),
    "66r.08": ("<ricia> con el {primero}. Yo {y}es", "{ricia} con el {primero}. Yo {les†}"),
    "66r.09": ("<nug> señor, que el la en <caminariar>, que <hovi>-",
               "{nuestro†} señor, que el la {encaminaria} {y} que {hovi-}"),
    "66v.03": ("<borvd>-", "{bolve-†}"),
    "66v.04": ("<riana>", "{rian} {a}"),
}

if __name__ == "__main__":
    check()
    original = (HERE/"R9607_corfu.txt").read_text()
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
        assert (HERE/"R9607_ispruc.txt").read_text() == revised
