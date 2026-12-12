#!/usr/bin/env python3
"""Train on S1-S3; score a committed, hashed artifact on S4-S6. No decoded text output."""
import argparse
import hashlib
import itertools
import json
import re
from html import unescape
from pathlib import Path
from urllib.request import Request, urlopen

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "_data"  # downloaded texts and decoded output; never commit (the lyrics are in copyright)
N, AREA = 13, 169
COUNTS = (166, 169, 162, 169, 169, 143)
TRANSCRIPT_SHA = "d73fe4926d23a002fa30ddc58aea095cbadb931877a964fe3630b1062ab1b2d2"
VERSES_SHA = "a2d6357e0f83d98e2e85dde4ad95877c4d8e48892d4f7b6dd0fcb322e78d2373"
TRANSCRIPT_URL = (
    "https://raw.githubusercontent.com/antalez/baltiysk-bottle-note/"
    "0c5ee346371b9e7e318ec6a044370d2c76ed8b4e/transcript/transcript_v3.4.txt"
)
LYRICS_URL = "https://lieder-aus-der-ddr.de/einheitslied/"
CONTROL_URL = "https://de.wikisource.org/wiki/Zwei_K%C3%B6nigskinder_%28Erk%2C_Variante_1%29"
TOKEN = re.compile(r"""([a-zA-Zöüê])2?([.'"]*)""")
TRIALS = 10000
FROZEN = HERE / "frozen_key.json"
HASH = HERE / "frozen_key.sha256"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def fetch():
    DATA.mkdir(parents=True, exist_ok=True)
    for name, url in (("transcript_v3.4.txt", TRANSCRIPT_URL),
                      ("einheitslied.html", LYRICS_URL),
                      ("koenigskinder.html", CONTROL_URL)):
        with urlopen(Request(url, headers={"User-Agent": "Baltiysk-edition/1.0"}), timeout=30) as response:
            (DATA / name).write_bytes(response.read())
    published()


def norm(text):
    return "".join(re.findall(r"[^\W\d_]+", text.lower()))


def encode(text):
    return np.fromiter(map(ord, text), dtype=np.int32)


def published():
    page = (DATA / "einheitslied.html").read_text(encoding="utf-8")
    blocks = re.findall(r'<div class="et_pb_text_inner">([^<>]+)</div>', page)
    verses = [unescape(b) for b in blocks if b.startswith(("Freundschaft!", "Einheit!", "Frieden!"))]
    content = "\n".join(verses).encode()
    assert len(verses) == 3 and sha(content) == VERSES_SHA
    (DATA / "verses.txt").write_bytes(content)
    return norm("Einheitslied " + " ".join(verses))


def cipher_letters():
    raw = (DATA / "transcript_v3.4.txt").read_bytes()
    assert sha(raw) == TRANSCRIPT_SHA
    lines = raw.decode().splitlines()
    assert lines[-1] == "eimat"
    # Generator: training consumes only its 497-letter prefix.
    for line in lines[:-1]:
        for char, _ in TOKEN.findall(line):
            yield char.lower().replace("ê", "e")


def split(values, counts):
    boundaries = np.cumsum((0, *counts))
    assert len(values) == boundaries[-1]
    return [values[a:b] for a, b in zip(boundaries, boundaries[1:])]


def route(axis, bottom, right, snake):
    return [
        (b * N + a if axis else a * N + b)
        for u in range(N) for v in range(N)
        for a in (N - 1 - u if bottom else u,)
        for b in (N - 1 - v if right ^ (snake and u % 2 == 1) else v,)
    ]


def key(spec, slip=None):
    axis, bottom, right, snake, period, first, direction, shift = spec
    available = route(axis, bottom, right, snake)
    available = available[shift:] + available[:shift]
    order, lap = [], 0
    while available:
        lap += 1
        places, at = [], 0
        while at < len(available):
            places.append(at)
            ordinal = len(places)
            stride = 1 + (first - 1 + direction * (ordinal - 1)) % period
            if slip and (lap, ordinal) == slip[:2]:
                stride += slip[2]
            assert stride > 0
            at += stride
        order.extend(available[i] for i in places)
        used = set(places)
        available = [c for i, c in enumerate(available) if i not in used]
    assert sorted(order) == list(range(AREA))
    return bytes(order)


