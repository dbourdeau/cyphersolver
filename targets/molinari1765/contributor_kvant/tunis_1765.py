"""Reproducerbar analys och nyckelrekonstruktion för Tunisien 1765–1770 (R0003585).

Följer den låsta planen i planer/2026-12-07-tunis-1765-1770.md:
- Träning: 12 franska CT-halvsidor ur avskrift/D/ (00062_R, 00108_L/R, 00133_L/R[1-13],
  00134_L, 00149_L/R, 00155_R[4-13], 00156_L[1-5], 00364_L, 00364_R[1-5]).
- Grind A (100 % blint hållprov): 00172_L + 00172_R (helt orörd under träning).
- Grind B (4 oavkodade måltexter C1–C4): 00364_R[6-10] (+ dubblett 00366_R),
  00150_L[2-3] (+ dubblett 00153_L), 00156_L[6] (+ dubblett 00158_L), 00133_R[14] (+ 00138_L).

Använder uteslutande projektets egen motor:
  chiffer.nomenklator.hitta_ankare_automatiskt
  chiffer.nomenklator.dela_med_ankare
  chiffer.nomenklator.trana_stavelse_em
  chiffer.ngram (fr17)
Noll manuella frön!
"""
import csv
import json
import random
import re
import statistics
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

from chiffer import ngram, nomenklator

ROT = Path(__file__).resolve().parents[1]
D_DIR = ROT / "data/cache/sverige/tunis1765/avskrift/D"
UT = ROT / "rapporter/tunis_1765"
UT.mkdir(parents=True, exist_ok=True)


def norm_fr(t: str) -> str:
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", t)


def segment_tunis(s: str) -> tuple[list[tuple[int, str]], float]:
    """Viterbi-segmentering för Molinaris prefixfria 3-siffersnomenklator.

    Giltiga 3-sifferskoder: [1-6][1-9][1-7] (samt 698 som chifferblock-markör).
    En-siffriga blindtecken (bevisade via dubblettkorskontroll 00364_R vs 00366_R):
    '0' (gratis) och '9' (låg kostnad; '7'/'8' högre kostnad endast om fas annars bryts).
    """
    n = len(s)
    INF = 1e9
    dp = [INF] * (n + 1)
    back: list[tuple[int, str | None] | None] = [None] * (n + 1)
    dp[0] = 0.0
    for i in range(n):
        if dp[i] >= INF:
            continue
        c = s[i]
        if c == "0":
            if dp[i] < dp[i + 1]:
                dp[i + 1] = dp[i]
                back[i + 1] = (i, None)
        elif c == "9":
            if dp[i] + 0.4 < dp[i + 1]:
                dp[i + 1] = dp[i] + 0.4
                back[i + 1] = (i, None)
        elif c in "78":
            if dp[i] + 1.5 < dp[i + 1]:
                dp[i + 1] = dp[i] + 1.5
                back[i + 1] = (i, None)

        if i + 3 <= n:
            tok = s[i : i + 3]
            if tok[0] in "123456" and tok[1] != "0" and tok[2] in "1234567":
                cost = 0.0
            elif tok == "698":
                cost = 0.05
            elif tok == "960":
                cost = 0.25
            elif tok[0] in "789" and tok[1] != "0" and tok[2] != "0":
                cost = 1.2
            else:
                cost = 5.0
            if dp[i] + cost < dp[i + 3]:
                dp[i + 3] = dp[i] + cost
                back[i + 3] = (i, tok)

    end = n if dp[n] < INF else max(i for i in range(n + 1) if dp[i] < INF)
    toks: list[tuple[int, str]] = []
    cur = end
    while cur > 0:
        step = back[cur]
        assert step is not None
        prev, tok = step
        if tok is not None:
            toks.append((prev, tok))
        cur = prev
    toks.reverse()
    return toks, dp[end]


