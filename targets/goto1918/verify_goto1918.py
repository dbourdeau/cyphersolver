#!/usr/bin/env python3
"""CRLF-safe and cp1250-safe verifier for goto1918 (catalogue 7140).
Default mode checks only structural integrity, TSV/corpus audit, zero-write --verify, and frozen hashes
(never blocks maintainer edits to NOTES.md / profile.json).
Strict NOTES.md / profile.json formatting, zero-#<digits>, and numeric-parity checks run under --check-full-json PATH.
"""
import argparse, collections, hashlib, json, pathlib, re, subprocess, sys
FROZEN_FILES = ["controls_data.json", "frames.tsv", "reproduce_controls.py", "siblings_ja1918.tsv", "transcription.txt", "verify_goto1918.py"]
TEXT_FILES = ["NOTES.md", "SHA256SUMS.txt", "controls_data.json", "frames.tsv", "profile.json", "reproduce_controls.py", "siblings_ja1918.tsv", "transcription.txt", "verify_goto1918.py"]
UNLOCKED = {"NOTES.md", "profile.json"}
BIN_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".tif", ".tiff", ".pdf", ".bmp", ".webp"}
PATH_RE = re.compile(r"[A-Za-z]:\\|/Users/|/home/")
CODE_RE = re.compile(r"\b(?:gemini-[23]|claude-[34]|gpt-[45]|sonnet|opus|haiku|o[13]-mini|o[13]-pro)\b", re.I)
YARDLEY_BAN = ("blackchamber", "rufusalong", "missabbott", "mrgomez", "cryptographer")
ISSUE_REF_RE = re.compile(r"#\d+")

def nsha(p): return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
def regen(h):
  ls = [f"{nsha(h/f)}  {f}" for f in FROZEN_FILES]
  (h / "SHA256SUMS.txt").write_text("\n".join(ls) + "\n", encoding="utf-8", newline="\n")
  print(f"Regenerated SHA256SUMS.txt ({len(ls)} files)")
def meas(p):
  ls = [l for l in p.read_text(encoding="utf-8").replace("\r\n", "\n").splitlines() if l.strip() and not l.lstrip().startswith(("#", "=="))]
  ts = [t.strip(".,;:") or t for t in "\n".join(ls).split()]
  return ts, [t.lower() for t in ts if t != "[...]" and len(re.sub(r"[^a-zA-Z]", "", t)) == 10]
def doubts_of(p):
  m = re.search(r"^##\s+Transcription doubts\s*\n(.*?)(?=^##\s|\Z)", p.read_text(encoding="utf-8").replace("\r\n", "\n"), re.M | re.S)
  if not m: return None
  ad, d10 = set(), set()
  for s in (l.strip() for l in m.group(1).splitlines()):
    mt = re.match(r"^-\s+`?([a-zA-Z]+)`?\s+\(", s) if s.startswith("- ") else None
    if mt:
      t = mt.group(1).lower(); ad.add(t)
      if len(t) == 10: d10.add(t)
  return ad, d10
def fz(z): return f"+{z:.2f}" if z >= 0 else f"{z:.2f}"

