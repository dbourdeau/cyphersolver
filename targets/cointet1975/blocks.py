"""Read Shifrin's two transcript comments and an optional Gutenberg 6852 text."""
import re
import sys
import numpy as np
from collections import Counter
from pathlib import Path

# Inclusive line ranges, numbering nonblank transcript lines from 1.
ranges = {2:(1,13), 3:(1,17), 4:(1,4), 6:(2,20), 7:(1,16), 8:(1,16),
          9:(1,8), 10:(1,17), 12:(1,14), 14:(1,4), 17:(1,22),
          18:(1,19), 19:(1,22), 21:(5,16)}
parts = {(3,4):"GE", (3,11):"EMYSRAPQSI", (3,12):"", (3,17):"X",
         (7,4):"", (8,16):"HOLHEKIFEDANEDOR", (10,17):"RENOY DUWLN PRLYR C",
         (17,7):"XOESVUHM", (17,8):"WSN", (18,19):"XAMG"}
sizes = [17,16,17,19,10,21,16,17,15,18,13,18,10,4,21,25,22,20,24,18,16]


def letters(s):
    return re.sub("[^A-Z]", "", s.upper())


def extract(path):
    lines = iter(x.strip() for x in Path(path).read_text().splitlines() if x.strip())
    rows = []
    for block, size in enumerate(sizes, 1):
        assert next(lines) == f"{block:02}"
        start, end = ranges.get(block, (0,0))
        for n in range(1, size+1):
            line = next(lines)
            nums = re.findall("[0-9]+", line)
            chars = letters(parts.get((block,n),line)) if start <= n <= end else ""
            assert not (chars and nums)
            if nums or chars:
                rows.append((block,n,nums or list(chars)))
    assert next(lines,None) is None
    return rows


def stats(label, seq):
    n = len(seq)
    counts = Counter(seq)
    ic = sum(k*(k-1) for k in counts.values()) / (n*(n-1))
    equal = [sum(a==b for a,b in zip(seq,seq[d:])) for d in range(1,6)]
    print(label,n,len(counts),f"{ic:.5f}",*equal)


def windows(text, cipher):
    # A transposition preserves counts. A fixed one-to-one substitution
    # followed by a transposition preserves the sorted counts.
    n = len(cipher)
    goal = Counter(cipher)
    shape = sorted(goal.values())
    counts = Counter(text[:n])
    exact = relabel = 0
    for i in range(len(text)-n+1):
        if len(counts)==len(goal) and sorted(counts.values())==shape:
            relabel += 1
            exact += counts==goal
        if i+n<len(text):
            c = text[i]
            counts[c] -= 1
            if not counts[c]:
                del counts[c]
            counts[text[i+n]] += 1
    return exact, relabel


def consistent(groups, plain):
    # Many groups may mean one letter, but each group has only one value.
    mapping = {}
    return len(groups)==len(plain) and all(
        mapping.setdefault(g,c)==c for g,c in zip(groups,plain))


rows = extract(sys.argv[1])
rendered = [f"{b:02}.{n:02} " + " ".join(tokens) for b,n,tokens in rows]
assert [s for s in rendered if s.startswith("02.")] == Path("grid.txt").read_text().splitlines()
Path("local-blocks.txt").write_text("\n".join(rendered)+"\n")
print("block/type tokens distinct IC equal_pairs_at_lags_1_to_5")
data = {}
for b in range(1,22):
    for t in ("L","N"):
        seq = [x for k,_,row in rows if k==b for x in row if x.isalpha()==(t=="L")]
        if seq:
            data[b,t] = seq
            stats(f"{b:02}{t}",seq)
            if t=="N":
                stats(f"{b:02}digits","".join(seq))
print("unread",sum(map(len,data.values())))
if len(sys.argv)>2:
    book = letters(Path(sys.argv[2]).read_text())
    print("Venus letters",len(book))
    for (b,t),seq in data.items():
        if t=="L":
            control = book[1000:1000+len(seq)][::-1]
            assert windows(book,control)[0]>0
            print("Venus exact / relabelled",b,*windows(book,seq))
    groups = data[13,"N"]
    synthetic = "".join(chr(65+int(g)%26) for g in groups)
    assert consistent(groups,synthetic)
    print("13 fixed group matches",sum(consistent(groups,book[i:i+len(groups)])
                                        for i in range(len(book)-len(groups)+1)))

# Keep each line's exact inventory and never count across its boundaries.

for kind in ("letters","digits"):
    streams = ["".join(row) for _,_,row in rows if row[0].isalpha()==(kind=="letters")]
    # Split the two number runs separated by prose in 13.05.
    if kind=="digits":
        streams = ["".join(row) for b,n,row in rows if row[0].isdigit() and (b,n)!=(13,5)]
        assert data[13,"N"][31:34] == ["23","1","40"]
        streams.extend(["23","140"])
    pairs = sum(len(s)-1 for s in streams)
    expected = sum(sum(v*(v-1) for v in Counter(s).values())/len(s) for s in streams)
    observed = sum(a==b for s in streams for a,b in zip(s,s[1:]))
    print(kind,"pairs",pairs,"equal",observed,"expected",round(expected,2))
    gen = np.random.default_rng(10782)
    sims = np.zeros(10000,dtype=int)
    for line in streams:
        array = np.tile(list(line),(len(sims),1))
        gen.permuted(array,axis=1,out=array)
        sims += (array[:,1:]==array[:,:-1]).sum(axis=1)
    print(kind,"shuffles <= observed",int((sims<=observed).sum()),"of",len(sims))

print("letters / groups",*[sum(len(v) for (_,t),v in data.items() if t==kind)
                            for kind in ("L","N")])
for b,quote in [(2,"I wonder where I have seen a photograph like that before"),
                (10,"At that moment the sun broke from behind clouds the high granite staircase gleamed"),
                (19,"There is not much else to tell you that can be conveniently written")]:
    # Could a route through distinct cells contain the printed words again?
    print(b,"missing letters for adjacent quotation",dict(Counter(letters(quote))-Counter(data[b,"L"])))


def possible_offsets(grid, crib):
    """Each 42-letter pass must be a subsequence of the row-major grid."""
    available = grid[:84]+grid[85:]
    for start in range(169-len(crib)):
        for pos in range(0,168,42):
            segment = crib[max(0,pos-start):max(0,pos+42-start)]
            stream = iter(available)
            if not all(c in stream for c in segment):
                break
        else:
            yield start


def pattern(s):
    ids = {}
    return [ids.setdefault(c,len(ids)) for c in s]


grid = "".join(data[2,"L"])
crib = letters("I wonder where I have seen a photograph like that before")
assert 0 in possible_offsets(grid,grid[:42]+grid[42:45])
print("02 possible quotation offsets",list(possible_offsets(grid,crib)))
for b,quote in [(10,"At that moment the sun broke from behind clouds the high granite staircase gleamed"),
                (19,"There is not much else to tell you that can be conveniently written")]:
    s = "".join(data[b,"L"])
    q = letters(quote)
    assert pattern(q)==pattern(q.translate(str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                                                        "BCDEFGHIJKLMNOPQRSTUVWXYZA")))
    print(b,"adjacent monoalphabetic matches",
          sum(pattern(s[i:i+len(q)])==pattern(q) for i in range(len(s)-len(q)+1)))
