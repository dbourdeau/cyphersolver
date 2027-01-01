#!/usr/bin/env python3
"""CRLF-safe bundle verifier for delahuerta1924no20 (cyphersolver catalogue 11464).

Flags:
  --strict-lf             fail if any bundle text file has CRLF, CR, BOM, or em/en-dash
  --regen-sums            regenerate SHA256SUMS.txt (leaves NOTES.md and profile.json unlocked)
  --check-full-json PATH  verify numeric parity across reproduce_controls.py --full JSON, NOTES.md, and profile.json
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNLOCKED = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
TEXT_EXTS = {".py", ".md", ".txt", ".json", ".tsv"}
PATH_RE = re.compile(r"[A-Za-z]:\\|/Users/|/home/")
CODENAME_RE = re.compile(r"\b(?:helium|argon|neon|carbon|hydrogen|claude-opus|claude-fable)\b", re.I)
BARE_HASH_RE = re.compile(r"(?<!PR )(?<!issue )(?<!Issue )" + chr(35) + r"\d+")


def sha256_lf(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def tracked_files() -> list[Path]:
    return sorted(p for p in HERE.iterdir() if p.is_file() and p.name not in UNLOCKED)


def regen_sums() -> None:
    lines = [f"{sha256_lf(p)}  {p.name}" for p in tracked_files()]
    (HERE / "SHA256SUMS.txt").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"Regenerated SHA256SUMS.txt ({len(lines)} entries)")


def main() -> int:
    args = sys.argv[1:]
    if "--regen-sums" in args:
        regen_sums()
        return 0
    strict_lf = "--strict-lf" in args
    full_json_path = Path(args[args.index("--check-full-json") + 1]) if "--check-full-json" in args else None
    errors: list[str] = []

    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix.lower() not in TEXT_EXTS:
            errors.append(f"unexpected non-text file: {p.name}")

    sums_path = HERE / "SHA256SUMS.txt"
    if not sums_path.exists():
        errors.append("missing SHA256SUMS.txt")
    else:
        seen = set()
        for raw in sums_path.read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            digest, fname = raw.split("  ", 1)
            if fname in {"NOTES.md", "profile.json"}:
                errors.append(f"unlocked file must not be in SHA256SUMS.txt: {fname}")
            fp = HERE / fname
            if not fp.exists():
                errors.append(f"missing checksummed file: {fname}")
            elif sha256_lf(fp) != digest:
                errors.append(f"sha256 mismatch for {fname}")
            seen.add(fname)
        for p in tracked_files():
            if p.name not in seen:
                errors.append(f"tracked file missing from SHA256SUMS.txt: {p.name}")

    for p in sorted(HERE.iterdir()):
        if not p.is_file() or p.suffix.lower() not in TEXT_EXTS:
            continue
        raw = p.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"UTF-8 BOM detected: {p.name}")
        if strict_lf and (b"\r\n" in raw or b"\r" in raw):
            errors.append(f"CRLF/CR detected under --strict-lf: {p.name}")
        txt = raw.decode("utf-8")
        if "\u2014" in txt or "\u2013" in txt:
            errors.append(f"Unicode em/en-dash detected: {p.name}")
        if PATH_RE.search(txt) and p.name != Path(__file__).name:
            errors.append(f"leaked local path pattern in {p.name}")
        if CODENAME_RE.search(txt) and p.name != Path(__file__).name:
            errors.append(f"internal model codename in {p.name}")
        bad_hash = BARE_HASH_RE.findall(txt)
        if bad_hash:
            errors.append(f"bare/catalogue GitHub auto-link in {p.name}: {bad_hash[:5]}")

    if full_json_path is not None:
        data = json.loads(full_json_path.read_text(encoding="utf-8"))
        notes = (HERE / "NOTES.md").read_text(encoding="utf-8")
        prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
        pstr = json.dumps(prof, ensure_ascii=False)
        p46 = data["sibling_p46_clean_11465"]
        jt = data["joint_45_46"]
        n407 = data["sibling_1739_no407"]
        ctrls = data["controls"]
        ma = ctrls["model_a_m3_4row_modm"]
        mb = ctrls["model_b_twohalf"]
        m1 = ctrls["model_c1_flex98_joint"]
        m2 = ctrls["model_c2_unconstrained_joint"]
        me = ctrls["model_e_twocol_mixed"]
        mf = ctrls["model_f_realistic_half1_plant"]
        must_notes = [
            str(data["tokens"]), str(data["distinct"]),
            f"{data['ic_unigram']:.5f}", f"{data['ic_bigram']:.5f}",
            f"{data['ic_shifted_by_1_digit']:.5f}", f"{data['gof_chi2_97']:.2f}",
            f"{data['corr_d1_lag1']:.4f}", f"{data['corr_d1_lag1_p_two']:.4f}",
            f"{p46['line4_group4']}", f"{p46['ditto_part2_removed']}",
            str(p46["tokens"]), f"{p46['ic']:.5f}",
            f"{p46['p1_ic']:.5f}", f"{p46['p1_corr_d1']:.4f}",
            f"{p46['p2_dedup_corr_d1']:.4f}",
            str(p46["half1_max_run_le49"]), f"{p46['half1_run38_emp_p']:.4f}",
            str(p46["secondary_k104_comparison"]["split_k"]),
            f"{p46['secondary_k104_comparison']['joint_ic']:.5f}",
            str(jt["tokens"]), str(jt["distinct"]), f"{jt['ic']:.5f}",
            f"{jt['half1_ic']:.5f}", f"{jt['half2_ic']:.5f}",
            str(jt["n_rep_bigrams"]),
            f"{n407['raw_ic']:.5f}", f"{n407['btxz_collapsed_ic']:.5f}",
            f"{ma['rows'][0]['joint_max_ic']:.5f}",
            f"{ma['rows'][2]['joint_max_ic']:.5f}",
            f"{ma['no407_m26_max_ic']:.5f}",
            f"{mb['half_fold_c_plus_49']:.5f}",
            f"{mb['half_fold_99_minus_c']:.5f}",
            f"{mb['pair_fold_5x10_tens_best_ic']:.5f}",
            f"{mb['pair_fold_10x5_units_best_ic']:.5f}",
            f"{mb['sa_2x1200_real']:.4f}",
            f"{mb['sa_2x1200_null_mean']:.4f}",
            f"{m1['real']:.4f}", f"{m1['null_mean']:.4f}",
            f"{m2['real']:.4f}", f"{m2['null_mean']:.4f}",
            f"{me['real']:.4f}", f"{me['null_mean']:.4f}",
            f"{mf['real']:.4f}", f"{mf['null_mean']:.4f}",
            f"{mf['plant_char_acc_mean']*100:.2f}%",
            f"{mf['plant_char_acc_max']*100:.2f}%",
        ]
        for tok in must_notes:
            if tok not in notes:
                errors.append(f"NOTES.md missing --full JSON value: {tok}")
        for tok in [f"{data['ic_unigram']:.5f}", f"{jt['ic']:.5f}", str(jt["tokens"]),
                    f"{n407['btxz_collapsed_ic']:.5f}", str(p46["half1_max_run_le49"]),
                    f"{mf['real']:.4f}", f"{mf['plant_char_acc_mean']*100:.2f}%",
                    f"{mf['plant_char_acc_max']*100:.2f}%"]:
            if tok not in pstr:
                errors.append(f"profile.json missing --full JSON value: {tok}")
        if prof["documents"][0]["length"]["tokens"] != data["tokens"]:
            errors.append("profile.json tokens mismatch")
        if prof["documents"][0]["length"]["distinct"] != data["distinct"]:
            errors.append("profile.json distinct mismatch")

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1
    print(f"PASS: verify_{HERE.name}.py (strict_lf={strict_lf}, full_json={full_json_path is not None})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
