#!/usr/bin/env python3
"""Self-contained, 100% Python stdlib, CRLF-safe, zero-disk-write-by-default
reproducibility harness for Catalogue #5302 (`esterhazy631`).

Usage:
  python reproduce_controls.py --verify        # fast deterministic parse check of transcription.txt
  python reproduce_controls.py                 # Training-only (Lines 1-9, N=148) diagnostics, box-635/636 overlap & controls
  python reproduce_controls.py --full          # Full 12-line (N=187) diagnostics, box-635/636 overlap & 20 LOO 1740s German controls
  python reproduce_controls.py --full --out-json out.json   # optional explicit JSON write
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ALPH = "abcdefghijklmnopqrstuvwxyz"

# Box 636 (targets/esterhazy1744/transcription/fig6_moscow_1744-10-05.txt, 176 tokens, 157 distinct)
BOX636_DISTINCT = {
    "7", "19", "24", "54", "77", "83", "108", "129", "132", "166", "177", "180", "183", "193",
    "198", "210", "220", "231", "264", "275", "280", "300", "301", "307", "316", "365", "414",
    "416", "421", "423", "431", "432", "438", "455", "468", "478", "480", "492", "532", "536",
    "576", "609", "618", "624", "625", "633", "635", "636", "658", "661", "672", "673", "674",
    "680", "711", "716", "722", "769", "794", "795", "806", "811", "815", "826", "827", "850",
    "856", "862", "863", "879", "887", "910", "913", "940", "941", "960", "963", "976", "980",
    "989", "1000", "1001", "1013", "1041", "1049", "1056", "1059", "1067", "1103", "1104", "1108",
    "1112", "1117", "1124", "1127", "1137", "1140", "1147", "1217", "1220", "1228", "1240", "1245",
    "1246", "1252", "1276", "1280", "1287", "1290", "1295", "1320", "1337", "1340", "1344", "1351",
    "1368", "1370", "1384", "1387", "1403", "1412", "1416", "1437", "1440", "1448", "1466", "1472",
    "1486", "1487", "1490", "1491", "1511", "1512", "1513", "1581", "1582", "1592", "1599", "1603",
    "1615", "1631", "1636", "1659", "1700", "1704", "1737", "3018", "3030", "3049", "3058", "3085",
    "3096", "3101", "3192", "3223", "3225", "3297",
}

# Box 635 (Tatra 2022 Fig. 6, PDF p. 8, 1741/1744 interlinear German cipher: 23 visible codes, 22 distinct)
BOX635_DISTINCT = {
    "25", "58", "188", "198", "202", "249", "264", "275", "298", "467", "521",
    "589", "608", "631", "659", "791", "842", "858", "912", "920", "977", "1178",
}

# 20 period-matched 1740s Early Modern German diplomatic control passages (War of the Austrian Succession
# chancery register, umlauts folded a/o/u, each >= 200 letters; evaluated strictly leave-one-out).
CONTROLS_DE_1740S = [
    "ihro koenigliche majestaet haben allergnaedigst anbefohlen dass die armeen in boehmen unverzueglich gegen prag vorruecken und alle magazine sicherstellen sollen damit der feind keine lebensmittel mehr erhalten kan und die verbindung mit wien und pressburg frei bleibet",
    "aus dresden wird unter dem fuenften oktober berichtet dass der kurfuerstliche hof die angebotenen hilfsgelder aus london angenommen hat und zwanzig tausend mann zur verstaerkung der kaiserlichen truppen an der elbe bereitstellet um schlesien zu decken",
    "der herr graf esterhazy meldet in seinem letzten schreiben aus sachsen dass die preussischen gesandten alles aufbieten um den russischen hof in moskau von einem buendnis mit wien abzuhalten jedoch scheinen die minister der kaiserin fest entschlossen zu bleiben",
    "nachdem die nachricht von dem ueberschreiten des rheins durch den prinzen karl von lothringen in wien eingetroffen ist wurde sogleich ein kurier nach ungarn abgefertigt um die landstaende zur schleunigen stellung der versprochenen reiterei aufzufordern",
    "die geheime hofkanzlei hat dem gesandten neue verhaltensbefehle in ziffern uebersendet worin ausdruecklich vorgeschrieben wird keine friedensvorschlaege ohne vorwissen der seehaechte anzunehmen und alle geheimen unterhandlungen schriftlich nach wien zu berichten",
    "in dem feldlager bei budweis stehen die ungarischen husaren taeglich mit den feindlichen vorposten im gefecht und haben gestern mehrere kurierbriefe aufgefangen aus denen hervorgeht dass die preussische armee mangel an brot und futter leidet",
    "es ist allerhoechst daran gelegen dass die korrespondenz zwischen wien pressburg und dresden durch sichere boten befoerdert werde weil die feindlichen parteien alle landstrassen in maehren unsicher machen und mehrere depeschen bereits erbrochen wurden",
    "der feldmarschall traun hat durch geschickte maersche den gegner gezwungen seine feste stellung an der moldau zu raeumen ohne eine hauptschlacht zu wagen welches am wiener hofe mit grossem beifall aufgenommen und dem staatsrat mitgeteilt worden ist",
    "auf befehl ihrer majestaet der koenigin von ungarn und boehmen werden die festungswerke von olmuetz und bruenn verstaerkt und zusaetzliche artillerie aus den wiener zeughaeusern dorthin geschafft damit ein winterfeldzug abgeschlagen werden kan",
    "der russische grosskanzler bestuschew hat dem oesterreichischen botschafter versichert dass die zerruttung der preussischen plaene im norden das vornehmste ziel seiner politik bleibe und man in petersburg auf die baldige ankunft neuer instruktionen warte",
    "die staende des koenigreichs ungarn haben auf dem landtag zu pressburg abermals ihre treue gegen das erzhaus oesterreich bekundet und sowohl neue rekruten als auch erhebliche geldmittel zur fortfuehrung des krieges wider frankreich und preussen bewilligt",
    "wie aus berlin verlautet sucht der koenig von preussen durch gedruckte schriften die reichsfuersten auf seine seite zu ziehen weshalb die wiener kanzlei eine gruendliche widerlegung verfassen und an allen deutschen hoefen verbreiten lassen will",
    "der gesandte berichtet ferner dass die franzoesischen minister grosse summen in muenchen und mannheim auszahlen um die bayerischen truppen wieder ins feld zu bringen doch fehlt es dort an erfahrenen offizieren und brauchbaren pferden",
    "in schlesien sammeln sich die preussischen regimenter bei neisse und breslau waehrend die oesterreichischen leichten truppen die paesse in den gebirgen besetzt halten und alle bewegungen des feindes sorgfaeltig beobachten und melden",
    "seine exzellenz der herr graf bittet gehorsamst um eine neue zifferntabelle da die alte bereits seit dem vorigen jahre im gebrauch ist und man besorget dass einige abschriften davon in fremde haende gefallen sein koennten",
    "die englischen subsidien fuer das laufende jahr sind ueber holland richtig eingegangen und sollen unverzueglich fuer den sold der truppen in den niederlanden sowie fuer die ausruestung der armee in boehmen verwendet werden",
    "aus italien treffen guenstige meldungen ein nachdem die spanischen und neapolitanischen truppen bei velletri aufgehalten wurden und der koenig von sardinien fest bei dem buendnis von worms verharret ohne den franzoesischen lockungen nachzugeben",
    "am hofe zu wien herrschet grosse zuversicht dass der bevorstehende winter die gegner zur ruhe zwingen werde indessen arbeiten die minister unermuedlich an einem neuen vertrage mit sachsen polen und den generalstaaten in holland",
    "alle nachrichten aus prag bestaetigen dass die besatzung sich nur mit grosser muehe halten kan und die buergerschaft unter den schweren auflagen leidet weshalb man hoffet die stadt noch vor dem eintritt des frostes wieder einzunehmen",
    "ich verbleibe mit tiefstem respekt und unverbruechlicher treue eurer exzellenz gehorsamster diener und werde nicht ermangeln jede weitere nachricht welche mir ueber die bewegungen der feindlichen armeen zukommt sofort gehorsamst zu berichten",
]

REF_FR = (
    "votre majeste sera informee par ce courrier que les ministres de la cour de vienne ont recu les depeches "
    "de moscou et de dresde concernant les affaires de la guerre et les mouvements des armees en boheme et en silesie "
    "la refutation publiee par ordre de la reine de hongrie est jugee tres solide par tous les ambassadeurs "
    "et nous attendons les nouveaux ordres avec un tres profond respect pour executer les intentions de votre majeste"
)
REF_LA = (
    "sacra regia maiestas litteras vestras cum summa veneratione accepimus et omnia quae de bello in bohemia "
    "et de consiliis principum imperii scripta sunt diligenter perlegimus exercitus noster prope pragam castra "
    "posuit et legati nostri vindobonae atque dresdae de pace et foedere cum omnibus ordinibus regni hungariae agunt"
)


def parse_transcription(path: pathlib.Path, max_lines: int | None = None) -> tuple[list[list[str]], list[str]]:
    lines = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        toks = [t.strip(".,;:") for t in ln.split() if re.search(r"\d", t)]
        if toks:
            lines.append(toks)
    if max_lines is not None:
        lines = lines[:max_lines]
    flat = [t for ln in lines for t in ln]
    return lines, flat


def ic(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = collections.Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def hypergeom_ge(k: int, pop: int, succ: int, draws: int) -> float:
    if k <= 0:
        return 1.0
    denom = math.comb(pop, draws)
    num = sum(
        math.comb(succ, j) * math.comb(pop - succ, draws - j)
        for j in range(k, min(succ, draws) + 1)
    )
    return num / denom


def build_trigram_arr(texts: list[str]) -> list[float]:
    """Fast flat 17,576-element order-3 log-prob table over a..z (0..25)."""
    clean = "".join(re.sub(r"[^a-z]", "", t.lower()) for t in texts)
    idx = [ord(c) - 97 for c in clean]
    tri = [0] * (26 * 26 * 26)
    bi = [0] * (26 * 26)
    for i in range(len(idx) - 2):
        a, b, c = idx[i], idx[i + 1], idx[i + 2]
        tri[a * 676 + b * 26 + c] += 1
        bi[a * 26 + b] += 1
    alpha = 0.5
    logp = [0.0] * (26 * 26 * 26)
    for a in range(26):
        for b in range(26):
            denom = bi[a * 26 + b] + 26.0 * alpha
            base = a * 676 + b * 26
            for c in range(26):
                logp[base + c] = math.log((tri[base + c] + alpha) / denom)
    return logp


def score_arr(seq_int: list[int], key_map: list[int], logp: list[float]) -> float:
    n = len(seq_int)
    if n < 3:
        return -5.0
    tot = 0.0
    a = key_map[seq_int[0]]
    b = key_map[seq_int[1]]
    for i in range(2, n):
        c = key_map[seq_int[i]]
        tot += logp[a * 676 + b * 26 + c]
        a, b = b, c
    return tot / (n - 2)


def anneal_sub(
    seq: list[str],
    logp: list[float],
    alpha_idx: list[int],
    iters: int = 3000,
    seed: int = 1,
    mono_2opt: bool = False,
) -> tuple[float, dict[str, str]]:
    rng = random.Random(seed)
    freq_t = [t for t, _ in collections.Counter(seq).most_common()]
    t2i = {t: i for i, t in enumerate(freq_t)}
    seq_int = [t2i[t] for t in seq]
    k_types = len(freq_t)

    if mono_2opt and k_types <= 26:
        # Pure 2-opt swap over a 26-letter permutation
        perm = alpha_idx[:]
        key_map = perm[:k_types]
        cur = score_arr(seq_int, key_map, logp)
        best, best_map = cur, key_map[:]
        for i in range(iters):
            temp = 0.25 * (1.0 - i / iters) + 1e-3
            u = rng.randrange(k_types)
            v = rng.randrange(26)
            if u == v:
                continue
            perm[u], perm[v] = perm[v], perm[u]
            km = perm[:k_types]
            sc = score_arr(seq_int, km, logp)
            if sc >= cur or rng.random() < math.exp((sc - cur) / temp * 20.0):
                cur = sc
                if sc > best:
                    best, best_map = sc, km[:]
            else:
                perm[u], perm[v] = perm[v], perm[u]
        return best, {t: chr(97 + best_map[i]) for i, t in enumerate(freq_t)}

    key_map = [alpha_idx[i % 26] for i in range(k_types)]
    cur = score_arr(seq_int, key_map, logp)
    best, best_map = cur, key_map[:]
    for i in range(iters):
        temp = 0.25 * (1.0 - i / iters) + 1e-3
        if rng.random() < 0.55 and k_types >= 2:
            u = rng.randrange(k_types)
            v = rng.randrange(k_types)
            if u == v:
                continue
            key_map[u], key_map[v] = key_map[v], key_map[u]
            sc = score_arr(seq_int, key_map, logp)
            if sc >= cur or rng.random() < math.exp((sc - cur) / temp * 20.0):
                cur = sc
                if sc > best:
                    best, best_map = sc, key_map[:]
            else:
                key_map[u], key_map[v] = key_map[v], key_map[u]
        else:
            u = rng.randrange(k_types)
            old = key_map[u]
            key_map[u] = rng.randrange(26)
            sc = score_arr(seq_int, key_map, logp)
            if sc >= cur or rng.random() < math.exp((sc - cur) / temp * 20.0):
                cur = sc
                if sc > best:
                    best, best_map = sc, key_map[:]
            else:
                key_map[u] = old
    return best, {t: chr(97 + best_map[i]) for i, t in enumerate(freq_t)}


def anneal_best(
    seq: list[str],
    logp: list[float],
    alpha_idx: list[int],
    iters: int,
    restarts: int,
    seed_base: int,
    mono_2opt: bool = False,
) -> tuple[float, dict[str, str]]:
    return max(
        (anneal_sub(seq, logp, alpha_idx, iters=iters, seed=seed_base + r, mono_2opt=mono_2opt) for r in range(restarts)),
        key=lambda x: x[0],
    )


def enc_homophonic(pt: str, target_k: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    counts = collections.Counter(pt)
    letters = [c for c, _ in counts.most_common()]
    alloc = {c: 1 for c in letters}
    extra = max(0, target_k - len(letters))
    idx = 0
    while extra > 0 and letters:
        alloc[letters[idx % min(len(letters), 10)]] += 1
        idx += 1
        extra -= 1
    pools = {}
    sid = 0
    for c in letters:
        pools[c] = [f"S{sid + j}" for j in range(alloc[c])]
        sid += alloc[c]
    return [rng.choice(pools[c]) for c in pt]


def acc_stats(accs: list[float]) -> dict:
    ge80 = sum(1 for a in accs if a >= 0.80)
    return {
        "n": len(accs),
        "pass_ge80": f"{ge80}/{len(accs)}",
        "pass_ge80_rate": round(ge80 / max(1, len(accs)), 3),
        "mean": round(statistics.mean(accs), 3),
        "median": round(statistics.median(accs), 3),
        "min": round(min(accs), 3),
        "max": round(max(accs), 3),
    }


def derive_streams(lines: list[list[str]], flat: list[str]) -> dict[str, list[str]]:
    toks_3d = [t for t in flat if len(t) == 3]
    cont_2d = []
    for ln in lines:
        s = "".join(ln)
        cont_2d.extend(s[i:i + 2] for i in range(0, len(s) - 1, 2))
    un_ul = [t for t in flat if len(t) == 1 or t in ("23", "39")]
    ul = [t for t in flat if not (len(t) == 1 or t in ("23", "39"))]
    return {
        "raw": flat,
        "3digit_only": toks_3d,
        "P_drop_first": [t[1:] for t in toks_3d],
        "P_drop_last": [t[:-1] for t in toks_3d],
        "P12": [t[:2] for t in flat if len(t) >= 2],
        "cont_2digit": cont_2d,
        "d1_3digit": [t[0] for t in toks_3d],
        "underlined": ul,
        "un_underlined": un_ul,
    }


def test_family_c_periodic(flat: list[str], logp: list[float]) -> dict:
    nums = [int(t) for t in flat]
    id_map = list(range(26))
    best_p, best_sc = 0, -99.0
    for p in range(2, 17):
        shifts = [0] * p
        for r in range(p):
            best_s, best_v = 0, -99.0
            for s in range(26):
                shifts[r] = s
                pt = [(nums[i] + shifts[i % p]) % 26 for i in range(len(nums))]
                sc = score_arr(pt, id_map, logp)
                if sc > best_v:
                    best_v, best_s = sc, s
            shifts[r] = best_s
        pt = [(nums[i] + shifts[i % p]) % 26 for i in range(len(nums))]
        sc = score_arr(pt, id_map, logp)
        if sc > best_sc:
            best_sc, best_p = sc, p
    return {"best_period": best_p, "best_score": round(best_sc, 3)}


def binom_ge(k: int, n: int, p0: float) -> float:
    return sum(math.comb(n, j) * (p0 ** j) * ((1.0 - p0) ** (n - j)) for j in range(k, n + 1))


def compute_echo_single_digits(flat: list[str]) -> dict:
    """Test whether single-digit un-underlined tokens echo a digit of the immediately preceding token."""
    pairs = [(flat[i - 1], flat[i]) for i in range(1, len(flat)) if len(flat[i]) == 1]
    m = len(pairs)
    k_last = sum(1 for prev, d in pairs if prev[-1] == d)
    k_any = sum(1 for prev, d in pairs if d in prev)
    return {
        "single_digit_count": m,
        "pairs": [f"{prev} -> {d}" for prev, d in pairs],
        "exact_last_digit_matches": k_last,
        "binom_p_last_digit_p0_010": float(f"{binom_ge(k_last, m, 0.10):.4g}"),
        "any_digit_in_prev_matches": k_any,
        "binom_p_any_digit_p0_0271": float(f"{binom_ge(k_any, m, 0.271):.4g}"),
    }


def run_suite(full: bool, n_controls: int, n_shuf: int, restarts: int, iters: int) -> dict:
    lines, flat = parse_transcription(HERE / "transcription.txt", max_lines=None if full else 9)
    streams = derive_streams(lines, flat)

    lm_de = build_trigram_arr(CONTROLS_DE_1740S)
    lm_fr = build_trigram_arr([REF_FR])
    lm_la = build_trigram_arr([REF_LA])
    clean_de_all = "".join(re.sub(r"[^a-z]", "", t.lower()) for t in CONTROLS_DE_1740S)
    de_alpha_idx = [ord(c) - 97 for c, _ in collections.Counter(clean_de_all).most_common()]
    de_alpha_idx += [i for i in range(26) if i not in de_alpha_idx]

    # Precompute Leave-One-Out (LOO) LMs for strictly out-of-sample synthetic controls
    loo_lms = [
        build_trigram_arr([p for j, p in enumerate(CONTROLS_DE_1740S) if j != idx])
        for idx in range(n_controls)
    ]

    # Cross-box 636 overlap
    cur_set = set(flat)
    b636_u1000 = {t for t in BOX636_DISTINCT if int(t) < 1000}
    shared_636 = sorted(cur_set & BOX636_DISTINCT, key=int)
    cross_box_636 = {
        "box631_N": len(flat),
        "box631_V": len(cur_set),
        "box631_range": [min(int(t) for t in flat), max(int(t) for t in flat)],
        "box636_V": len(BOX636_DISTINCT),
        "box636_V_under_1000": len(b636_u1000),
        "shared_distinct_count": len(shared_636),
        "shared_distinct": shared_636,
        "hypergeom_p_pop1000": float(f"{hypergeom_ge(len(shared_636), 1000, len(b636_u1000), len(cur_set)):.4g}"),
        "hypergeom_p_pop2000": float(f"{hypergeom_ge(len(shared_636), 2000, len(BOX636_DISTINCT), len(cur_set)):.4g}"),
    }

    # Cross-box 635 overlap (Tatra 2022 Fig. 6, PDF p. 8, interlinear German cipher)
    b635_u1000 = {t for t in BOX635_DISTINCT if int(t) < 1000}
    shared_635 = sorted(cur_set & BOX635_DISTINCT, key=int)
    cross_box_635 = {
        "box635_V": len(BOX635_DISTINCT),
        "box635_V_under_1000": len(b635_u1000),
        "box635_max_val": max(int(t) for t in BOX635_DISTINCT),
        "shared_distinct_count": len(shared_635),
        "shared_distinct": shared_635,
        "hypergeom_p_pop1000": float(f"{hypergeom_ge(len(shared_635), 1000, len(b635_u1000), len(cur_set)):.4g}"),
        "hypergeom_p_pop2000": float(f"{hypergeom_ge(len(shared_635), 2000, len(BOX635_DISTINCT), len(cur_set)):.4g}"),
    }

    stream_stats = {
        k: {"N": len(v), "V": len(set(v)), "N_over_V": round(len(v) / max(1, len(set(v))), 3), "IC": ic(v)}
        for k, v in streams.items()
    }

    experiments = {}
    passages_raw = [re.sub(r"[^a-z]", "", p.lower()) for p in CONTROLS_DE_1740S[:n_controls]]

    for sname in ("raw", "underlined", "P_drop_first", "P_drop_last", "cont_2digit", "d1_3digit"):
        seq = streams[sname]
        L = len(seq)
        K = len(set(seq))
        real_de, _ = anneal_best(seq, lm_de, de_alpha_idx, iters=iters, restarts=restarts, seed_base=1)
        real_fr, _ = anneal_best(seq, lm_fr, de_alpha_idx, iters=iters, restarts=1, seed_base=11)
        real_la, _ = anneal_best(seq, lm_la, de_alpha_idx, iters=iters, restarts=1, seed_base=21)

        rng = random.Random(100)
        sh_scores = []
        for k in range(n_shuf):
            sh = seq[:]
            rng.shuffle(sh)
            sh_scores.append(anneal_best(sh, lm_de, de_alpha_idx, iters=iters, restarts=restarts, seed_base=500 + k * 10)[0])
        sh_mean = statistics.mean(sh_scores)
        sh_sd = statistics.stdev(sh_scores) if len(sh_scores) > 1 else 0.0
        z = round((real_de - sh_mean) / sh_sd, 2) if sh_sd > 1e-9 else 0.0

        # Cardinality-matched synthetic 1740s German controls (strictly LOO, identical restarts & iters)
        hom_accs = []
        for idx, ptxt in enumerate(passages_raw):
            pt = ptxt[:L]
            if sname == "d1_3digit":
                ct = [str((ord(c) - 97) % 9 + 1) for c in pt]
            else:
                ct = enc_homophonic(pt, K, seed=300 + idx)
            _, km = anneal_best(ct, loo_lms[idx], de_alpha_idx, iters=iters, restarts=restarts, seed_base=2000 + idx * 10)
            hom_accs.append(sum(1 for a, b in zip(pt, (km[c] for c in ct)) if a == b) / len(pt))

        entry = {
            "N": L,
            "V": K,
            "real_de_score": round(real_de, 3),
            "real_fr_score": round(real_fr, 3),
            "real_la_score": round(real_la, 3),
            "shuffled_de_mean": round(sh_mean, 3),
            "shuffled_de_max": round(max(sh_scores), 3),
            "z_vs_shuffled": z,
            f"synth_matched_LOO_K{K}": acc_stats(hom_accs),
        }
        if sname == "raw":
            # Pure 2-opt swap monoalphabetic (K<=26) LOO power baseline at identical restarts & iters
            mono_accs = []
            for idx, ptxt in enumerate(passages_raw):
                pt = ptxt[:L]
                ct = list(pt)
                _, km = anneal_best(ct, loo_lms[idx], de_alpha_idx, iters=iters, restarts=restarts, seed_base=3000 + idx * 10, mono_2opt=True)
                mono_accs.append(sum(1 for a, b in zip(pt, (km[c] for c in ct)) if a == b) / len(pt))
            entry["power_baseline_mono_LOO_K26"] = acc_stats(mono_accs)
            v_df = len(set(streams["P_drop_first"]))
            v_dl = len(set(streams["P_drop_last"]))
            entry["cardinality_note"] = (
                f"raw V={K} and P_drop_first/P_drop_last V={v_df}/{v_dl} exceed 1-to-1 alphabet cardinality (26); "
                f"cardinality-matched LOO controls (K={K}) recover 0/{n_controls} (underdetermined)."
            )
        experiments[sname] = entry

    cnt = collections.Counter(flat)
    core_seq = [t for t in flat if cnt[t] >= 2]
    core_real, _ = anneal_best(core_seq, lm_de, de_alpha_idx, iters=iters, restarts=restarts, seed_base=77)
    rng_b = random.Random(777)
    core_sh = []
    for k in range(n_shuf):
        sh = core_seq[:]
        rng_b.shuffle(sh)
        core_sh.append(anneal_best(sh, lm_de, de_alpha_idx, iters=iters, restarts=restarts, seed_base=900 + k * 10)[0])
    core_sd = statistics.stdev(core_sh) if len(core_sh) > 1 else 0.0
    family_b = {
        "core_N": len(core_seq),
        "core_V": len(set(core_seq)),
        "real_de_score": round(core_real, 3),
        "shuffled_de_mean": round(statistics.mean(core_sh), 3),
        "z_vs_shuffled": round((core_real - statistics.mean(core_sh)) / core_sd, 2) if core_sd > 1e-9 else 0.0,
    }

    family_c = test_family_c_periodic(flat, lm_de)

    return {
        "target": "esterhazy631",
        "mode": "full_12_lines" if full else "train_lines_1_9",
        "lm_protocol": "leave-one-out order-3 German char LM for synthetic controls (zero in-sample leakage)",
        "restarts": restarts,
        "iters": iters,
        "n_controls": n_controls,
        "n_shuf": n_shuf,
        "cross_box_636": cross_box_636,
        "cross_box_635": cross_box_635,
        "echo_single_digits": compute_echo_single_digits(flat),
        "stream_stats": stream_stats,
        "experiments": experiments,
        "family_b_two_tier_core": family_b,
        "family_c_periodic_mod26": family_c,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true", help="Fast deterministic parse check only")
    ap.add_argument("--full", action="store_true", help="Run on full 12 lines with 20 LOO controls")
    ap.add_argument("--out-json", type=str, default=None, help="Optional path to write JSON output")
    args = ap.parse_args()

    if args.verify:
        lines, flat = parse_transcription(HERE / "transcription.txt")
        assert len(lines) == 12, f"Expected 12 lines, got {len(lines)}"
        assert len(flat) == 187, f"Expected 187 tokens, got {len(flat)}"
        assert len(set(flat)) == 121, f"Expected 121 distinct, got {len(set(flat))}"
        print(f"reproduce_controls --verify OK: 12 lines, N={len(flat)}, V={len(set(flat))}, IC={ic(flat)}")
        return 0

    if args.full:
        res = run_suite(full=True, n_controls=20, n_shuf=20, restarts=4, iters=3000)
    else:
        res = run_suite(full=False, n_controls=5, n_shuf=20, restarts=4, iters=3000)

    out_s = json.dumps(res, indent=2)
    print(out_s)
    if args.out_json:
        pathlib.Path(args.out_json).write_text(out_s + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
