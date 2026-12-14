"""Enumerate reciprocal English keyword alphabets with a familywise null."""
import csv
import json
import re
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
from hashlib import sha256
import io

def checked(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Unexpected input digest for {path}")
    return path


def check_table(name, stream):
    if stream.getvalue() != (HERE / name).read_text():
        raise ValueError(f"{name} differs from this run")
    print(name, "reproduced")


ALPHABET = "abcdefghijklmnopqrstuvwxyz"
MODES = (ALPHABET, ALPHABET.replace("j", ""))
EXTRAS = "honesty majesty malisudan ferasudan khartoum cairo dawa wingate kitchener chermside fraser railhead egypt egyptian sudan sudanese slatin phipps stack hewison wilson sagar tok ar tokar aglossa fistularia".split()


def normalize(word, alphabet):
    return word if "j" in alphabet else word.replace("j", "i")


def key(word, alphabet):
    sequence = "".join(dict.fromkeys(normalize(word, alphabet)+alphabet))
    pairs = dict(zip(sequence, sequence[::-1]))
    return bytes(ord(pairs[letter if letter in alphabet else "i"])-97 for letter in ALPHABET)


def diagnostic_key(word, alphabet):
    return {a:chr(b+97) for a,b in zip(ALPHABET,key(word,alphabet))}


def encode(text):
    return np.frombuffer(text.encode("ascii"),dtype=np.uint8)-97


def display(row):
    return bytes(row+97).decode("ascii")


def model_table(frequency):
    data = json.loads(frequency.read_text())
    model = np.full(26**4,data["floor"],dtype=np.float32)
    for gram,value in data["q"].items():
        if len(gram)==4 and all("A"<=c<="Z" for c in gram):
            number = 0
            for c in gram:
                number = number*26 + ord(c)-65
            model[number] = value
    return model


def scores(wire, keys, model):
    values=keys[:,wire].astype(np.int32)
    lookup = ((values[:,:-3]*26+values[:,1:-2])*26+values[:,2:-1])*26+values[:,3:]
    return model[lookup].mean(axis=1)


def collect(english):
    words = sorted({w for source in ("web2","propernames") for w in (english/source).read_text(errors="replace").lower().split() if re.fullmatch("[a-z]+",w)} | set(EXTRAS))
    unique = {}
    for alphabet in MODES:
        for word in words:
            raw = key(word,alphabet)
            if raw in unique:
                if len(unique[raw]) < 15 or word in EXTRAS:
                    unique[raw].append((len(alphabet),word))
            else:
                unique[raw]=[(len(alphabet),word)]
    return words, unique


def main():
    if len(sys.argv) < 3:
        raise SystemExit("usage: search.py DICT_DIRECTORY QUADGRAM_JSON [--controls]")
    english = Path(sys.argv[1])
    checked(english / "web2", "be41ad97963bf8dabedd5871d5d691596175269d540956b0f9965a885c2bbab9")
    checked(english / "propernames", "626d634b40b1ad9257d0e4f16e155ea87d258dd458e9ccf94fb84bb1b63e585a")
    frequency = checked(Path(sys.argv[2]), "f13c7d69415b0b12816664c9457b9896e3d40854ccc1c6451b82b8be75c8754e")
    words,unique=collect(english)
    primary=list(unique)
    keys=np.frombuffer(b"".join(primary),dtype=np.uint8).reshape(-1,26)
    model=model_table(frequency)
    with (HERE / "failed-may.tsv").open() as source:
        target = [r["cipher"] for r in csv.DictReader(source,delimiter="\t")]
    july="rtxsuvtuptvexwguzxtrurxrp"
    synthetic = [("honesty-25","instructionsalreadygivenb",MODES[1], "honesty"),
                 ("majesty-26","obtainauthorityfromtheoff",MODES[0], "majesty")]
    controls = [(name,display(np.frombuffer(key(keyword,mode),dtype=np.uint8)[encode(plain)]),mode,keyword,plain)
                for name,plain,mode,keyword in synthetic]
    controls.append(("railhead-native",july,MODES[1],"honesty","trousersarevongshortstota"))
    assert all(len(x)==25 for x in target) and all(len(x[1])==25 for x in controls)
    print(f"{len(words)} keywords, {len(unique)} distinct alphabets; {sum(25 in {m for m,w in r} for r in unique.values())} IJ and {sum(26 in {m for m,w in r} for r in unique.values())} full.",flush=True)
    with io.StringIO() as sink, io.StringIO() as control:
        out=csv.writer(sink,delimiter="\t",lineterminator="\n")
        known=csv.writer(control,delimiter="\t",lineterminator="\n")
        out.writerow(("wire","rank","score","dictionary_aliases","projection"))
        known.writerow(("wire","mode","key","rank","score","projected","reference","same_positions"))
        observed=-float("inf")
        for name,wire,mode,keyword,reference in [(f"target-{i}",x,"","","") for i,x in enumerate(target,1)]+controls:
            inp=encode(wire)
            values=scores(inp,keys,model)
            winners=np.argsort(-values,kind="stable")[:100]
            for number,index in enumerate(winners,1):
                names=",".join(f"{m}:{w}" for m,w in unique[primary[index]])
                out.writerow((name,number,f"{values[index]:.8f}",names,display(keys[index,inp])))
            if name.startswith("target"):
                observed=max(observed,float(max(values)))
                modes=[(m,w) for m in MODES for w in ("honesty","majesty")]
            else:
                modes=[(mode,keyword)]
            for m,w in modes:
                index=primary.index(key(w,m))
                projection=display(keys[index,inp])
                same=sum(a==b for a,b in zip(projection,reference))
                known.writerow((name,len(m),w,1+np.count_nonzero(values>values[index]),f"{values[index]:.8f}",projection,reference,same))
        check_table("RANKED.tsv",sink)
        check_table("CONTROL.tsv",control)
    if "--controls" in sys.argv:
        rng=np.random.default_rng(19140226672)
        keys_input=np.vstack([encode(x) for x in target])
        with io.StringIO() as sink:
            out=csv.writer(sink,delimiter="\t",lineterminator="\n")
            out.writerow(("draw","family_max"))
            hits=0
            best=-float("inf")
            for number in range(1,200):
                perm=rng.permutation(25)
                maximum=max(float(np.max(scores(row[perm],keys,model))) for row in keys_input)
                out.writerow((number,f"{maximum:.8f}"))
                best=max(best,maximum)
                hits+=maximum>=observed
            check_table("NULL.tsv",sink)
            print(f"Maximum actual {observed:.8f}; null {best:.8f}; hits {hits}/199, add-one {(1+hits)/200:.3f}",flush=True)


if __name__ == "__main__":
    main()