def main():
  ap = argparse.ArgumentParser()
  ap.add_argument("--strict-lf", action="store_true")
  ap.add_argument("--regen-sums", action="store_true")
  ap.add_argument("--check-full-json", default=None)
  args = ap.parse_args(); here = pathlib.Path(__file__).resolve().parent
  if args.regen_sums: regen(here); return 0
  errs = []; e = errs.append
  for p in here.rglob("*"):
    if p.is_file() and p.suffix.lower() in BIN_EXTS: e(f"binary:{p.name}")
  for fn in TEXT_FILES:
    p = here / fn
    if not p.is_file(): e(f"missing:{fn}"); continue
    raw = p.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"): e(f"BOM:{fn}")
    if args.strict_lf and b"\r\n" in raw: e(f"CRLF:{fn}")
    tx = raw.decode("utf-8")
    if fn not in UNLOCKED and ("\u2014" in tx or "\u2013" in tx): e(f"dash:{fn}")
    if fn != "verify_goto1918.py":
      if PATH_RE.search(tx): e(f"path:{fn}")
      if CODE_RE.search(tx): e(f"codename:{fn}")
  rc_p = here / "reproduce_controls.py"
  if rc_p.is_file():
    rctx = rc_p.read_text(encoding="utf-8")
    if "LM_BLOB" in rctx or "import lzma" in rctx or "import base64" in rctx: e("blob_leftover")
  cd_p = here / "controls_data.json"
  if cd_p.is_file():
    cd_tx = cd_p.read_text(encoding="utf-8")
    cd_low = cd_tx.lower()
    for bad in YARDLEY_BAN:
      if bad in cd_low: e(f"yardley:{bad}")
    cd = json.loads(cd_tx)
    prov = cd.get("provenance", {})
    for pk, sk in (("ja_slices_provenance", "ja_slices"), ("ja_mixed_slices_provenance", "ja_mixed_slices"), ("en_slices_provenance", "en_slices")):
      if len(prov.get(pk, [])) != 20 or len(cd.get(sk, [])) != 20: e(f"prov:{pk}")
    if not prov.get("ja_train_sources") or not prov.get("en_train_sources"): e("prov:train")
    ja_tr_ids = {x.get("item_id") for x in prov.get("ja_train_sources", [])}
    for sp_rec in prov.get("ja_slices_provenance", []):
      if "source_docs" not in sp_rec or "source_pool" in sp_rec: e("prov:jasl_doc"); break
      if sp_rec["source_docs"] in ja_tr_ids: e(f"prov:jasl_leak:{sp_rec['source_docs']}")
    ja_sl_cat = "".join(cd.get("ja_slices", []))
    for mk in ("dainanahyakusanjuunanagou", "daisanbyakurokujunanagoushikyuukonpan"):
      if mk in ja_sl_cat: e(f"prov:ja_marker:{mk}")
    if len({x.get("doc_id") for x in prov.get("en_slices_provenance", [])}) != 4: e("prov:en4docs")
  p10_t, _ = meas(here / "transcription.txt"); p10_94 = set()
  for t in p10_t:
    cl = re.sub(r"[^a-zA-Z]", "", t).lower()
    if len(cl) == 10: p10_94.update(cl[i:i+2] for i in range(0, 10, 2))
    elif len(cl) == 9 and cl.startswith("ododsi"): p10_94.update(["od", "od", "si", "go"])
    elif len(cl) == 9 and cl.endswith("seisfyin"): p10_94.update(["se", "is", "fy", "in"])
    elif len(cl) == 9 and cl.startswith("eunamu"): p10_94.update(["eu", "na", "mu"])
    elif len(cl) == 11 and cl.startswith("bocaza"): p10_94.update(["bo", "ca", "za"])
  sib_p = here / "siblings_ja1918.tsv"
  if sib_p.is_file():
    stx = sib_p.read_text(encoding="utf-8"); yd, rows = set(), []
    for ln in stx.splitlines():
      if not ln.strip() or ln.startswith(("#", "slot\t")): continue
      cs = ln.split("\t")
      if len(cs) != 8: e(f"badrow:{ln}"); continue
      rows.append(cs)
      if cs[1] == "closing_clause" and "sydney_1916" in cs[6]: e(f"syd:{cs[0]}")
      if cs[6] == "context_inferred" and (cs[4] or not cs[5]): e(f"ctx:{cs[0]}")
      if (cs[7] == "yes") != (cs[2] in p10_94): e(f"sh:{cs[0]}")
      if cs[7] == "yes": yd.add(cs[2])
    if len(rows) != 113: e(f"nslots:{len(rows)}")
    if len(yd) != 30: e(f"yes_d:{len(yd)}")
    ns = {}; exec(compile(rc_p.read_text(encoding="utf-8"), "reproduce_controls.py", "exec"), ns)
    sm = {n: t for n, _, t in ns["P28_SEGS"]}; sm["closing_clause"] = sm["post_117_2"]
    for c in rows:
      if c[6] == "context_inferred" and c[5].rstrip("?") not in sm.get(c[1], ""): e(f"seg:{c[0]}")
    gl = {c[2] for c in rows if c[3] or c[4] or c[5]}; cp = {c[2] for c in rows if c[6] == "context_inferred"}
    for k, v in ns["SINGLE_EXT"].items():
      if k not in ns["SINGLE_HIGH"] and k not in gl: e(f"sext:{k}")
      if len(v) != 1: e(f"sextlen:{k}")
    for k, v in ns["TIER2_SIBLING_GLOSS"].items():
      if k not in gl and not str(v).startswith("p11_s"): e(f"t2:{k}")
    if ns["TIER2_SIBLING_GLOSS"].get("aj") != "p11_s109" or ns["TIER2_SIBLING_GLOSS"].get("oj") != "p11_s110": e("t2_slot")
    pc = collections.Counter(c[2] for c in rows)
    for c in rows:
      if c[6] == "repeat_inferred" and pc[c[2]] < 2: e(f"rep:{c[0]}")
    for k in ns["PROPOSED_REPEATS"]:
      if k not in ns["YARDLEY_KANA"] and pc[k] < 2: e(f"prep:{k}")
    pl = ns["load_payload"](here); mv = pl["mixed_lm"]["vocab"]; vs = set(mv)
    if [w for w in mv if len(w) == 1 and not w.isdigit() and w not in "aeioun"]: e("bare_c")
    if len(mv) < 115: e(f"vocab:{len(mv)}")
    if [w for w in mv if re.search(r"kk|pp|tt|ss|kyo|cho|sho|shu|chu|(?<![iy])jo|(?<![iy])ju", w)]: e("hep")
    if {t for sl in pl["ja_mixed_slices"] for t in sl if t not in vs}: e("oov")
    mb = pl["mixed_lm"]["b"]
    if not all("|" in k and isinstance(v, (int, float)) for k, v in mb.items()): e("bflat")
    if sum(1 for k in mb if "|" in k and any(ch.isdigit() for p in k.split("|") for ch in p)) < 25: e("db<25")
    ftc = pl.get("fixed_train_counts", {})
    for k, v in ns["FIXED_4D"].items():
      if v not in vs: e(f"f4d_oov:{k}")
      elif k in ftc and ftc[k] < 5: e(f"f4d_cnt:{k}")
      elif k not in ftc and pl["mixed_lm"]["u"].get(v, -99) <= -7.0: e(f"f4d_u:{k}")
    if any("sufu" in w for w in mv) or any("sufu" in t for sl in pl["ja_mixed_slices"] for t in sl): e("sufu")
    if max(pl["ja_lm"]["t"].values()) <= -1.0: e("jalt")
    if max(pl["en_lm"]["t"].values()) <= -1.0: e("enlt")
    if any("sanbyakugojugo" in s for s in pl["ja_slices"]): e("s350")
    if len(pl["ja_slices"]) != 20 or not all(150 <= len(s) <= 160 for s in pl["ja_slices"]) or len(set(pl["ja_slices"])) != 20: e("jasl")
    if len(pl["ja_mixed_slices"]) != 20 or not all(85 <= len(s) <= 95 for s in pl["ja_mixed_slices"]) or len({tuple(s) for s in pl["ja_mixed_slices"]}) != 20: e("jamsl")
    if len(pl["en_slices"]) != 20 or not all(len(s) == 150 for s in pl["en_slices"]) or len(set(pl["en_slices"])) != 20: e("ensl")
    if "ミギタメサンコウ" in stx: e("kundoku")
    for q in ("uh","go","ar","my","ka","ol","so","el","wy","ny","ay","zi","su","xi","iy","xu","op","iz"):
      if q not in cp: e(f"ctxm:{q}")
  sp_f = here / "SHA256SUMS.txt"
  if sp_f.is_file():
    rec = {}
    for s in (l.strip() for l in sp_f.read_text(encoding="utf-8").splitlines() if l.strip()):
      ps = s.split()
      if len(ps) != 2 or ps[1] in UNLOCKED: e(f"sum:{s}"); continue
      rec[ps[1]] = ps[0]
    for fn in FROZEN_FILES:
      if fn not in rec or ((here / fn).is_file() and nsha(here / fn) != rec[fn]): e(f"hash:{fn}")
  bef = {p.name: p.stat().st_mtime_ns for p in here.iterdir() if p.is_file()}
  r = subprocess.run([sys.executable, "-B", str(rc_p), "--verify"], capture_output=True, text=True, encoding="utf-8", errors="replace")
  aft = {p.name: p.stat().st_mtime_ns for p in here.iterdir() if p.is_file()}
  if r.returncode != 0 or bef != aft: e("verify_run")
  else:
    if "clean13" in r.stdout.lower(): e("clean13")
    d = json.loads(r.stdout); pr = json.loads((here / "profile.json").read_text(encoding="utf-8"))
    ts, a10 = meas(here / "transcription.txt")
    if pr.get("target") != "goto1918" or pr["documents"][0]["id"] != "7140": e("ids")
    if pr["documents"][0]["length"]["tokens"] != len(ts) or pr["documents"][0]["length"]["distinct"] != len(set(ts)): e("len")
    if d["S_all_10letter"]["n_groups"] != len(a10): e("ngrp_all")
    for q in ("sibling_p11_p28_alignment","structural_5plus5_joint","codebook_ordering_test","dual_tier_p10_projection","odd_group_edit_invariance","S_b13080295100_4","shenbao_crib_screen","out_of_sample_tier2_bigram_validation","numeral_stride_and_2d_chart_test","yardley_1919_cross_edition_test"):
      if q not in d: e(f"key:{q}")
    sp = d.get("sibling_p11_p28_alignment", {})
    if sp.get("p11_pair_slots") != 113 or sp.get("p28_kana_len") != 214: e("sp")
    nsd = d.get("numeral_stride_and_2d_chart_test", {})
    if nsd.get("n_pooled_clean_pairs") != 110 or nsd.get("n_distinct_letters") != 25 or nsd.get("q_count") != 0: e("qfree")
    if nsd.get("dictionaries", {}).get("cv_vc_no_q", {}).get("r2", 0) < 0.9999 or nsd.get("fit7_cc0_no_q", {}).get("r2", 0) < 0.999: e("str2")
    y19 = d.get("yardley_1919_cross_edition_test", {})
    if y19.get("n_pairs") != 275 or y19.get("q_count") != 0: e("y19")
  if args.check_full_json:
    for fn in ("NOTES.md", "profile.json", "frames.tsv", "transcription.txt", "siblings_ja1918.tsv", "reproduce_controls.py", "controls_data.json"):
      tx = (here / fn).read_text(encoding="utf-8")
      hits = ISSUE_REF_RE.findall(tx)
      if hits: e(f"hashref:{fn}:{hits[:3]}")
    nt = (here / "NOTES.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    pt = (here / "profile.json").read_text(encoding="utf-8")
    fj = json.loads(pathlib.Path(args.check_full_json).read_text(encoding="utf-8"))
    if any(c.get("role") == "solution" for c in json.loads(pt)["outcome"]["credits"]): e("sol_role")
    if "24/5 -18" not in nt or "24/5 -18" not in pt or "24/5 -18" not in (here / "transcription.txt").read_text(encoding="utf-8"): e("date24")
    if "gajojodny" not in nt or "gajojodny" not in pt: e("gajojodny")
    if "oj~p11_s110" not in nt or "aj~p11_s109" not in nt: e("slot_lbl_nt")
    if "## Summary" not in nt: e("nosummary")
    ts, a10 = meas(here / "transcription.txt"); db = doubts_of(here / "NOTES.md")
    s10 = len(a10) if db is None else sum(t not in db[1] for t in a10)
    if db is None: e("no_doubts")
    elif fj["S_strict_clean"]["n_groups"] != s10: e("ngrp_strict")
    mg = re.search(r"^##\s+Remaining gaps\s*\n(.*?)(?=^##\s|\Z)", nt, re.M | re.S)
    if not mg: e("nogaps")
    else:
      for gl in (l.strip() for l in mg.group(1).splitlines() if l.strip().startswith("- ")):
        if not re.match(r"^-\s+.+\s-\sblocker:\s[a-z-]+;\s+.+", gl): e(f"gap:{gl}")
    if fj["fixed_ja_rowwise"]["n_fixed_tokens"] != fj["controls_n20"]["model4b_fixed_ja_rowwise"]["n_fixed_tokens"]: e("fixtok")
    sib = fj["sibling_p11_p28_alignment"]; n6, n8 = sib["null_hard_pinned_step6"], sib["null_hard_pinned_step8"]
    dtp = fj["dual_tier_p10_projection"]
    cov, ctok = dtp["n_covered_distinct"], dtp["n_covered_tokens"]
    ucov, uctok = dtp["n_unambiguous_distinct"], dtp["n_unambiguous_tokens"]
    ptot, pdist = fj["fixed_ja_rowwise"]["n_pairs"], fj["fixed_ja_rowwise"]["n_distinct_pairs"]
    for nd in (f"{n6['mean']}", f"max `{n6['max']}`", f"{n8['mean']}", f"max `{n8['max']}`", sib["yardley_strict_as_o_max_step6"], sib["yardley_hard_pinned_max_step6"], sib["proposed_repeats_max_step6"], sib["proposed_repeats_implicit_go_max_step6"], f"{cov}/{pdist}", f"{ctok}/{ptot}", f"{ucov}/{pdist}", f"{uctok}/{ptot}"):
      if nd not in nt: e(f"N:{nd}")
    for nd in (f"mean {n6['mean']}, max {n6['max']}", f"mean {n8['mean']}, max {n8['max']}", sib["yardley_strict_as_o_max_step6"], sib["yardley_hard_pinned_max_step6"], sib["proposed_repeats_max_step6"], sib["proposed_repeats_implicit_go_max_step6"], f"{cov}/{pdist}", f"{ctok}/{ptot}", f"{ucov}/{pdist}", f"{uctok}/{ptot}", f"{ptot} pairs / {pdist} types"):
      if nd not in pt: e(f"P:{nd}")
    for sk in ("S_strict_clean", "S_all_10letter", "S_p11_10letter", "S_joint_p10_p11_10letter", "S_b13080295100_4", "S_satoru8"):
      ys = fj[sk]["h3_fixed_token_count"]
      if f"| `{sk}` |" in nt:
        row_m = re.search(rf"\| `{sk}` \|[^\n]+", nt)
        if not row_m or not row_m.group(0).rstrip().endswith(f"| {ys} |"): e(f"ys:{sk}:{ys}")
    for k, v in fj["controls_n20"].items():
      zs = fz(v["z"])
      if zs not in nt or f"z={zs}" not in pt: e(f"z:{k}:{zs}")
    for st in ("23/23", "45/48", "47/48", "extended_22", "ミギタメサンコウ", "stage01_", "stage03_", "stage04_", "Numeral Linear-Stride Law"):
      if st in nt or st in pt: e(f"stale:{st}")
    m4c = fj["controls_n20"]["model4c_fixed_tier12_rowwise"]; m4d = fj["controls_n20"].get("model4d_fixed_tier12_ctx_rowwise", {}); m4e = fj["controls_n20"].get("model4e_stride_sydney_coupled", {})
    if len(m4c.get("seed_stability_z", {})) != 5 or m4c.get("sa_top_5seeds", {}).get("ta", 0) < 1 or "consensus_ge4_5seeds" not in m4c or "as_wo_matched_n20" not in m4c or "as_wo_same_mask_raw_ll" not in m4c or len(m4d.get("seed_stability_z", {})) != 5 or len(m4e.get("seed_stability_z", {})) != 5 or "freq_ge2_acc" not in m4e or "freq_eq1_acc" not in m4e: e("m4cde")
    oos = fj.get("out_of_sample_tier2_bigram_validation", {})
    if oos.get("rowwise", {}).get("n_edges", 0) != 31 or not oos.get("row_wrap_ij_bo", {}).get("p10_ij_bo_hatsu") or not oos.get("hepburn_null_ur_matched_card"): e("oos")
    for nd in (f"p={oos['rowwise']['hepburn']['p_ge']}", fz(m4c["as_wo_matched_n20"]["z"]), str(fj["numeral_stride_and_2d_chart_test"]["fit7_cc0_no_q"]["r2"]), str(fj["numeral_stride_and_2d_chart_test"]["dictionaries"]["cv_vc_no_q"]["r2"]), fz(m4c["seed_stability_mean_z"]), fz(m4e["seed_stability_mean_z"]), str(m4e["freq_ge2_acc"]), str(m4e["freq_eq1_acc"])):
      if nd not in nt or nd not in pt: e(f"par:{nd}")
    cl = fj.get("crib_lock_r2c2_r2c3", {})
    if not cl or f"{cl['shuffle_94_full_10pair_ge']}/{cl['n_shuffle']}" not in nt: e("cl")
    else:
      for pk in ("p_single_6fixed_wildcard_X", "p_single_8fixed_with_ay"):
        if f"{cl[pk]:.3e}" not in nt or f"{cl[pk]:.3e}" not in pt: e(f"cl:{pk}")
  if errs:
    for x in errs: print("FAIL:", x)
    return 1
  print("PASS: goto1918 bundle verified (hashes, hygiene, security, controls_data provenance, zero-write verify, TSV audit" + (", & full numeric parity)." if args.check_full_json else ")."))
  return 0

if __name__ == "__main__": raise SystemExit(main())