def family():
    result = {}
    attempted = 0
    for orientation in itertools.product(range(2), repeat=4):
        for period in range(2, 17):
            for first, direction in itertools.product(range(1, period + 1), (1, -1)):
                spec = (*orientation, period, first, direction, 0)
                result.setdefault(key(spec), spec)
                attempted += 1
        for shift in range(1, AREA):
            spec = (*orientation, 12, 2, 1, shift)
            result.setdefault(key(spec), spec)
            attempted += 1
    return result, attempted


def slip_family(spec):
    result = {key(spec): None}
    _, _, _, _, period, first, direction, _ = spec
    left, lap, attempted = AREA, 0, 0
    while left:
        lap += 1
        at = ordinal = 0
        while at < left:
            stride = 1 + (first - 1 + direction * ordinal) % period
            ordinal += 1
            for delta in (-1, 1):
                if stride + delta < 1:
                    continue
                slip = (lap, ordinal, delta)
                result.setdefault(key(spec, slip), slip)
                attempted += 1
            at += stride
        left -= ordinal
    return result, attempted


def gap_scores(expected, observed):
    """Each row is a cipher-order reference; skip exactly AREA-len(observed) cells."""
    m, width = expected.shape
    n = len(observed)
    k = width - n
    dp = np.full((m, k + 1), -1000, dtype=np.int16)
    dp[:, 0] = 0
    for i in range(width):
        nxt = np.full_like(dp, -1000)
        for g in range(k + 1):
            j = i - g
            if 0 <= j < n:
                nxt[:, g] = dp[:, g] + (expected[:, i] == observed[j])
            if g > 0:
                nxt[:, g] = np.maximum(nxt[:, g], dp[:, g - 1])
        dp = nxt
    return dp[:, k]


def gap_mask(expected, observed):
    """Backtrack deterministic optimum; consume on a tie."""
    n, width = len(observed), len(expected)
    k = width - n
    dp = np.full((width + 1, k + 1), -1000, dtype=np.int16)
    dp[0, 0] = 0
    take = np.zeros_like(dp, dtype=bool)
    for i in range(width):
        for g in range(k + 1):
            j = i - g
            a = int(dp[i, g]) + int(expected[i] == observed[j]) if 0 <= j < n else -1000
            b = int(dp[i, g - 1]) if g else -1000
            if a >= b:
                dp[i + 1, g], take[i + 1, g] = a, True
            else:
                dp[i + 1, g] = b
    gaps = []
    g = k
    for i in range(width, 0, -1):
        if not take[i, g]:
            gaps.append(i - 1)
            g -= 1
    assert g == 0 and len(gaps) == k
    return sorted(gaps), int(dp[-1, k])


def fit_scores(candidates, raw, target):
    matrix = np.frombuffer(b"".join(candidates), dtype=np.uint8).reshape(-1, AREA)
    inverse = np.argsort(matrix, axis=1)
    # Cipher-order expectation for each candidate. Only training arrays supplied.
    rows = []
    for observed, ref in zip(raw, target, strict=True):
        expected = ref[inverse]
        rows.append(gap_scores(expected, observed) if len(observed) < AREA
                    else (expected == observed).sum(axis=1))
    return np.stack(rows, axis=1)


def choose(candidates, scores, prefer=None):
    values = scores.sum(axis=1)
    best = int(values.max())
    ids = np.flatnonzero(values == best)
    keys = list(candidates)
    winners = sorted(keys[i] for i in ids)
    chosen = prefer if prefer in winners else winners[0]
    lower = values[values < best]
    meta = {"best_total": best, "ties": len(winners),
            "runner_up": int(lower.max()) if len(lower) else None,
            "chosen_per_square": scores[keys.index(chosen)].astype(int).tolist(),
            "tied_key_sha256": [sha(k) for k in winners]}
    return chosen, meta


