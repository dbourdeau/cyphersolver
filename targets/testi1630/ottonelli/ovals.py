"""Rescore all 20/2u assignments, leaving the remaining key fixed."""
from itertools import combinations, product
import sys
from replay import HERE, lines, table

sys.path.insert(0, str(HERE.parents[2]))
from lang import lm


def streams(year):
    rows = lines("transcription-"+year+".txt")
    key = {r["sign"]: r["value"] for r in table("key.tsv")}
    key.update({"20":"E", "2u":"D"})
    blocks = ("1234", "56", "78") if year == "1642" else ("1", "23")
    for block in blocks:
        s = ""
        for i in block:
            for t in rows[("A" if year == "1642" else "B")+i]:
                s += key.get(t.lstrip("?"), "|")
        yield from (part for part in s.split("|") if len(part) >= 4)


def main():
    model = lm.load("it-cinquecento", order=4, spaces=False)
    print("Training characters", model.meta["chars"])
    a,b = (list(streams(y)) for y in ("1642","1647"))
    for label, sample in [("A",a), ("B",b), ("both",a+b)]:
        print(label, sample)
        def score(e,d):
            return sum(model.score(s.replace("E",e).replace("D",d)) for s in sample)
        ranks = sorted(((score(e,d), e+d) for e,d in product(model.alpha,repeat=2)), reverse=True)
        joined = "|".join(sample)
        positions = [i for i,c in enumerate(joined) if c in "ED"]
        trials = []
        for chosen in combinations(positions, joined.count("D")):
            text = list(joined.lower())
            for i in positions:
                text[i] = "d" if i in chosen else "e"
            trials.append(sum(model.score(s) for s in "".join(text).split("|")))
            if trials[-1] > score("e","d"):
                print("better placement", "".join(text))
        print("placement count", len(trials), "better", sum(x > score("e","d") for x in trials))
        best_one = next(x for x in ranks if x[1][0] == x[1][1])
        print("best", ranks[:3], "ed rank", 1+sum(v > score("e","d") for v,_ in ranks),
              "best single", best_one)


if __name__ == "__main__":
    main()
