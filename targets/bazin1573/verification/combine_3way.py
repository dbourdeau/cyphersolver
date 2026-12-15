#!/usr/bin/env python3
"""Mechanical 2-of-3 blind reader combiner for bazin1573 held-out page p. 189.

Aligns each line L01..L15 across three independent blind shape readers (A, B, C)
without consulting the cipher key or any language model / lexicon:
  - First aligns A and B via Needleman-Wunsch (exact match +2, mismatch -1, gap -2),
    then aligns C to the (A, B) profile.
  - At each aligned column:
      * if >= 2 readers have '-' (gap, i.e. only 1 reader inserted an extra token), omit column;
      * else if >= 2 readers agree on the exact same token T, emit T;
      * else (all 3 readers disagree), emit '?' (unanimous disagreement = uncounted hole).
"""
import pathlib
import sys

sys.dont_write_bytecode = True


def load_reader(path: pathlib.Path) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        out[parts[0]] = parts[1:]
    return out


def nw_align_profile(cols: list[list[str]], seq: list[str]) -> list[list[str]]:
    """Align existing profile `cols` (each item has k tokens) with `seq` (1 token per pos)."""
    n, m = len(cols), len(seq)
    k = len(cols[0]) if n > 0 else 1
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    bt = [[0] * (m + 1) for _ in range(n + 1)]  # 0 diag, 1 up (gap in seq), 2 left (gap in cols)
    for i in range(1, n + 1):
        dp[i][0] = -2 * i
        bt[i][0] = 1
    for j in range(1, m + 1):
        dp[0][j] = -2 * j
        bt[0][j] = 2
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            t = seq[j - 1]
            matches = sum(1 for x in cols[i - 1] if x == t)
            non_gaps = sum(1 for x in cols[i - 1] if x != "-")
            s_diag = dp[i - 1][j - 1] + (2 * matches - (non_gaps - matches))
            s_up = dp[i - 1][j] - 2
            s_left = dp[i][j - 1] - 2
            if s_diag >= s_up and s_diag >= s_left:
                dp[i][j] = s_diag
                bt[i][j] = 0
            elif s_up >= s_left:
                dp[i][j] = s_up
                bt[i][j] = 1
            else:
                dp[i][j] = s_left
                bt[i][j] = 2
    res: list[list[str]] = []
    i, j = n, m
    while i > 0 or j > 0:
        move = bt[i][j]
        if i > 0 and j > 0 and move == 0:
            res.append(cols[i - 1] + [seq[j - 1]])
            i -= 1
            j -= 1
        elif i > 0 and (j == 0 or move == 1):
            res.append(cols[i - 1] + ["-"])
            i -= 1
        else:
            res.append(["-"] * k + [seq[j - 1]])
            j -= 1
    res.reverse()
    return res


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    ra = load_reader(here / "reader_A.txt")
    rb = load_reader(here / "reader_B.txt")
    rc = load_reader(here / "reader_C.txt")
    if list(ra.keys()) != list(rb.keys()) or list(ra.keys()) != list(rc.keys()):
        raise SystemExit(f"Line tag mismatch: A={list(ra)} B={list(rb)} C={list(rc)}")

    out_tokens_by_line: list[str] = []
    unanimous = majority2 = ties = dropped = 0
    for tag in ra:
        prof = [[x] for x in ra[tag]]
        prof = nw_align_profile(prof, rb[tag])
        prof = nw_align_profile(prof, rc[tag])
        line_out: list[str] = []
        for a, b, c in prof:
            votes = [x for x in (a, b, c) if x != "-"]
            if len(votes) <= 1:
                dropped += 1
                continue
            if len(votes) == 3 and a == b == c:
                line_out.append(a)
                unanimous += 1
            elif a == b and a != "-":
                line_out.append(a)
                majority2 += 1
            elif a == c and a != "-":
                line_out.append(a)
                majority2 += 1
            elif b == c and b != "-":
                line_out.append(b)
                majority2 += 1
            else:
                line_out.append("?")
                ties += 1
        out_tokens_by_line.append(" ".join(line_out))

    out_path = here / "holdout_v1.txt"
    out_path.write_text("\n".join(out_tokens_by_line) + "\n", encoding="utf-8")
    total_emitted = unanimous + majority2 + ties
    print(f"Wrote {out_path.name}: {total_emitted} tokens ({unanimous} unanimous 3/3, "
          f"{majority2} majority 2/3, {ties} '?' ties, {dropped} single-reader insertions dropped)")


if __name__ == "__main__":
    main()