def train():
    # Strict boundary: no scoring function receives S4-S6 in this mode.
    observed = encode(itertools.islice(cipher_letters(), sum(COUNTS[:3])))
    raw = split(observed, COUNTS[:3])
    refs = split(encode(published()[:3 * AREA]), (AREA,) * 3)
    bases, tried = family()
    regular, base_meta = choose(bases, fit_scores(bases, raw, refs))
    spec = bases[regular]
    slips, slip_tried = slip_family(spec)
    final, final_meta = choose(slips, fit_scores(slips, raw, refs), prefer=regular)
    inverse = np.argsort(np.frombuffer(final, dtype=np.uint8))
    masks = []
    for obs, ref, count in zip(raw, refs, final_meta["chosen_per_square"]):
        mask, score = gap_mask(ref[inverse], obs)
        assert score == count
        masks.append(mask)
    frozen = {
        "training_only": ["S1", "S2", "S3"],
        "reference": "published; title + verses, lowercase letters only; fixed blocks",
        "verses_sha256": VERSES_SHA,
        "transcript_sha256": TRANSCRIPT_SHA,
        "square_counts": COUNTS,
        "base_specs": tried, "distinct_base_keys": len(bases), "base": base_meta,
        "spec": spec, "slip_specs_excluding_no_change": slip_tried,
        "distinct_slip_keys_including_no_change": len(slips),
        "slip": slips[final], "fit": final_meta,
        "regular_key": list(regular), "plain_to_grid": list(final),
        "key_sha256_raw_169_bytes": sha(final),
        "training_masks_zero_based": masks,
        "test_masks_zero_based": [[], [], list(range(COUNTS[5], AREA))],
        "conditional_historical_S6_mask_zero_based": list(range(26, 52)),
        "null_trials": TRIALS, "null_seeds": [1402, 1403],
        "wrong_text_rule": "first 1014 normalized letters; all 1014 circular shifts",
    }
    data = json_bytes(frozen)
    FROZEN.write_bytes(data)
    HASH.write_text(f"{sha(data)}  {FROZEN.name}\n")
    print(json.dumps({k: v for k, v in frozen.items() if k not in
                      ("regular_key", "plain_to_grid", "test_masks_zero_based",
                       "conditional_historical_S6_mask_zero_based")}, indent=2))
    print("frozen artifact SHA-256", sha(data))


def control():
    page = (DATA / "koenigskinder.html").read_text(encoding="utf-8")
    blocks = [json.loads(unescape(attr))["body"]["extsrc"]
              for attr in re.findall(r"data-mw='([^']+)'", page)
              if '"name":"poem"' in attr]
    assert len(blocks) == 2
    body = re.sub(r"\{\{(?:Strophe\|[^}]+|PRZU)\}\}", "", "\n".join(blocks))
    assert "{{" not in body
    text = norm("Zwei Königskinder " + body)
    assert len(text) >= 6 * AREA
    selected = text[:6 * AREA]
    return encode(selected), {"source": CONTROL_URL, "normalized_full_length": len(text),
                              "selected_length": len(selected), "selected_sha256": sha(selected.encode()),
                              "source_html_sha256": sha(page.encode())}


def grid(observed, missing):
    g = np.full(AREA, -1, dtype=np.int32)
    mask = np.ones(AREA, dtype=bool)
    mask[missing] = False
    assert mask.sum() == len(observed)
    g[mask] = observed
    return g


def details(grids, ref, order):
    result = []
    for s, (g, target) in enumerate(zip(grids, ref), start=4):
        decoded = g[order]
        observed = decoded != -1
        same = decoded == target
        n, hits = int(observed.sum()), int(same.sum())
        result.append({"square": s, "compared": n, "matches": hits, "rate": hits/n,
                       "mismatch_plain_positions_1based": (np.flatnonzero(observed & ~same)+1).tolist(),
                       "absent_plain_positions_1based": (np.flatnonzero(~observed)+1).tolist()})
    return result


def score_orders(grids, refs, orders):
    return np.stack([(g[orders] == ref).sum(axis=1) for g, ref in zip(grids, refs)], axis=1)


