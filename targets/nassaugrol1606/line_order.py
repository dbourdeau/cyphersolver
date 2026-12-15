"""Index the sample TSV in writing order, checking each reference once."""

from collections import Counter
from replay_frame04 import decode, read_tsv


def main():
    grid = {
        row["shape"]: [row[c].replace("-", "") for c in ("zero", "one", "two")]
        for row in read_tsv("lower-grid.tsv")
    }
    samples = read_tsv("frame04-samples.tsv")
    seen = Counter()
    counts = Counter()
    for row in read_tsv("line-order.tsv"):
        line = row["line"]
        out = []
        for ref in row["bands"].split():
            if not ref.isdecimal():
                out.append(ref)
                continue
            i = int(ref)
            seen[i] += 1
            sample = samples[i - 1]
            assert (line.startswith("P")) == (sample["region"] == "postscript")
            tokens = sample["signs"].split()
            counts["runs"] += 1
            counts["positions"] += len(tokens)
            counts["open shape"] += tokens.count("?")
            counts["open count"] += sum(len(t) == 2 and t.endswith("?") for t in tokens)
            counts["fixed"] += sum(not t.endswith("?") for t in tokens)
            out.append(f"{i}=" + "".join(decode(t, grid) for t in tokens))
        print(line, row["y"], *out)
    assert seen == Counter(range(1, len(samples) + 1)), seen
    assert (
        counts["positions"]
        == counts["fixed"] + counts["open count"] + counts["open shape"]
    )
    print(dict(counts))


if __name__ == "__main__":
    main()