def las_rader(fn: str) -> list[dict]:
    with open(D_DIR / fn, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def ladda_traningsdokument():
    brev_spec = [
        ("00062_R", ["R0003585_00062_R.tsv"], set()),
        ("00108", ["R0003585_00108_L.tsv", "R0003585_00108_R.tsv"], set()),
        ("00133", ["R0003585_00133_L.tsv", "R0003585_00133_R.tsv"], {("R0003585_00133_R.tsv", "14")}),
        ("00134_L", ["R0003585_00134_L.tsv"], set()),
        ("00149", ["R0003585_00149_L.tsv", "R0003585_00149_R.tsv"], set()),
        (
            "00155_156",
            ["R0003585_00155_R.tsv", "R0003585_00156_L.tsv"],
            {
                ("R0003585_00155_R.tsv", "1"),
                ("R0003585_00155_R.tsv", "2"),
                ("R0003585_00155_R.tsv", "3"),
                ("R0003585_00156_L.tsv", "6"),
            },
        ),
        (
            "00364",
            ["R0003585_00364_L.tsv", "R0003585_00364_R.tsv"],
            {("R0003585_00364_R.tsv", str(r)) for r in range(6, 11)},
        ),
    ]
    docs = []
    for nm, fl, skip in brev_spec:
        rows = [r for fn in fl for r in las_rader(fn) if (fn, r["rad"]) not in skip]
        s = "".join(r["siffror"] for r in rows)
        raw = " ".join(r["klartext"] for r in rows)
        kt = norm_fr(raw)
        toks = [t for _, t in segment_tunis(s)[0]]
        docs.append((nm, toks, kt, raw))
    return docs


def perm_test(toks: list[str], tabell: dict[str, str], m_fr, facit: str | None = None, n_perm: int = 1000, seed: int = 1765):
    rng = random.Random(seed)
    keys = list(tabell.keys())
    vals = list(tabell.values())
    obs_dec = "".join(tabell.get(t, "") for t in toks)
    obs_bpt = m_fr.bpt(obs_dec)
    obs_sm = SequenceMatcher(None, obs_dec, facit, autojunk=False).ratio() if facit is not None else None

    bpts, sms = [], []
    for _ in range(n_perm):
        pv = vals[:]
        rng.shuffle(pv)
        pt = dict(zip(keys, pv))
        d = "".join(pt.get(t, "") for t in toks)
        bpts.append(m_fr.bpt(d))
        if facit is not None:
            sms.append(SequenceMatcher(None, d, facit, autojunk=False).ratio())

    bpt_mean = statistics.mean(bpts)
    bpt_sd = statistics.stdev(bpts)
    res = {
        "obs_bpt": obs_bpt,
        "null_bpt_mean": bpt_mean,
        "null_bpt_sd": bpt_sd,
        "null_bpt_min": min(bpts),
        "z_bpt": (bpt_mean - obs_bpt) / bpt_sd if bpt_sd > 0 else 0.0,
        "beat_bpt": sum(1 for x in bpts if obs_bpt < x),
        "n_perm": n_perm,
    }
    if facit is not None and obs_sm is not None:
        sm_mean = statistics.mean(sms)
        sm_sd = statistics.stdev(sms)
        res.update({
            "obs_sm": obs_sm,
            "null_sm_mean": sm_mean,
            "null_sm_sd": sm_sd,
            "null_sm_max": max(sms),
            "z_sm": (obs_sm - sm_mean) / sm_sd if sm_sd > 0 else 0.0,
            "beat_sm": sum(1 for x in sms if obs_sm > x),
        })
    return obs_dec, res


def main():
    m_fr = ngram.ladda("fr17", n=5)
    docs = ladda_traningsdokument()

    # 255 = skiljetecken ('.') och 698 = blockmarkör -> utelämnas i bokstavs-EM
    NO_CHAR = {"255", "698"}
    tok_docs = [[t for t in toks if t not in NO_CHAR] for _, toks, _, _ in docs]
    raw_docs = [raw for _, _, _, raw in docs]

    ankare = nomenklator.hitta_ankare_automatiskt(tok_docs, raw_docs, normalisera=norm_fr, min_traffar=3, max_rel_avvik=0.03)
    print(f"Automatiskt funna högprecisionsankare (0 manuella frön): {len(ankare)} st")
    for g, w in ankare[:20]:
        print(f"  {g} <-> {w!r}")

    ch_blocks, kt_blocks = [], []
    for (nm, _toks, kt, _raw), t_clean in zip(docs, tok_docs):
        cb, kb = nomenklator.dela_med_ankare(t_clean, kt, ankare, max_rel_avvik=0.05)
        kept = 0
        for c, k in zip(cb, kb):
            if len(c) >= 1 and len(k) >= 2 and 1.0 <= len(k) / len(c) <= 6.5:
                ch_blocks.append(c)
                kt_blocks.append(k)
                kept += 1
        print(f"  {nm:10s}: {len(t_clean):3d} koder -> {kept:2d} ankar-delblock")

    n_tok = sum(len(b) for b in ch_blocks)
    n_chr = sum(len(k) for k in kt_blocks)
    print(f"\nTräning totalt: {len(ch_blocks)} block, {n_tok} koder, {n_chr} bokstäver ({n_chr/n_tok:.2f} b/kod)")

    nyckel = nomenklator.trana_stavelse_em(ch_blocks, kt_blocks, max_langd=10, em_steg=25)
    tab = dict(nyckel.tabell)
    print(f"Rekonstruerad nyckel: {len(tab)} koder (0 manuella frön)")
    nyckel.spara_tsv(UT / "nyckel_tunis_1765.tsv")

    c_tr = Counter(t for b in ch_blocks for t in b)
    print("\nTopp 40 vanligaste koder (noll manuella frön!):")
    for k, cnt in c_tr.most_common(40):
        print(f"  {k} ({cnt:3d}x) -> {tab.get(k, '?')!r:14s} (säk={nyckel.sakerhet.get(k, 0):.2f})")

    # === GRIND A: 100 % blint hållprov på 00172_L + 00172_R ===
    rows_a = las_rader("R0003585_00172_L.tsv") + las_rader("R0003585_00172_R.tsv")
    s_a = "".join(r["siffror"] for r in rows_a)
    kt_a = "".join(norm_fr(r["klartext"]) for r in rows_a)
    toks_a = [t for _, t in segment_tunis(s_a)[0] if t not in NO_CHAR and t != "960"]
    cov_a = sum(1 for t in toks_a if t in tab) / len(toks_a)
    dec_a, stat_a = perm_test(toks_a, tab, m_fr, facit=kt_a, n_perm=1000, seed=1765)
    print(f"\n=== GRIND A (00172_L + 00172_R, 100 % BLINT HÅLLPROV) ===")
    print(f"Koder={len(toks_a)}, täckning={100*cov_a:.1f}%")
    print(f"SM = {stat_a['obs_sm']:.4f} vs null {stat_a['null_sm_mean']:.4f} ± {stat_a['null_sm_sd']:.4f} (max {stat_a['null_sm_max']:.4f}) -> z_SM = {stat_a['z_sm']:+.2f} ({stat_a['beat_sm']}/1000)")
    print(f"fr17 bpt = {stat_a['obs_bpt']:.4f} (facit {m_fr.bpt(kt_a):.4f}) vs null {stat_a['null_bpt_mean']:.4f} ± {stat_a['null_bpt_sd']:.4f} -> z_bpt = {stat_a['z_bpt']:+.2f} ({stat_a['beat_bpt']}/1000)")
    print("AVKODAT (första 350):", dec_a[:350])
    print("FACIT   (första 350):", kt_a[:350])

    # === GRIND B: De fyra oavkodade måltexterna C1–C4 (fryst träningsnyckel!) ===
    r364 = las_rader("R0003585_00364_R.tsv")
    r366 = las_rader("R0003585_00366_R.tsv")
    r150 = las_rader("R0003585_00150_L.tsv")
    r153 = las_rader("R0003585_00153_L.tsv")
    r156 = las_rader("R0003585_00156_L.tsv")
    r158 = las_rader("R0003585_00158_L.tsv")
    r133 = las_rader("R0003585_00133_R.tsv")
    r138 = las_rader("R0003585_00138_L.tsv")

    def slice_from(full_rows, start_idx):
        s_all = "".join(r["siffror"] for r in full_rows)
        cut = sum(len(r["siffror"]) for r in full_rows[:start_idx])
        toks_pos, _ = segment_tunis(s_all)
        return [t for p, t in toks_pos if p >= cut - 1]

    # Kolla exakt brytpunkt för C1 (00364_R r5->r6..10), C2 (150_L r1..3), C3 (156_L r5..6), C4 (133_R r13..14)
    targets = [
        ("C1_1770-07-07_00364_R_r6-10", slice_from(r364, 5)),
        ("C1_dubblett_00366_R_r6-10", slice_from(r366, 5)),
        ("C2_1765-06-08_00150_L_r1-3", slice_from(r150, 0)),
        ("C2_dubblett_00153_L_r1-3", slice_from(r153, 0)),
        ("C3_1765-06-14_00156_L_r5-6", slice_from(r156, 4)),
        ("C4_1765-04-18_00133_R_r13-14", slice_from(r133, 12)),
    ]

    # Ren oavkodad del (utan föregående kontextrad) för statistik i Grind B
    pure_unread = [
        ("C1", [t for t in slice_from(r364, 5) if t not in NO_CHAR and t != "960"]),
        ("C2", [t for t in slice_from(r150, 1) if t not in NO_CHAR and t != "960"]),
        ("C3", [t for t in slice_from(r156, 5) if t not in NO_CHAR and t != "960"]),
        ("C4", [t for t in slice_from(r133, 13) if t not in NO_CHAR and t != "960"]),
    ]

    print("\n=== GRIND B (FYRA OAVKODADE MÅLTEXTER C1–C4, FRYST NYCKEL) ===")
    c_out = {}
    for nm, toks in targets:
        toks_eval = [t for t in toks if t not in NO_CHAR and t != "960"]
        cov = sum(1 for t in toks_eval if t in tab) / max(1, len(toks_eval))
        dec_plain = "".join(tab.get(t, "") for t in toks_eval)
        dec_marked = " ".join(("." if t == "255" else ("[BLK]" if t == "698" else tab.get(t, f"[{t}]"))) for t in toks)
        bpt = m_fr.bpt(dec_plain)
        print(f"\n--- {nm} ({len(toks_eval)} koder, täckning={100*cov:.1f}%, fr17_bpt={bpt:.4f}) ---")
        print("RÅ :", dec_plain)
        print("KOD:", dec_marked)
        c_out[nm] = {"n_toks": len(toks_eval), "cov": cov, "bpt": bpt, "plain": dec_plain, "marked": dec_marked}

    all_c_toks = [t for _nm, ts in pure_unread for t in ts]
    cov_all = sum(1 for t in all_c_toks if t in tab) / len(all_c_toks)
    dec_all, stat_b = perm_test(all_c_toks, tab, m_fr, facit=None, n_perm=1000, seed=1770)
    print(f"\n=== SAMMANLAGD GRIND B (enbart helt oavkodade rader C1+C2+C3+C4: {len(all_c_toks)} koder, täckning={100*cov_all:.1f}%) ===")
    print(f"fr17 bpt = {stat_b['obs_bpt']:.4f} vs null {stat_b['null_bpt_mean']:.4f} ± {stat_b['null_bpt_sd']:.4f} (min {stat_b['null_bpt_min']:.4f}) -> z = {stat_b['z_bpt']:+.2f} ({stat_b['beat_bpt']}/1000)")

    # Per-passage 1000-perm test på C1 (den stora 1770-passagen)
    c1_toks = pure_unread[0][1]
    _, stat_c1 = perm_test(c1_toks, tab, m_fr, facit=None, n_perm=1000, seed=1771)
    print(f"Enbart C1 (7 juli 1770, {len(c1_toks)} koder): fr17 bpt = {stat_c1['obs_bpt']:.4f} vs null {stat_c1['null_bpt_mean']:.4f} ± {stat_c1['null_bpt_sd']:.4f} -> z = {stat_c1['z_bpt']:+.2f} ({stat_c1['beat_bpt']}/1000)")

    out_json = {
        "traning": {"block": len(ch_blocks), "koder": n_tok, "bokstaver": n_chr, "nyckelstorlek": len(tab), "ankare": [[list(g), w] for g, w in ankare]},
        "grind_a": {"koder": len(toks_a), "tackning": cov_a, **stat_a, "avkodat": dec_a, "facit": kt_a},
        "grind_b_totalt": {"koder": len(all_c_toks), "tackning": cov_all, **stat_b},
        "grind_b_c1": {"koder": len(c1_toks), **stat_c1},
        "grind_b_passager": c_out,
    }
    (UT / "resultat.json").write_text(json.dumps(out_json, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSparade resultat till {UT / 'resultat.json'}")


if __name__ == "__main__":
    main()