def summary(scores, observed, monte_carlo):
    result = {}
    for name, indices in (("S4", [0]), ("S5", [1]), ("S6", [2]),
                          ("S4+S5", [0, 1]), ("S4-S6", [0, 1, 2])):
        vals = scores[:, indices].sum(axis=1)
        real = sum(observed[i] for i in indices)
        exceed = int((vals >= real).sum())
        n = len(vals)
        result[name] = {"observed": real, "trials": n, "at_least_observed": exceed,
                        "mean": float(vals.mean()), "maximum": int(vals.max()),
                        "probability": (exceed+1)/(n+1) if monte_carlo else exceed/n}
    return result


def score():
    contents = FROZEN.read_bytes()
    assert sha(contents) == HASH.read_text().split()[0]
    frozen = json.loads(contents)
    order = np.array(frozen["plain_to_grid"])
    assert sorted(order.tolist()) == list(range(AREA))
    assert sha(bytes(order.tolist())) == frozen["key_sha256_raw_169_bytes"]
    # Only the score mode consumes held-out data. Pre-fixed masks, never fitted here.
    raw = split(encode(cipher_letters()), COUNTS)[3:]
    refs = split(encode(published()[:6 * AREA]), (AREA,) * 6)[3:]
    grids = [grid(o, m) for o, m in zip(raw, frozen["test_masks_zero_based"])]
    real = details(grids, refs, order)
    observed = [x["matches"] for x in real]
    hist = [*grids[:2], grid(raw[2], frozen["conditional_historical_S6_mask_zero_based"])]
    regular = np.array(frozen["regular_key"])
    rng = np.random.default_rng(1402)
    random_orders = np.stack([rng.permutation(AREA) for _ in range(TRIALS)])
    rng = np.random.default_rng(1403)
    shuffled = np.stack([rng.permutation(N)[order//N]*N + rng.permutation(N)[order%N]
                         for _ in range(TRIALS)])
    wrong, control_meta = control()
    wrong_refs = split(wrong, (AREA,) * 6)[3:]
    control_scores = np.zeros((len(wrong), 3), dtype=np.int16)
    decoded = [g[order] for g in grids]
    for shift in range(len(wrong)):
        target = split(np.roll(wrong, shift), (AREA,) * 6)[3:]
        control_scores[shift] = [(d == t).sum() for d, t in zip(decoded, target)]
    results = {
        "frozen_artifact_sha256": sha(contents),
        "published_normalized_length": len(published()),
        "primary": real,
        "regular_no_slip_primary": details(grids, refs, regular),
        "conditional_historical_mask_S6": details(hist, refs, order)[2],
        "null_random_permutation": summary(score_orders(grids, refs, random_orders), observed, True),
        "null_row_col_shuffle": summary(score_orders(grids, refs, shuffled), observed, True),
        "wrong_text": {"source": control_meta,
                       "zero_shift_matches": [x["matches"] for x in details(grids, wrong_refs, order)],
                       "cyclic_shift_null": summary(control_scores, observed, False)},
    }
    (HERE / "heldout_scores.json").write_bytes(json_bytes(results))
    print(json.dumps({k: v for k, v in results.items() if k not in
                     ("primary", "regular_no_slip_primary", "conditional_historical_mask_S6")}, indent=2))
    for x in real:
        print(f"S{x['square']}: {x['matches']}/{x['compared']} ({x['rate']:.2%})")
    print("conditional S6 with historical mask:", results["conditional_historical_mask_S6"]["matches"])


def selftest():
    # Exhaustively compare DP with all two-gap placements for small synthetic arrays.
    rng = np.random.default_rng(4)
    for _ in range(50):
        expect = rng.integers(0, 4, (5, 8))
        obs = rng.integers(0, 4, 6)
        exhaustive = np.array([max((e[list(inds)] == obs).sum()
                                   for inds in itertools.combinations(range(8), 6)) for e in expect])
        assert np.array_equal(exhaustive, gap_scores(expect, obs))
        for row, truth in zip(expect, exhaustive):
            mask, obtained = gap_mask(row, obs)
            assert obtained == truth == (np.delete(row, mask) == obs).sum()
    print("DP agrees with exhaustive synthetic checks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["fetch", "train", "score", "selftest"])
    args = parser.parse_args()
    {"fetch": fetch, "train": train, "score": score, "selftest": selftest}[args.action]()
