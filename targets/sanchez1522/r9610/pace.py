"""Audit selected spans of the October dispatch and two November place names."""
from pathlib import Path
import sys
from cremona import BASE, HERE, LOT3, letters
from savoy import matches, rows

# One whitespace-separated item per sign, slash for a word break inside a row.
# A dash is an omitted group. Positions include nulls and cancellations.
SPANS = """
139r.01 15 g a l e r a s
139r.02 7 a f l i g i do s / y / ahun / lo s / que / g o
139r.03 1 v i e r n a n / di g a n / publica mente
139r.04 10 toda v i a / esta n
139r.05 9 t o q u a / se / d u e l en / de / lo s / del
139r.06 1 govierno
139r.07 6 o q u a s i / todo s / dize n
139r.10 19 l es / r o
139r.11 1 n p i a / la / f e / en / esto / de / la s / g a l e r a s
139r.14 12 p o c o s
139r.15 1 habla r / ni / de s c u b r i r / se / de / mi / opinion / el / de t e
139r.16 1 n e r / la s / g a l e r a s / en / Inglaterra
139r.18 1 ni / por / v i r t u d / no / v e o / en / el l os / se n
139r.19 1 y a l es / de / ninguna / de / esta s / do s / cosa s / habla n / publica mente / ahun
139r.20 1 no / lo s / del / govierno / mal / en / el / Rey_de_Inglaterra
139r.22 10 que / lo / p r o v e y e s en
139r.23 6 a / noticia / de / su / rey / l e / de s p l a
139r.24 1 z e r i a / y
139r.25 1 con t en c i o n / de / quien / t e n i a / mejor / f e / su / rey / o
139r.26 1 el l os / y / que / su / rey / e r a / t a n / s a b i o / y / t a n
139r.27 1 p o de r o s o / que / con / la s / a r m a s / y / con / razon es / l es
139v.01 1 mostra r i a / que / t e n i a / t a n / buen a / f e / como / el l os
139v.02 8 di x o
139v.03 21 t e n e r
139v.04 1 la s / l e n g u a s / de / la s / - / gente s / ni / del / v u l g o
139v.05 1 p e r o / que / n o n b r a s e / particular mente / algun o / que / el l os
139v.06 1 l e / c a s t i g a r i a n / de / manera / que / se r i a / en x en
139v.07 1 p l o / a / otro s / di x o / mas
139v.09 1 lo s / principe s / c r i s t i a no s
139v.11 7 la / c r i s t i a n da d / que / mi r a s en
139v.12 1 si / esto / e r a / f e / y / si / e r a / mas / p r o p i o / r o n
139v.13 1 p e r
139v.14 1 muy / gran / m e n t i r a / y / que / si / su p i e s en / quien / de
139v.15 1 z i a / t a l
139v.16 1 no / t e m i a n / a / nadie / tanto / como / al / turco
139v.16 18 di x e
139v.21 8 la / particular - i da d / no / e / p o
139v.22 1 d i do / s a b e r
139v.25 3 en b i o / de / Genova / aqui / un / criado / ll a m a do
139v.27 3 e x p l i c o / me / que / visto / el / mucho / gasto
140r.01 1 el / se r e ni s i m o
140r.05 2 a f l o x a r
140r.05 9 de / la / guarda / y / gasto
140r.12 1 a r m a da / de / Genova / se / p o d r i a / t o m a r
140r.14 11 t o m a do s / de / la / mesma / t i e rr a
140r.16 23 m a
140r.17 1 y o r es / c i m i en t o s
140v.09 18 di x e
140v.13 13 por / su / m a no
140v.15 3 esta / m a t e r i a
140v.16 11 a c u e r do / p e r o / alla / v - e
140v.17 1 do s / d i f i c u l t a de s
140v.19 1 p r o p o n e r / a / su / rey / n u e v - o s / gasto s
140v.20 7 t o m a do / a / mal
140v.21 6 di x e l e
140v.22 1 de / t o m a r / a / bien
140v.22 21 n u e - v - o s
140v.23 1 gasto s / antes / menos / gasto s
140v.28 5 di x o
141r.10 15 de / m o m en t o
"""


