#!/usr/bin/env python3
"""Deterministic replay verifier for targets/stade1710b (Gyllenstierna, Stade, 6 Nov 1710)."""
import pathlib, re, sys

DIR = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and parts[0].isdigit():
            key[parts[0]] = parts[1].strip("⟨⟩")
    return key


def decode_token(tok: str, key: dict[str, str]) -> tuple[str, bool]:
    uml = tok.endswith("u")
    base = tok[:-1] if uml else tok
    if base in key:
        val = key[base]
        if uml:
            val = val.replace("a", "ä").replace("o", "ö").replace("u", "ü")
        return val, True
    return f"‹{tok}›", False


def decode_file(trans_path: pathlib.Path, key: dict[str, str]) -> tuple[str, int, int, list[str]]:
    out = []
    total = 0
    known = 0
    unknowns = []
    for line in trans_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(M\d+|K\w+):", line)
        if not m:
            out.append(line)
            continue
        parts = re.split(r"(\[[^\]]*\])", line[len(m.group(0)):])
        dec_parts = []
        for p in parts:
            if p.startswith("["):
                dec_parts.append(p)
            else:
                toks = []
                for t in p.split():
                    if re.match(r"^\d+u?$", t):
                        total += 1
                        v, ok = decode_token(t, key)
                        if ok:
                            known += 1
                        else:
                            unknowns.append(t)
                        toks.append(v)
                    else:
                        toks.append(t)
                if toks:
                    dec_parts.append(" ".join(toks))
        out.append(f"{m.group(1)}: " + " ".join(x for x in dec_parts if x))
    return "\n".join(out) + "\n", total, known, unknowns


def main() -> int:
    write_mode = "--write" in sys.argv
    key = load_key(DIR / "key.tsv")
    pairs = [
        ("transcription_mullern.txt", "decryption_mullern.txt"),
        ("transcription_king.txt", "decryption_king.txt"),
    ]
    all_ok = True
    tot_all = kn_all = 0
    for tr_name, dec_name in pairs:
        dec_text, total, known, unks = decode_file(DIR / tr_name, key)
        tot_all += total
        kn_all += known
        dec_path = DIR / dec_name
        if write_mode:
            dec_path.write_text(dec_text, encoding="utf-8")
        else:
            existing = dec_path.read_text(encoding="utf-8") if dec_path.exists() else ""
            if existing != dec_text:
                print(f"MISMATCH in {dec_name}!", file=sys.stderr)
                all_ok = False
        print(f"{tr_name:28s} -> {dec_name:24s}: {known:4d}/{total:4d} ({100*known/total:.2f}%) decoded, open={sorted(set(unks))}")
    print(f"TOTAL: {kn_all}/{tot_all} ({100*kn_all/tot_all:.2f}%) decoded across {len(key)} key entries")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
