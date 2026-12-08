"""Rebuild a nomenclator key from cipher text that has a known (marginal) decipherment.

Historical decipherments are noisy: the transcription of the cipher has misread signs, the clerk
abbreviates or paraphrases, and some cipher groups are nulls. So we do not demand an exact
token-to-text segmentation. Instead we fit a monotone many-to-many alignment model with EM
(as used for letter-to-phoneme alignment): each cipher token emits a short piece of plaintext
(0..max_len letters), a plaintext letter can occasionally be skipped, and the emission table
p(piece | token) is re-estimated from soft counts until it settles. Because the same token is
forced to explain the same piece everywhere, frequent tokens lock in first and pull the rest.

The result is a key table (token -> pieces with probabilities and counts) plus the single best
alignment, for human review.
"""
from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass, field

NEG = -1e30


def _lse(a: float, b: float) -> float:
    if a < b:
        a, b = b, a
    if b <= NEG / 2:
        return a
    return a + math.log1p(math.exp(b - a))


@dataclass
class CribResult:
    table: dict[str, dict[str, float]]
    counts: dict[str, dict[str, float]]
    alignment: list[tuple[str, str]]          # (token, piece) along the Viterbi path; piece '' = null
    skipped: list[tuple[int, str]]            # plaintext letters skipped (position, letter)
    loglik: list[float] = field(default_factory=list)

    def best(self, min_prob: float = 0.0) -> dict[str, tuple[str, float, float]]:
        out = {}
        for t, d in self.table.items():
            s, p = max(d.items(), key=lambda kv: kv[1])
            if p >= min_prob:
                out[t] = (s, p, self.counts.get(t, {}).get(s, 0.0))
        return out


def _len_prior(n: int, max_len: int) -> float:
    # syllabic nomenclators: mostly 1-3 letters, nulls and long code words rare
    base = {0: 0.04, 1: 0.34, 2: 0.36, 3: 0.17, 4: 0.06}
    return base.get(n, 0.03 / max(1, max_len - 4))


def fit(tokens: list[str], plain: str, max_len: int = 5, iterations: int = 25, band: int = 150,
        skip_prob: float = 0.01, smooth: float = 0.02, fixed: dict[str, str] | None = None,
        null_prob: float = 0.01, length_weight: float = 1.0,
        verbose: bool = False) -> CribResult:
    """EM fit of p(piece | token). ``plain`` must already be normalised (e.g. upper-case letters)."""
    toks = [t for t in tokens if t != "|"]
    n, m = len(toks), len(plain)
    fixed = fixed or {}
    lp_skip = math.log(skip_prob)
    ratio = m / max(1, n)

    def jrange(i):
        c = i * ratio
        return max(0, int(c - band)), min(m, int(c + band) + 1)

    # candidate pieces per token = every substring of length <= max_len inside the token's band
    table: dict[str, dict[str, float]] = defaultdict(dict)
    for i, t in enumerate(toks):
        lo, hi = jrange(i)
        for j in range(lo, hi + 1):
            for L in range(0, max_len + 1):
                if j + L <= m:
                    s = plain[j:j + L]
                    table[t][s] = _len_prior(L, max_len)   # uniform over distinct pieces
    for t, d in table.items():
        if t in fixed:
            table[t] = {fixed[t]: 1.0, "": 0.0}   # a fixed token may still be skipped (null)
            continue
        z = sum(d.values())
        table[t] = {s: v / z for s, v in d.items()}

    history = []
    for it in range(iterations):
        logt = _scores(table, max_len, null_prob, length_weight)
        # forward
        F = [dict() for _ in range(n + 1)]
        F[0] = {0: 0.0}
        for j in range(1, min(m, band) + 1):
            F[0][j] = F[0][j - 1] + lp_skip
        for i in range(n):
            t = toks[i]
            lt = logt[t]
            Fi, Fn = F[i], F[i + 1]
            lo, hi = jrange(i + 1)
            for j, v in Fi.items():
                for L in range(0, max_len + 1):
                    k = j + L
                    if k > m or k < lo or k > hi:
                        continue
                    s = plain[j:k]
                    w = lt.get(s)
                    if w is None:
                        continue
                    Fn[k] = _lse(Fn.get(k, NEG), v + w)
            # plaintext skips after token i+1
            for k in sorted(Fn):
                if k + 1 <= min(m, hi):
                    Fn[k + 1] = _lse(Fn.get(k + 1, NEG), Fn[k] + lp_skip)
        total = F[n].get(m, NEG)
        if total <= NEG / 2:
            raise ValueError("no alignment inside the band; widen band or check the texts")
        # backward
        B = [dict() for _ in range(n + 1)]
        B[n] = {m: 0.0}
        for k in range(m - 1, -1, -1):
            if k + 1 in B[n]:
                B[n][k] = B[n][k + 1] + lp_skip
        counts: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
        for i in range(n - 1, -1, -1):
            t = toks[i]
            lt = logt[t]
            Bi, Bn = B[i], B[i + 1]
            for j in sorted(F[i], reverse=True):
                acc = NEG
                if j + 1 in Bi:
                    acc = Bi[j + 1] + lp_skip
                for L in range(0, max_len + 1):
                    k = j + L
                    if k not in Bn:
                        continue
                    s = plain[j:k]
                    w = lt.get(s)
                    if w is None:
                        continue
                    path = F[i][j] + w + Bn[k]
                    post = math.exp(path - total)
                    if post > 1e-6:
                        counts[t][s] += post
                    acc = _lse(acc, w + Bn[k])
                Bi[j] = acc
        history.append(total)
        if verbose:
            print(f"iter {it}: loglik {total:.1f}")
        # M step with smoothing toward the length prior over the token's candidates
        for t, d in table.items():
            if t in fixed:
                continue
            c = counts.get(t, {})
            tot = sum(c.values())
            new = {}
            for s in d:
                new[s] = c.get(s, 0.0) + smooth * _len_prior(len(s), max_len)
            z = sum(new.values())
            table[t] = {s: v / z for s, v in new.items()}
        if len(history) > 2 and abs(history[-1] - history[-2]) < 1e-3 * abs(history[-1]):
            break

    align, skipped = _viterbi(toks, plain, table, max_len, lp_skip, jrange, null_prob, length_weight)
    return CribResult(table={t: dict(d) for t, d in table.items()},
                      counts={t: dict(d) for t, d in counts.items()},
                      alignment=align, skipped=skipped, loglik=history)


