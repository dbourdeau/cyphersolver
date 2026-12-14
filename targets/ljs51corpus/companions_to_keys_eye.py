"""Write keys_eye records for the two companion ciphers, so the sign list and the 3D book carry them.

    python targets/ljs51corpus/companions_to_keys_eye.py

The companion ciphers were deciphered as targets of their own, with their own sign labels and keys:
  48r.8   targets/ljs51f48r/transcription.txt + key.json      (ff. 48r l.8 - 48v l.13, ending on 21r l.1-5)
  106v.6  targets/qaysarani1350/transcription.txt + key.json  (f. 106v l.6-12)
This turns each into keys_eye/<chain>.json in the shape tools/build_ljs51_viewer_analysis.py reads: cipher_lines
{"<folio>_l<nn>": "label label | label ..."} in reading order, alignment [[line key, position among signs, label,
letter, word]], key {label: {letter: count}}. Damage marks "(X)" keep the sign; a lost divider "[|]" is dropped (no
divider stands on the page). On 106v l.7 the damaged group (M) H (K) is not read (Elbaum, 23 Nov 2026): its three
signs carry no letter.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "targets" / "ljs51corpus" / "keys_eye"


def lines_48r():
    out = {}
    for l in (ROOT / "targets/ljs51f48r/transcription.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d+[rv])(\d\d) (.*)$", l.strip())
        if m:
            out[f"{m.group(1)}_l{m.group(2)}"] = m.group(3).split()
    return out


def lines_106v():
    out = {}
    for l in (ROOT / "targets/qaysarani1350/transcription.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d): (.*)$", l.strip())
        if m:
            out[f"106v_l{int(m.group(1)) + 5:02d}"] = m.group(2).split()
    return out


def record(chain, lines, key, label, source, unread=()):
    cl, al, counts, word, n = {}, [], {}, 1, 0
    for lk, toks in lines.items():
        seq, pos = [], 0
        for t in toks:
            if t == "[|]":
                continue
            if t == "|":
                seq.append("|"); word += 1; continue
            lab = t.strip("()")
            pos += 1; n += 1
            seq.append(lab)
            letter = None if (lk, pos) in unread else key.get(lab)
            al.append([lk, pos, lab, letter, word])
            if letter:
                counts.setdefault(lab, {}).setdefault(letter, 0)
                counts[lab][letter] += 1
            else:
                counts.setdefault(lab, {})
        cl[lk] = " ".join(seq)
    return {
        "chain_id": chain,
        "label": label,
        "source": source,
        "signs": n,
        "letters": sum(1 for r in al if r[3]),
        "cipher_lines": cl,
        "alignment": al,
        "key": counts,
        "measures": {"signs_total": n, "shapes": len(counts)},
        "direction": "right-to-left (reading order)",
    }


def main():
    k48 = {a: b for a, b in json.loads((ROOT / "targets/ljs51f48r/key.json").read_text(encoding="utf-8")).items()}
    k106 = json.loads((ROOT / "targets/qaysarani1350/key.json").read_text(encoding="utf-8"))["key"]
    recs = [
        record("48r.8", lines_48r(), k48,
               "key recovered in targets/ljs51f48r (companion study), applied sign by sign",
               "targets/ljs51f48r/transcription.txt, key.json"),
        record("106v.6", lines_106v(), k106,
               "key recovered in targets/qaysarani1350 (companion study), applied sign by sign",
               "targets/qaysarani1350/transcription.txt, key.json",
               unread={("106v_l07", 9), ("106v_l07", 10), ("106v_l07", 11)}),
    ]
    for r in recs:
        (OUT / f"{r['chain_id']}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(r["chain_id"], r["signs"], "signs,", r["letters"], "lettered,", len(r["key"]), "labels")


if __name__ == "__main__":
    main()
