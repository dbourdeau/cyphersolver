#!/usr/bin/env python3
"""Strict mechanical word counter for HHStA RK Maximiliana 32-2-6, view 16.
Reports both:
  1. Reconciled key-open reading (reading_32-2-6_view16.md): 95/102 exact (7 strict holes).
  2. Conservative blind-copy counts against Brice Dudout's unmodified 27 Dec 2026 blind copy
     (transcription/32-2-6_view16.txt): 69/102 strictly unchanged and unmarked (33 holes),
     and 78/102 accepting verbatim ?(...) shape descriptions of unlisted fol. 385r signs.
"""
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
READING = os.path.join(HERE, "reading_32-2-6_view16.md")
TX_BLIND1 = os.path.join(HERE, "transcription", "32-2-6_view16.txt")
TX_FOL385 = os.path.join(HERE, "transcription", "32-2-6_view16_fol385r.txt")
KEY_FILE = os.path.join(HERE, "key_fol385r.tsv")

# Words among the 95 unmarked words whose tokens differ between 32-2-6_view16.txt (27 Dec blind)
# and 32-2-6_view16_fol385r.txt (key-open copy), partitioned by diff kind:
# - 9 words touched ONLY by verbatim ?(...) shape descriptions of unlisted fol. 385r signs:
BLIND1_DESCR_ONLY = {
    "aliquorum", "curabant", "defuerunt", "quesiuerunt",
    "quod", "se", "Paulus", "sententia", "confusione",
}
# - 17 words touched by relabellings / LEGEND2 splits (9 splits + 8 re-reads):
BLIND1_RELABELLED = {
    "turbare", "impedire", "uilla", "Prosperum", "inituri",
    "Crema", "uoluisset", "Cremam", "intellecta", "loco",
    "Laude", "uoto", "successit", "malorum", "ipsi", "possent", "hunc",
}


def count_reading(path):
    stream = []
    for raw in open(path, encoding="utf-8"):
        m = re.match(r"^- \*\*([A-Za-z0-9_]+):\*\*\s*(.+)$", raw.strip())
        if not m:
            continue
        txt = re.sub(r"/[^/]+/", "", m.group(2)).replace("`", "").strip()
        for t in txt.split():
            if not t or t in ("-", "="):
                continue
            if stream and (stream[-1].endswith("-") or stream[-1].endswith("=")):
                prev = stream[-1][:-1]
                cur = t[1:] if t.startswith(("-", "=")) else t
                stream[-1] = prev + cur
            else:
                stream.append(t[1:] if t.startswith(("-", "=")) else t)

    exact, marked, unread = [], [], []
    for w in stream:
        if "[..]" in w or w == "[..]":
            unread.append(w)
        elif "[" in w:
            marked.append(w)
        else:
            exact.append(w)
    return stream, exact, marked, unread


def load_tx(path):
    res = {}
    for raw in open(path, encoding="utf-8"):
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        m = re.match(r"^(L\d+)\s+(.*)$", s)
        if not m:
            continue
        res[m.group(1)] = re.findall(r"/[^/]+/|\?\([^)]+\)|~~|\S+", m.group(2))
    return res


def count_token_identity():
    b1, chk = load_tx(TX_BLIND1), load_tx(TX_FOL385)
    same = total = 0
    for i in range(1, 16):
        l = f"L{i}"
        t1, t2 = list(b1[l]), list(chk[l])
        if l == "L10":
            t1 = t1[:-2] + ["ct /maximus/"]
            t2 = t2[:-1] + ["/et maxime/"]
        assert len(t1) == len(t2), f"Length mismatch on {l}"
        for a, b in zip(t1, t2):
            if b.startswith("/"):
                continue
            total += 1
            if a == b:
                same += 1
    return same, total


st, ex, mk, un = count_reading(READING)
n = len(st)
holes_strict = len(mk) + len(un)
same_toks, total_toks = count_token_identity()

# Verify that each diff-touched word occurs cleanly once among the 95 exact words
assert BLIND1_DESCR_ONLY.isdisjoint(BLIND1_RELABELLED)
assert BLIND1_DESCR_ONLY.issubset(set(ex))
assert BLIND1_RELABELLED.issubset(set(ex))
n_descr = len(BLIND1_DESCR_ONLY)
n_relab = len(BLIND1_RELABELLED)
blind_strict = len(ex) - n_descr - n_relab
blind_with_descr = len(ex) - n_relab

print("=== 32-2-6 view 16 (2 Aug 1514) ===")
print(f"  Total cipher words:                       {n}")
print(f"  Blind-copy strict (unchanged & unmarked): {blind_strict}/{n} = {blind_strict/n:.4f} (holes: {n - blind_strict})")
print(f"  Blind-copy + verbatim ?(...) shapes:      {blind_with_descr}/{n} = {blind_with_descr/n:.4f} (holes: {n - blind_with_descr})")
print(f"  Reconciled key-open exact (0 marks):      {len(ex)}/{n} = {len(ex)/n:.4f} (strict holes: {holes_strict})")
print(f"  Marked ([...] words):                     {len(mk)}/{n} = {len(mk)/n:.4f}")
print(f"  Unread holes ([..]):                      {len(un)}/{n} = {len(un)/n:.4f}")
print(f"  Cipher tokens identical to 27 Dec blind:  {same_toks}/{total_toks} = {same_toks/total_toks:.4f}")
