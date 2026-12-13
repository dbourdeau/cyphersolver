"""Align the 20 November cipher, then test the date pattern across dispatches."""
from pathlib import Path
import re
import sys
from collections import Counter
from itertools import combinations, combinations_with_replacement
from enclosure import BASE, HERE, keyed
from replay import rows
from savoy import matches

# Each space delimits one token. Slashes divide words within the line.
# Lower-case strings in angle brackets preserve unresolved groups.
TRIAL = """
299r.01 - - - / es t e / embaxa do r / y / ahun / la / señor i a / t i e n en
299r.02 carta s / de / francia / de / xxvi / y / xxvii / del / passa do / de / s a n g e r
299v.01 m a n / alli / esta v a / el / Rey_de_Francia / b r a v s a / toda v i a / es t e / embaxa
299v.02 do r / de / veni r / frances es / en / Italia / y / dize / que / passa n do / lo s / i
299v.03 n g l e se s / a / su / t i e rr a / se / p e r d i e r o n / do s
299v.04 n a os / dello s / en / la / <xug> / y / lo s / otro s / d i e r o n / a
299v.05 t r a v es / en / b r e t a n y a / y / que / ha n / se y do / muerto s / alli
299v.06 n u e v a s / si n / f u n d a m en t o / y / de / la s / m en t i
299v.07 r a s / que / <zi> n / publica r / - - - / de / g e r o ni m o / Adorno / lo
299v.08 que / se / es / que / me / escrive / el / señor / p r o t n r o / en / carta / de / xii / de[l]
299v.09 presente / que / el / d i a / si g u i en t e / <qef> / es p e r a <stain>
299v.10 alli / y / que / se / <ſ> u u <Ꝁo> / de t e ni do / tanto / por / es p e y r a
299v.11 llega s e / en / Genova / do n / I o a n / M a n u el / el / qual / llego
299v.12 a / lo s / diez / alli / en / Genova / - - -
"""
SIGNS = {
    "n":"a", "4":"e", "∂":"e", "ꞔ":"e", "#":"o", "ǂ#":"uv", "g#":"uv",
    "a4":"i", "&":"n", "ẗ4":"n", "∝":"m", "ꞵ":"rr", "ɡ":"r", "⊥":"r",
    "8":"r", "∞":"g", "3":"d", "q":"t", "Lo":"st", "Ꝁo":"st", "♀":"s",
    "ƀ":"b", "P":"f", "m":"u", "9":"l", "ao":"p", "g":"y", "‖":"-",
}
PROPOSALS = {"ref":"Italia", "nu":"muerto", "zub":"Adorno", "tac":"escrive",
             "çi":"xii", "xe":"de[l]", "lud":"presente", "feb":"tanto",
             "sob":"Genova", "pe":"llego", "ca":"diez"}


def source():
    result = {}
    face = None
    for line in (BASE/"R9653_cipher.txt").read_text().splitlines():
        if line.startswith("==== f. "):
            face = line.split()[2].rstrip(",")
        if re.match(r"^ *\d+a ",line):
            ref, *seq = line.replace("[gad, written above]", "gad").split()
            result[f"{face}.{int(ref[:-1]):02}"] = seq
    assert len(result)==14 and sum(map(len,result.values()))==284
    return result