def audit():
    first = rows(9640)
    alt = (BASE/"dudout/R9640_signs_pass2_fable.txt").read_text()
    second = {s.split()[0]:s.split()[1:] for s in alt.splitlines() if s.startswith("139")}
    pairs = [(ref,i+1) for ref,seq in first.items() for i in range(len(seq)-1)
             if seq[i:i+2]==["Q?","#"]]
    assert pairs == [("139r.03",1), ("139r.18",3), ("139v.04",18),
                     ("140v.16",22), ("140v.19",15), ("140v.22",25)]
    assert all(second[ref][i-1]=="Utt?" for ref,i in pairs[:3])
    assert all(first[ref][i-1]=="P?" for ref,i in
               [("139r.11",16), ("139r.16",2), ("139r.23",12)])
    key = {}
    for name in ("key_codes.tsv","r9610/court.tsv","r9610/titles.tsv"):
        for s in (BASE/name).read_text().splitlines():
            if "\t" in s:
                code, value = s.split("\t")[:2]
                key[code] = value.split(" [")[0].replace(" ","_")
    assert list(matches(["sob"])) == [(9640,"139v.25",8),(9640,"140r.12",7)]
    nov = (BASE/"R9653_cipher.txt").read_text().splitlines()
    assert [(s[:3],s.split().index("sob")) for s in nov if s.startswith(("11a","12a"))] == [("11a",5),("12a",7)]
    assert sum(s.count("vog sob") for s in nov) == 2
    output = ["pass\trow\tstart\tend\tsigns\ttrial\toutside_tables"]
    seen = set()
    joined = []
    tracked = {"xo": {}, "cf?": {}, "seb": {}}
    for span in SPANS.strip().splitlines():
        ref, start, rest = span.split(" ",2)
        i = int(start)-1
        proposed = [s for s in rest.split() if s!="/"]
        seq = second.get(ref, first[ref])[i:i+len(proposed)]
        assert len(seq)==len(proposed), (ref,seq,proposed)
        extra = []
        for pos,(sign,value) in enumerate(zip(seq,proposed),i+1):
            if sign=="Q?" and value=="v":
                assert first[ref][pos]=="#" and proposed[pos-i]=="-"
                joined.append((ref,pos))
            if sign in tracked:
                tracked[sign][ref,pos] = value
            if sign=="Utt?":
                assert value=="v"
                seen.add((ref,pos))
            options = letters(LOT3,sign) if sign in LOT3 else [key.get(sign)]
            if value not in options:
                extra.append(f"{pos}:{sign}={value}")
        print(ref, " ".join(seq), "=>",rest.replace(" ","").replace("/"," "), *extra)
        output.append("\t".join([str(2 if ref in second else 1),ref,start,str(i+len(seq)),
                                 " ".join(seq),rest," ".join(extra) or "."]))
    assert joined == pairs[3:]
    assert seen == {(ref,i) for ref,tokens in second.items() for i,t in enumerate(tokens,1)
                    if t=="Utt?"} and len(seen)==5
    for label, hits in tracked.items():
        expected = {(ref,i) for ref,tokens in {**first,**second}.items()
                    for i,t in enumerate(tokens,1) if t==label}
        assert set(hits)==expected, (label,expected-set(hits),set(hits)-expected)
        print(label, {v:list(hits.values()).count(v) for v in sorted(set(hits.values()))})
    assert set(tracked["cf?"].values())=={"e"}
    assert set(tracked["seb"].values())=={"gasto"}
    assert sorted(tracked["xo"].values())==["m"]*14+["x"]*9
    return "\n".join(output)+"\n"


if __name__=="__main__":
    result = audit()
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(result)
    else:
        assert result==(HERE/"pace.tsv").read_text()
