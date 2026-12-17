"""Repeat the internal review's substitution controls with its original seeds."""
from collections import defaultdict
import sys

import numpy as np

from period import model
from replay import KEY, project, rows, tape

def gen_token_shuffles(z: np.ndarray, key: list[str], draws: int, seed: int, phase: np.ndarray | None = None, large_batch=False) -> np.ndarray:
    """Independent rejection sampler preserving endpoints, exact double positions,
    masks, punctuation, expansion length, and optionally printed quintet digit slots."""
    rng = np.random.default_rng(seed)
    lengths = np.array([len(v) if v.isalpha() else 0 for v in key + ["?"]], dtype=np.int32)
    zl = lengths[z]
    bins = defaultdict(list)
    for i in range(1, len(z) - 1):
        if zl[i] > 0 and z[i] != z[i - 1] and z[i] != z[i + 1]:
            bkey = (int(zl[i]), None if phase is None else (int(phase[2 * i]), int(phase[2 * i + 1])))
            bins[bkey].append(i)
    adj_ref = (z[1:] == z[:-1])
    out = []
    need = draws
    for _ in range(25000):
        batch = min(4000, max(4000 if large_batch else 100, need * 4))
        q = np.tile(z, (batch, 1))
        for idxs in bins.values():
            if len(idxs) > 1:
                q[:, idxs] = rng.permuted(q[:, idxs], axis=1)
        ok = np.all((q[:, 1:] == q[:, :-1]) == adj_ref, axis=1)
        if ok.any():
            take = q[ok][:need]
            out.append(take)
            need -= len(take)
            if need == 0:
                break
    assert need == 0, f"Rejection sampler failed to reach {draws} draws (need={need})"
    return np.vstack(out)


def gen_key_redeals(z: np.ndarray, key: list[str], draws: int, seed: int, all_cells: bool = False) -> np.ndarray:
    """Permute letter/syllable assignments among frozen cells of identical length."""
    rng = np.random.default_rng(seed)
    used = set(int(x) for x in z)
    perm_table = np.tile(np.arange(101, dtype=np.int32), (draws, 1))
    for L in (1, 2, 3):
        cells = [
            i for i, v in enumerate(key)
            if v.isalpha() and len(v) == L and (all_cells or i in used)
        ]
        if len(cells) > 1:
            perm_table[:, cells] = rng.permuted(perm_table[:, cells], axis=1)
    return perm_table[:, z]


def score_char_ngrams(seqs: np.ndarray, keep_mask: np.ndarray, key: list[str], logp: np.ndarray, order_n: int = 4) -> tuple[int, np.ndarray]:
    """Compute mean conditional character log-probability of order_n (3 or 4)
    across all contiguous known-letter windows. Unknowns, stops, and excluded signs break windows."""
    tab = np.full((101, 3), -2, dtype=np.int32)
    for i, v in enumerate(key + ["?"]):
        if v.isalpha():
            for j, ch in enumerate(v):
                tab[i, j] = ord(ch) - 97
        else:
            tab[i, 0] = -1
    a = tab[seqs]
    a[:, ~keep_mask, 0] = -1
    a[:, ~keep_mask, 1:] = -2
    a = a.reshape(len(seqs), -1)
    # Every sequence must have identical expansion-length pattern
    pad_mask = (a[0] != -2)
    assert np.all((a != -2) == pad_mask)
    a = a[:, pad_mask]
    m = a.shape[1] - (order_n - 1)
    h = a[:, :m].copy()
    ok = (h >= 0)
    for j in range(1, order_n):
        nxt = a[:, j:j + m]
        ok &= (nxt >= 0)
        h = 26 * h + nxt
    assert np.all(ok == ok[0])
    win_cols = ok[0]
    n_win = int(win_cols.sum())
    assert n_win > 0
    return n_win, logp[h[:, win_cols]].mean(axis=1)


def unshared_mask(pairs: list[str], dev_streams: dict[str, list[str]]) -> np.ndarray:
    known_4 = {tuple(s[i:i + 4]) for s in dev_streams.values() for i in range(len(s) - 3)}
    keep = np.ones(len(pairs), dtype=bool)
    for i in range(len(pairs) - 3):
        if tuple(pairs[i:i + 4]) in known_4:
            keep[i:i + 4] = False
    return keep


def checks(trimmed=False):
    dev = {r["doc"]: r["pairs"].split() for r in rows("development.tsv")}
    assert len(dev) == 9
    for n, pairs in dev.items():
        assert pairs == [t[3] for t in tape(n, "earlier" if n == "655" else "cipher")]
    key = list(KEY.values())
    models = {language: model(language + ("-trim" if trimmed else "")) for language in ("de", "fr")}
    targets = [("649b", "cipher"), ("649b", "644"), ("731", "cipher"), ("291", "cipher"),
               ("347", "cipher"), ("202", "earlier"), ("407", "earlier"),
               ("202", "cipher"), ("407", "cipher")]
    result = ["doc\tcopy\tmodel\tmask\tomitted\twindows\tnull\tobserved\tbest_null\tge\tdraws"]
    for index, (n, file) in enumerate(targets):
        print(n, file, flush=True)
        full = tape(n, file)
        pairs = [v[3] for v in full]
        phase = np.array([int(a.split(".")[-1]) - 1 for row in full for a in row[1:3]])
        z = np.array([int(p) if p.isdigit() else 100 for p in pairs], dtype=np.int32)
        seed = 2026121401 + index * 100
        count = 9999
        nulls = [
            ("tokens", gen_token_shuffles(z, key, count, seed + 1, large_batch=index >= 7)),
            ("keys_used", gen_key_redeals(z, key, count, seed + 2)),
            ("keys_all80", gen_key_redeals(z, key, count, seed + 3, all_cells=True)),
            ("slots", gen_token_shuffles(z, key, count, seed + 4, phase=phase, large_batch=index >= 7)),
        ]
        for language in (("de", "fr") if n in ("291", "347") else ("de",)):
            for name, mask in [("full", np.ones(len(z), bool)), ("unshared", unshared_mask(pairs, dev))]:
                for null, draws in nulls:
                    windows, scores = score_char_ngrams(np.vstack([z, draws]), mask, key, models[language])
                    ge = int(np.sum(scores[1:] >= scores[0] - 1e-10))
                    result.append("\t".join(map(str, (n, file, language, name, sum(~mask), windows, null,
                                                     f"{scores[0]:.6f}", f"{max(scores[1:]):.6f}", ge, count))))
    return "\n".join(result) + "\n"


if __name__ == "__main__":
    trimmed = "--trim" in sys.argv
    data = checks(trimmed)
    project("controls-trim.tsv" if trimmed else "controls.tsv", data, "--write" in sys.argv)
    print(len(data.splitlines()) - 1, "matched control comparisons")
