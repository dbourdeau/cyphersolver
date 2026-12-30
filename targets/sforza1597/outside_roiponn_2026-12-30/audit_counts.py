#!/usr/bin/env python3
"""Self-contained replay verification and strict Cyphersolver word-count audit for submission/."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_key(path: Path) -> dict:
    key = {}
    with path.open(encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("glyph"):
                continue
            parts = ln.split("\t")
            key[parts[0]] = parts[1]
    return key


def replay_r5450(trans_path: Path, key_path: Path):
    key = load_key(key_path)
    delims = {"/", ".", ","}
    out_lines, stream = [], []
    with trans_path.open(encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            parts = ln.split()
            lid = parts[0]
            words, cur = [], []
            for tok in parts[1:]:
                if tok in delims:
                    if cur:
                        words.append(cur)
                        cur = []
                else:
                    cur.append(tok)
            if cur:
                words.append(cur)
            dec = []
            for w in words:
                if len(w) == 1 and w[0].startswith("{"):
                    dec.append(w[0])
                else:
                    dec.append("".join(key[t] for t in w))
            out_lines.append(f"{lid}: " + " ".join(dec))
            for tok in dec:
                stream.append((lid, tok))
    return out_lines, stream


def replay_cluster1(trans_path: Path, key_path: Path):
    key = load_key(key_path)
    delims = {"/", ".", "..", "|", ","}
    nomens = {"star", "cc"}
    out_lines, stream = [], []
    with trans_path.open(encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            parts = ln.split()
            lid = parts[0]
            words, cur = [], []
            for tok in parts[1:]:
                if tok in delims:
                    if cur:
                        words.append(cur)
                        cur = []
                elif tok in nomens:
                    if cur:
                        words.append(cur)
                        cur = []
                    words.append([tok])
                else:
                    cur.append(tok)
            if cur:
                words.append(cur)
            dec = []
            for w in words:
                if w == ["star"]:
                    dec.append("[STAR]")
                elif w == ["cc"]:
                    dec.append("[CC]")
                else:
                    pt = "".join("" if key[t] == "_" else key[t] for t in w)
                    if pt:
                        dec.append(pt)
            out_lines.append(f"{lid}: " + " ".join(dec))
            for tok in dec:
                stream.append((lid, tok))
    return out_lines, stream


def verify_and_audit(name: str, replay_fn, trans_path: Path, key_path: Path, dec_path: Path, seg_path: Path):
    replayed_lines, stream = replay_fn(trans_path, key_path)
    saved_lines = [ln.rstrip("\n") for ln in dec_path.open(encoding="utf-8") if ln.strip()]
    assert replayed_lines == saved_lines, f"[{name}] Replay mismatch vs {dec_path.name}"

    seg_slots = []
    sure = holes = 0
    hole_list = []
    with seg_path.open(encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            parts = ln.split("\t")
            lid, raw, norm, st = parts[0], parts[1], parts[2], parts[3]
            if st == "SURE":
                sure += 1
            elif st == "HOLE":
                holes += 1
                hole_list.append(f"{lid}:{raw}")
            else:
                raise ValueError(f"[{name}] Unknown status {st!r}")
            if "#" in raw:
                continue
            if "+" in raw:
                for piece in raw.split("+"):
                    seg_slots.append(piece)
            else:
                seg_slots.append(raw)

    replay_slots = [tok for _, tok in stream]
    assert seg_slots == replay_slots, f"[{name}] Segmentation RAW_DECODE mismatch vs replay!"

    tot = sure + holes
    pct = 100.0 * sure / tot if tot else 0.0
    print(
        f"{name:10s}: [REPLAY 100% OK: {len(replayed_lines):2d} lines, {len(replay_slots):3d} slots] "
        f"{sure:3d} / {tot:3d} SURE ({pct:5.1f}%), {holes:2d} HOLES"
    )
    print(f"            HOLES -> {', '.join(hole_list)}")
    return sure, tot


def main():
    s1, t1 = verify_and_audit(
        "R5450",
        replay_r5450,
        HERE / "r5450/r5450_transcription.txt",
        HERE / "r5450/key.tsv",
        HERE / "r5450/decryption.txt",
        HERE / "r5450/segmentation.txt",
    )
    s2, t2 = verify_and_audit(
        "R5455",
        replay_cluster1,
        HERE / "cluster1_r5455_r5458/r5455_transcription.txt",
        HERE / "cluster1_r5455_r5458/key.tsv",
        HERE / "cluster1_r5455_r5458/r5455_decryption.txt",
        HERE / "cluster1_r5455_r5458/r5455_segmentation.txt",
    )
    s3, t3 = verify_and_audit(
        "R5458",
        replay_cluster1,
        HERE / "cluster1_r5455_r5458/r5458_transcription.txt",
        HERE / "cluster1_r5455_r5458/key.tsv",
        HERE / "cluster1_r5455_r5458/r5458_decryption.txt",
        HERE / "cluster1_r5455_r5458/r5458_segmentation.txt",
    )
    print("-" * 78)
    print(f"{'CLUSTER 1':10s}: {s2+s3:3d} / {t2+t3:3d} cipher words SURE ({100.0*(s2+s3)/(t2+t3):5.1f}%)")
    print(f"{'ALL 3 DOCS':10s}: {s1+s2+s3:3d} / {t1+t2+t3:3d} cipher words SURE ({100.0*(s1+s2+s3)/(t1+t2+t3):5.1f}%)")


if __name__ == "__main__":
    main()
