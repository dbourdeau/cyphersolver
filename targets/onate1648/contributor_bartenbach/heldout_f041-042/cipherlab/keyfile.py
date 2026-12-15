"""Nomenclator keys as files: build them (crib), apply them (decode), and check them.

A key file is JSON:
    {"meta": {...provenance...},
     "entries": {"18": {"piece": "DE", "p": 0.97, "count": 41.0}, ...}}
``piece`` is the plaintext the token stands for ('' = null); ``p`` the model's confidence and
``count`` how many times the token was seen aligned in the source texts.
"""
from __future__ import annotations

import difflib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def from_crib(res, sources: dict, min_count: float = 0.5) -> dict:
    entries = {}
    for t, (s, p, c) in res.best().items():
        if t.startswith("=") or c < min_count:
            continue
        entries[t] = {"piece": s, "p": round(p, 4), "count": round(c, 2)}
    return {"meta": {"built": datetime.now(timezone.utc).isoformat(timespec="seconds"), **sources},
            "entries": entries}


def save(key: dict, path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(key, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def load(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def as_fixed(key: dict, min_prob: float = 0.8, min_count: float = 2.0) -> dict[str, str]:
    """Confident entries, as solver anchors {token: piece}."""
    return {t: e["piece"] for t, e in key["entries"].items() if e["p"] >= min_prob and e["count"] >= min_count}


def decode(tokens: list[str], key: dict, min_prob: float = 0.5, show_unknown: bool = True) -> str:
    out = []
    for t in tokens:
        if t == "|":
            out.append(" / ")
            continue
        if t.startswith("="):
            out.append(t[1:].lower())
            continue
        e = key["entries"].get(t)
        if e and e["p"] >= min_prob:
            out.append(e["piece"])
        elif show_unknown:
            out.append(f"[{t}]")
    return "".join(out)


def coverage(tokens: list[str], key: dict, min_prob: float = 0.5) -> dict:
    cipher = [t for t in tokens if t != "|" and not t.startswith("=")]
    known = {t for t, e in key["entries"].items() if e["p"] >= min_prob}
    freq = Counter(cipher)
    hit = sum(n for t, n in freq.items() if t in known)
    missing = [(t, n) for t, n in freq.most_common() if t not in known]
    return {"tokens": len(cipher), "covered_tokens": hit, "share": hit / max(1, len(cipher)),
            "distinct": len(freq), "covered_distinct": len(freq) - len(missing), "missing": missing}


def char_accuracy(decoded: str, reference: str) -> float:
    """Share of reference letters matched by the decoded text (order-preserving)."""
    sm = difflib.SequenceMatcher(None, decoded, reference, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / max(1, len(reference))


def shuffled(key: dict, rng) -> dict:
    """Control key: the same pieces dealt to the same tokens at random (keeps the piece distribution)."""
    toks = list(key["entries"])
    pieces = [key["entries"][t] for t in toks]
    order = rng.permutation(len(pieces))
    return {"meta": {"control": True}, "entries": {t: pieces[i] for t, i in zip(toks, order)}}