def _scores(table, max_len, null_prob, length_weight):
    """Emission scores. Nulls get a fixed small probability (left free, EM lets the empty piece --
    a candidate at every position -- swallow frequent tokens), and a length prior is applied on
    every iteration so long pieces must earn their place."""
    out = {}
    for t, d in table.items():
        row = {}
        for s, p in d.items():
            if s == "":
                row[s] = math.log(null_prob)
            elif p > 0:
                row[s] = math.log(p) + length_weight * math.log(_len_prior(len(s), max_len))
        out[t] = row
    return out


def _viterbi(toks, plain, table, max_len, lp_skip, jrange, null_prob, length_weight):
    n, m = len(toks), len(plain)
    logt = _scores(table, max_len, null_prob, length_weight)
    V = [dict() for _ in range(n + 1)]
    back = [dict() for _ in range(n + 1)]
    V[0][0] = 0.0
    for j in range(1, m + 1):
        if j - 1 in V[0]:
            V[0][j] = V[0][j - 1] + lp_skip
            back[0][j] = ("skip", j - 1)
        if j > 200:
            break
    for i in range(n):
        lt = logt[toks[i]]
        lo, hi = jrange(i + 1)
        for j, v in V[i].items():
            for L in range(0, max_len + 1):
                k = j + L
                if k > m or k < lo or k > hi:
                    continue
                w = lt.get(plain[j:k])
                if w is None:
                    continue
                if v + w > V[i + 1].get(k, NEG):
                    V[i + 1][k] = v + w
                    back[i + 1][k] = ("tok", j)
        for k in sorted(V[i + 1]):
            if k + 1 <= min(m, hi) and V[i + 1][k] + lp_skip > V[i + 1].get(k + 1, NEG):
                V[i + 1][k + 1] = V[i + 1][k] + lp_skip
                back[i + 1][k + 1] = ("skip", k)
    i, j = n, m
    align, skipped = [], []
    while i > 0 or j > 0:
        kind, pj = back[i][j]
        if kind == "skip":
            skipped.append((pj, plain[pj]))
        else:
            align.append((toks[i - 1], plain[pj:j]))
            i -= 1
        j = pj
    align.reverse()
    skipped.reverse()
    return align, skipped


# --- reading transcription files -------------------------------------------------------------
import re as _re
from pathlib import Path as _Path

MERGE = {"V": "U", "J": "I"}       # 17th-century Spanish spelling: u/v and i/j interchange


def norm(text: str) -> str:
    from .synth import normalize
    return normalize(text, merge=MERGE)


def read_cipher(paths) -> tuple[list[str], dict[str, str]]:
    """Cipher files -> token stream. Clear passages (<clear: ...>) become one fixed token per
    letter, so they act as anchors when the margin repeats them."""
    toks, fixed = [], {}
    for p in paths:
        for raw in _Path(p).read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = _re.match(r"^<\s*clear\s*:?\s*([^>]*)>(.*)$", line)
            if m:
                for ch in norm(m.group(1)):
                    toks.append("=" + ch)
                    fixed["=" + ch] = ch
                line = m.group(2).strip()
                if not line:
                    continue
            if line.startswith("<"):
                continue
            toks += [t.rstrip("?") for t in line.split() if not t.startswith("<desc")]
    # clear text before the first / after the last cipher group (salutation, date, signature) is not
    # part of a marginal decipherment, so only clear passages *inside* the cipher are kept as anchors
    while toks and toks[0].startswith("="):
        toks.pop(0)
    while toks and toks[-1].startswith("="):
        toks.pop()
    return toks, {k: v for k, v in fixed.items() if k in set(toks)}


def read_plain(paths) -> str:
    text = []
    for p in paths:
        for raw in _Path(p).read_text(encoding="utf-8").splitlines():
            if raw.strip() and not raw.lstrip().startswith("#"):
                text.append(raw)
    return norm(" ".join(text))


def format_key(res: CribResult, min_count: float = 0.5) -> str:
    from collections import Counter
    freq = Counter(t for t, _ in res.alignment)
    rows = []
    for t, (s, p, c) in sorted(res.best().items(), key=lambda kv: -freq[kv[0]]):
        if t.startswith("=") or c < min_count:
            continue
        alts = sorted(res.table[t].items(), key=lambda kv: -kv[1])[1:3]
        alt = ", ".join(f"{a or '∅'} {q:.2f}" for a, q in alts if q > 0.05)
        rows.append(f"  {t:<8} = {s or '∅':<8} p={p:.2f}  seen {freq[t]:>3}x   {('alt: ' + alt) if alt else ''}")
    return "\n".join(rows)


def format_alignment(res: CribResult, per_line: int = 12) -> str:
    cells = [f"{t}={s or '∅'}" for t, s in res.alignment if not t.startswith("=")]
    return "\n".join("  " + "  ".join(cells[i:i + per_line]) for i in range(0, len(cells), per_line))