def align(src):
    key = {}
    for s in (BASE/"key_codes.tsv").read_text().splitlines()[1:]:
        code, plain = s.split("\t")[:2]
        key[code] = plain.split(" [")[0].replace(" ","_")
    key.update(zid="ahun",gub="señor",suf="ha")
    used = Counter()
    out = ["row\tsigns\talignment\tjoined\ttrial_codes_and_gaps"]
    for line in TRIAL.strip().splitlines():
        ref, text = line.split(" ",1)
        parts = [v for v in text.split() if v!="/"]
        assert len(src[ref])==len(parts), (ref,src[ref],parts)
        notes = []
        for pos,(token,value) in enumerate(zip(src[ref],parts),1):
            if value.startswith("<"):
                assert value == "<"+token+">" or (token,value)==("ꝛ[stain]","<stain>")
            elif token in PROPOSALS:
                assert value==PROPOSALS[token]
                used[token]+=1
            elif token in SIGNS:
                assert value.lower() in (("rr",) if token=="ꞵ" else tuple(SIGNS[token])), (token,value)
                continue
            else:
                assert key.get(token)==value,(token,value,key.get(token))
                continue
            notes.append(f"{pos}:{token}={value}")
        joined = " ".join(text.replace(" ","").replace("/"," ").replace("-","").split())
        for guess in ("muertos","escrive","xii","de[l]"):
            joined = re.sub(r"(?<!\S)"+re.escape(guess)+r"(?!\S)", "[?"+guess+"]",joined)
        out.append("\t".join([ref," ".join(src[ref]),text,joined," ".join(notes) or "."]))
        print(ref,joined)
    assert list(src)==[s.split("\t")[0] for s in out[1:]]
    assert used==Counter(list(PROPOSALS)+["sob"])
    return "\n".join(out)+"\n"


def check(src):
    assert src["299v.11"][-3:]+src["299v.12"][:7]=="veg lul pe n pac ♀ ca zug vog sob".split()
    assert src["299v.08"][-3:]+src["299v.09"][:1]=="xig çi xe lud".split()
    assert src["299v.05"][-9:]=="ho suf ẗ4 gad g vuc nu ♀ zug".split()
    for second in (False,True):
        june = rows(9610,second)
        assert "zem pe Z caf" in " ".join(june["133r.22"])
        assert all("cu pol" in " ".join(june[r]) for r in ("133v.04","133v.27"))
    court = (BASE/"R9613_decifrado_f206.txt").read_text()
    for ref, text in [("209v.02","hame sido certificado"),("210r.04","me ha sydo referido")]:
        assert rows(9614)[ref][-3:]==["gad","gp","vuc"] and text in court
    assert "74 y ^doze^ mil" in court
    assert rows(9614)["209v.23"][16:18]==["ci","pol"]
    assert rows(9614)["210r.22"][:5]=="Z cu xel mog vuc".split()
    assert rows(9640)["141r.10"][2:4]==["xel","lud"]
    assert "ca ꝫ ce" in " ".join(keyed("R9593_signs.txt","")["27v.19"])
    assert rows(9607)["65r.01"][-4:]==["ce","xel","lud","hug"]
    assert "ped xig ca pol" in " ".join(rows(9607)["66r.13"])
    assert list(matches(["pe"]))==[(9610,"133r.22",14)]
    assert len(list(matches(["tac"])))==5
    for label in ("pe","ca","ce","ci","co","cu","cab","sob","tac","lud"):
        print(label,list(matches([label])))
    assert "`ped` `xig` `cab` pol-9 `vud`+s" in (BASE/"edition/r9635_f20r.md").read_text()
    assert "mas de xv mil ducados" in (BASE/"R9635_decifrado_f22r.txt").read_text()
    assert rows(9607)["67r.27"][5:11]=="yeh Q xig co Z cud".split()
    assert rows(9640)["140r.07"][10:15]=="cab pol q rac Q".split()
    assert rows(9614)["209v.17"][2:10]=="b g n b m ⊥ n Yo".split()
    assert "braburas acostumbradas" in court
    # Independent historical input, Marin nos. 104 and 105. Same informant.
    arrival = 9 + 1
    for mode, choices in (("strict", combinations), ("ties", combinations_with_replacement)):
        fits = [v for v in choices(range(arrival,16),6)
                if v[0]==arrival and v[2]==12 and v[5]==15]
        print(mode, len(fits), "possible cu", sorted({v[4] for v in fits}))
        if mode=="strict":
            assert fits==[(10,11,12,13,14,15)]
        else:
            assert {v[4] for v in fits}=={12,13,14,15}


if __name__=="__main__":
    src = source()
    check(src)
    output = align(src)
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(output)
    else:
        assert output==(HERE/"genoa.tsv").read_text()
