#!/usr/bin/env python3
"""Self-contained 18th-century Polish lexicon, super-linear (L^1.8) Viterbi/DP
syllable segmenter, and spaced syntax scorer for piasecki1771 Stage 22 scripts.
Uses strictly relative paths inside a cyphersolver checkout; writes zero files."""
from __future__ import annotations

import collections
import gzip
import json
import math
import re
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True

# AUTO_BUILD_PL1790_FALLBACK
def _ensure_pl1790_built() -> None:
    import pathlib as _pl, subprocess as _sp, sys as _sys
    _repo = _pl.Path(__file__).resolve().parents[3]
    _corp1 = _repo / 'lang' / 'corpora' / 'pl-1790.txt'
    _corp2 = _repo / 'lang' / 'pl-1790.txt'
    _bldr = _repo / 'lang' / 'build_pl1790.py'
    if not _corp1.is_file() and not _corp2.is_file() and _bldr.is_file():
        print('[INFO] lang/corpora/pl-1790.txt missing on fresh checkout; running lang/build_pl1790.py...')
        _sp.run([_sys.executable, '-B', str(_bldr)], cwd=str(_repo), check=True)
_ensure_pl1790_built()


DIAC_MAP = str.maketrans("ąćęłńóśźżàáĄĆĘŁŃÓŚŹŻÀÁ", "acelnoszzaaacelnoszzaa")
PUNCT_STRIP_OUTER = ",.:;?!\"'"
END_PUNCT = set(",.:;?!-")

VALID_1_SURF = {"a", "à", "i", "o", "u", "w", "y", "z"}
VALID_2_SURF = {
    "aż", "bo", "by", "ci", "co", "da", "do", "go", "im", "iż", "ja", "ia", "ją", "ią", "je", "ie",
    "ku", "ma", "mi", "mu", "my", "na", "ną", "ni", "no", "od", "on", "pa", "po", "są", "ta", "tą",
    "te", "tę", "to", "tu", "ty", "wy", "za", "ze", "że",
}
ABBREV_SURF = {
    "jw", "jw.", "jw:", "jww", "jww:", "jp", "jp.", "jp:", "jm", "jm.", "mś",
    "w.", "w:", "p.", "p:", "pá", "pa.", "s.", "s:", "se.", "czer", "czer.",
    "tys.", "resp.", "do.", "dobr", "dobr.", "wda", "no", "po:", "zpo:", "go:",
    "ina.", "oś.", "rek.", "mtk", "ge.",
}

BOGUS_OCR_STOPS = {
    "aba", "aia", "bos", "pyi", "sena", "tis", "cien", "usi", "com", "per",
    "dłą", "dła", "wit", "bycya", "bićza", "odaie", "lissty", "dottar",
    "słady", "niekucał", "paccie", "kanà", "pioty", "nasta", "ziwia", "miacy",
    "doko", "ymy", "wieza", "lewo", "kon", "spo", "mie", "ney", "dąc", "ali",
    "ode", "mina", "par", "lente", "leńte", "ryi",
}
STOP_FRAGMENTS = {
    "ros", "su", "ura", "bya", "ponety", "bbo", "koo", "mdu", "trdu",
    "słd", "btd", "cły", "ndu", "zdu", "stę", "cqiu", "jmpk",
} | BOGUS_OCR_STOPS

HOLE_SUFFIX_ENDINGS = {
    "skie", "skieg", "skiego", "skim", "skich", "skis", "skig",
    "stwo", "stwa", "stkie", "kieg", "kiey", "kich",
    "ości", "ności", "osci", "nosci",
    "wała", "wał", "wali", "ować", "owany", "owaniu",
    "dania", "zania", "mienia", "wala", "wal", "owac",
    "cie", "ciem", "cia", "ciu", "nie", "nia", "niu", "niem",
    "kiem", "kami", "kach", "skiey", "nego", "nemu", "nych", "nym",
    "owey", "owego", "owym",
}
HOLE_PREFIXES = {"prze", "przy", "wy", "roz", "od", "pod", "nad", "ob"}


def read_text_lf(path: Path) -> str:
    return path.read_bytes().replace(b"\r\n", b"\n").decode("utf-8", errors="ignore")


def resolve_repo_root(explicit: str | Path | None = None) -> Path:
    if explicit is not None:
        p = Path(explicit).resolve()
        if (p / "lang" / "lm.py").is_file():
            return p
        raise FileNotFoundError(f"lang/lm.py not found under --repo-root {p}")
    here = Path(__file__).resolve()
    candidates = [here.parents[3], Path.cwd().resolve()]
    for cand in candidates:
        if (cand / "lang" / "lm.py").is_file():
            return cand
    raise FileNotFoundError(
        "Could not locate cyphersolver repo root containing lang/lm.py; "
        "run from the repository root or pass --repo-root PATH."
    )


def norm_18c(s: str) -> str:
    s = s.strip(PUNCT_STRIP_OUTER + "-").lower().translate(DIAC_MAP)
    s = s.replace("y", "i").replace("j", "i")
    s = re.sub(r"([mlspdtckrn])\1+", r"\1", s)
    return s


STOP_NORM = {norm_18c(x) for x in STOP_FRAGMENTS}
_VALID_CACHE: dict[str, bool] = {}


def is_valid_word(raw_joined: str, lex: set[str]) -> bool:
    hit = _VALID_CACHE.get(raw_joined)
    if hit is not None:
        return hit
    res = _is_valid_uncached(raw_joined, lex)
    _VALID_CACHE[raw_joined] = res
    return res


def _is_valid_uncached(raw_joined: str, lex: set[str]) -> bool:
    low = raw_joined.lower()
    if low in ABBREV_SURF:
        return True
    if re.fullmatch(r"\d+\.?", raw_joined):
        return True
    stripped = raw_joined.strip(PUNCT_STRIP_OUTER)
    if not stripped or "-" in stripped:
        return False
    s_low = stripped.lower()
    if s_low in STOP_FRAGMENTS:
        return False
    if s_low in ABBREV_SURF:
        return True
    if len(s_low) == 1:
        return s_low in VALID_1_SURF
    if len(s_low) == 2:
        return s_low in VALID_2_SURF
    nw = norm_18c(stripped)
    if len(nw) < 3 or nw in STOP_NORM:
        return False
    return nw in lex


def dp_superlinear(toks: list[str], lex: set[str]) -> tuple[float, float, str]:
    """Super-linear L^1.8 Viterbi/DP over 1..6 syllable spans."""
    n = len(toks)
    if n == 0:
        return 0.0, 1.0, ""
    dp: list[tuple[float, int, str, int]] = [(-1e18, -1, "", 0) for _ in range(n + 1)]
    dp[0] = (0.0, -1, "", 0)

    for i in range(n):
        base, _, _, base_rc = dp[i]
        if base <= -1e17:
            continue
        for k in range(1, min(6, n - i) + 1):
            if k > 1 and any(toks[i + m][-1] in END_PUNCT for m in range(k - 1)):
                break
            joined = "".join(toks[i:i + k])
            if is_valid_word(joined, lex):
                lw = len(joined.strip(PUNCT_STRIP_OUTER + "-"))
                sc = base + (lw ** 1.8)
                if sc > dp[i + k][0]:
                    dp[i + k] = (sc, i, joined, base_rc + lw)
            elif k == 1:
                if base > dp[i + 1][0]:
                    dp[i + 1] = (base, i, f"[?{joined}]", base_rc)

    tot_chars = sum(len(t.strip(PUNCT_STRIP_OUTER + "-")) for t in toks)
    sup_mean = dp[n][0] / max(1, tot_chars)
    cov = dp[n][3] / max(1, tot_chars)

    out = []
    cur = n
    while cur > 0:
        _, prev, w, _ = dp[cur]
        out.append(w)
        cur = prev
    out.reverse()
    return sup_mean, cov, " ".join(out)


def format_reading_tokens(joined_str: str) -> str:
    """Post-DP honest single-word [?s1s2] grouping (strictly pairs, 100% char-preserving)."""
    toks = joined_str.split()
    out: list[str] = []
    i = 0
    n = len(toks)
    while i < n:
        t = toks[i]
        if (
            i + 1 < n
            and t.startswith("[?")
            and t.endswith("]")
            and toks[i + 1].startswith("[?")
            and toks[i + 1].endswith("]")
        ):
            s1 = t[2:-1]
            s2 = toks[i + 1][2:-1]
            s1_clean = s1.strip(PUNCT_STRIP_OUTER)
            s2_clean = s2.strip(PUNCT_STRIP_OUTER).lower()
            if s1 and s1[-1] not in END_PUNCT:
                if 2 <= len(s1_clean) <= 4 and s2_clean in HOLE_SUFFIX_ENDINGS:
                    out.append(f"[?{s1}{s2}]")
                    i += 2
                    continue
                if s1_clean.lower() in HOLE_PREFIXES and 2 <= len(s2_clean) <= 4:
                    out.append(f"[?{s1}{s2}]")
                    i += 2
                    continue
        out.append(t)
        i += 1
    return " ".join(out)


def build_v18_clean_lex(repo_root: Path) -> set[str]:
    _VALID_CACHE.clear()
    lex: set[str] = set()
    raw_ascii_clean: set[str] = set()

    lex_gz = repo_root / "lang" / "lexicons" / "pl.json.gz"
    if lex_gz.is_file():
        with gzip.open(lex_gz, "rt", encoding="utf-8") as f:
            d = json.load(f)
            keys = d.keys() if isinstance(d, dict) else d
            for k in keys:
                nk = norm_18c(k)
                if len(nk) >= 3 and nk not in STOP_NORM:
                    lex.add(nk)
                    if "ia" in nk:
                        alt = nk.replace("ia", "io")
                        if alt not in STOP_NORM:
                            lex.add(alt)
                ak = k.lower().translate(DIAC_MAP)
                if len(ak) >= 5:
                    raw_ascii_clean.add(ak)

    corp = repo_root / "lang" / "corpora" / "pl-1790.txt"
    if corp.is_file():
        txt = read_text_lf(corp)
        cnt = collections.Counter(re.findall(r"[A-Za-ząćęłńóśźżàáĄĆĘŁŃÓŚŹŻÀÁ]{3,}", txt))
        for w, n in cnt.items():
            lw = len(w)
            ok = (lw in (3, 4) and n >= 15) or (lw == 5 and n >= 4) or (lw >= 6 and n >= 2)
            if not ok:
                continue
            nw = norm_18c(w)
            if len(nw) >= 3 and nw not in STOP_NORM:
                lex.add(nw)
                if "ia" in nw:
                    alt = nw.replace("ia", "io")
                    if alt not in STOP_NORM:
                        lex.add(alt)
            if lw >= 5 and n >= 5:
                raw_ascii_clean.add(w.lower().translate(DIAC_MAP))

    derived: set[str] = set()
    for w in raw_ascii_clean:
        lw = len(w)
        if lw >= 6 and w.endswith("owac"):
            st = w[:-4]
            for suf in (
                "owal", "owala", "owalo", "owali", "owaly",
                "owany", "owana", "owane", "owanego", "owaney",
                "owaniem", "owania", "owaniu", "uie", "uia", "uje", "uja", "owawszy",
            ):
                derived.add(norm_18c(st + suf))
        elif lw >= 6 and w.endswith(("iwac", "ywac")):
            st = w[:-4]
            v = w[-4]
            for suf in (f"{v}wal", f"{v}wala", f"{v}wali", f"{v}wany", f"{v}wania", f"{v}waniu"):
                derived.add(norm_18c(st + suf))
        elif lw >= 5 and w.endswith(("ic", "yc")):
            st = w[:-2]
            v = w[-2]
            for suf in (
                f"{v}l", f"{v}la", f"{v}li", "ony", "ona", "one",
                "iony", "iona", "ione", "ioney", "ionego",
                "enie", "enia", "eniu", "eniem", f"{v}wszy",
            ):
                derived.add(norm_18c(st + suf))
        elif lw >= 5 and w.endswith("ac"):
            st = w[:-2]
            for suf in (
                "al", "ala", "alo", "ali", "aly", "any", "ana", "ane",
                "anego", "aney", "anie", "ania", "aniu", "aniem", "awszy",
            ):
                derived.add(norm_18c(st + suf))
        elif lw >= 5 and w.endswith("ski"):
            st = w[:-3]
            for suf in ("skiego", "skiemu", "skim", "ska", "skie", "skiey", "skich", "skimi"):
                derived.add(norm_18c(st + suf))
        elif lw >= 5 and w.endswith("ny"):
            st = w[:-2]
            for suf in ("nego", "nemu", "nym", "na", "ne", "ney", "nych", "nymi", "nosc", "nosci"):
                derived.add(norm_18c(st + suf))

    lex.update(w for w in derived if len(w) >= 3 and w not in STOP_NORM)

    curated = [
        "wtych", "wtym", "wtenczas", "ztad", "niechce", "niewaznie", "nieiest", "nietak", "dotad", "odtad",
        "bylo", "dalo", "mylo", "zyl", "wal", "szal", "mez", "wstac", "sedzi", "lez", "wnatrz", "kartelu",
        "kurskie", "prowadzi", "prowadzila", "przytrzymuie", "zawiadomienie", "znaczne", "kontumacya",
        "polak", "polaka", "polakowi", "polakiem", "polaku", "polacy", "polakow",
        "polski", "polskiego", "polskiemu", "polskim", "polska", "polskiey", "polskiej", "polskie", "polskich",
        "barski", "barskiego", "barskiemu", "barskim", "barska", "barskie", "barskich",
        "wielunski", "wielunskiego", "wielunskiemu", "wielunskim", "wielunska", "wielunskie", "wielunskich",
        "belski", "belskiego", "belskiemu", "belskim", "belska", "belskie", "belskich",
        "krakowski", "krakowskiego", "krakowskim", "krakowska", "krakowskie", "krakowskich",
        "kijowski", "kiiowski", "kijowskiego", "kiiowskiego", "kijowskim", "kiiowskim",
        "gostynski", "gostynskiego", "gostynskim", "gostynska",
        "rzymski", "rzymskiego", "rzymskim", "rzymska", "rzymskie", "rzymskich",
        "smotrycki", "smotryckiego", "smotryckim",
        "sapieha", "sapiecha", "sapiehy", "sapiechy", "sapieze", "sapiehe",
        "radziwill", "radziwila", "radziwillowi", "radziwillem", "radziwilow",
        "orzeszko", "orzeszkowy", "orzeszkowi", "orzeszka", "wierzbicki", "wiarzbicki",
        "francuz", "francuza", "francuzow", "francuski", "francuskiego", "francuskim", "francuskie", "francuzskie", "francuzskich", "francuskich",
        "drezno", "drezna", "dreznie", "dreznem", "preszow", "preszowa", "preszowie",
        "respons", "responsu", "respondu", "poczta", "poczty", "poczcie", "poczte", "poczt",
        "regiment", "regimentu", "regimentowi", "regimentem", "regimenty", "regimentow",
        "porcelana", "porcelany", "porcelanie", "porcelan", "expedycye", "expedycya",
        "papierach", "papiery", "papierow", "zyda", "zyd", "zydow", "zydzi",
        "ladne", "ladny", "ladna", "ladnych", "waznie", "powaznie", "przeszle", "przeszly", "przeszla", "przeszley",
        "prezenta", "prezent", "prezentow", "wyiezdra", "wyiezdzac", "wyiezdzal", "wyiazdu", "wyiazd",
        "czerwonych", "czerwony", "czerwone", "zlotych", "zloty", "zlote", "tysiace", "tysiecy", "tysiac",
        "podskarbi", "podskarbiego", "podskarbiemu", "podskarbim",
        "kasztelan", "kasztelana", "kasztelanowi", "kasztelanem",
        "starosta", "starosty", "staroscie", "starostwa", "starostwo", "starostwu",
        "marszalek", "marszalka", "marszalkowi", "marszalkiem", "marszalkow",
        "general", "generala", "generalowi", "generalem", "generalow", "generalnosc", "generalnosci", "generalny", "generalnego", "generalnemu",
        "kommendant", "komendant", "komendanta", "kommendanta",
        "izbie", "jzbie", "izba", "izby", "izbe", "projekt", "proiekt", "projektu", "proiektu",
        "legia", "legii", "legij", "legie", "moskale", "moskalow", "moskiewski", "moskiewskich",
        "kontumacyi", "rozumialabym", "rozumiala", "odpowiedziano",
        "teroznieysza", "teraznieysza", "teraznieyszy", "supplikuie", "suplikuie", "submissya", "akcess",
        "prawio", "badz", "bydz", "naynizszy", "naynizszym", "nayglebsza", "ukontentowany",
        "dobrodzieia", "dobrodzieiowi", "pierzchala", "wessel", "wessla", "piasecki",
        "nadiechal", "wyiachal", "iachal", "zachorowal", "wyraza", "doloze", "wykonai", "wykonac",
        "tyn", "ciesia", "cieszyn", "krotce", "obszernie", "zapewne", "pieniadze", "pieniedzy",
        "odebrac", "informowac", "informowal", "informowa", "sekret", "honor", "honoru",
        "niektorzy", "mawili", "slaby", "wiemy", "protekcyi", "panskiey", "podnozkiem",
        "zatym", "dlatego", "przeto", "poniewaz", "iednak", "iedno", "azeby", "zeby", "gdyz", "gdyby", "iezeli",
        "wszystkie", "wszystka", "ktorego", "ktorych", "ktore", "swoie", "swoiey", "swoich",
        "iego", "iey", "tey", "tych", "tym", "iest", "iak", "iako", "iuz", "ieszcze", "moze", "mozna", "trzeba",
        "wielu", "wielki", "wielkiego", "wielkie", "ludzi", "rachuia", "znayduie", "przyszla", "przyszly",
        "wojewody", "woiewody", "woiewoda", "paryza", "wegier", "porty", "porta", "zegarkow",
        "turek", "turka", "turkowi", "turki", "turkiey", "tureckiey", "poniechac", "ponierac",
        "gotowiznie", "gotowizna", "gotowizny", "gotowizne",
        "deklarowala", "deklarowal", "ukladaniu", "ukladania", "konsylion", "konsylium", "doba",
        "poprawioney", "poprawiony", "usadzeniu", "osadzeniu", "okolicznosci",
        "ordynata", "ordynatosc", "ordynacyi", "relacyi", "moznosci", "powieciwszy", "powiedziawszy",
        "galenteryi", "galanterii", "galanterya", "doczekac", "ciestynowi", "krystynowi", "naypredzey",
        "serwis", "serwisu", "uradowali", "equipas", "equipaz", "equipazu", "ekwipaz",
        "mogl", "mogla", "mogli", "moglo", "wedlug", "wedlg",
        "skarbu", "skarb", "skarbowi", "liscie", "rzeczyckiego", "rzeczycki", "wiele", "bez",
        "służbie", "służba", "brakło", "przyiachała", "przyjechała", "mąż",
        "przybyła", "przybyciem", "swoim", "swojm", "rzecżyckiego", "piński",
        "czynienia", "dziękować", "podziękować", "dziekować", "oddaia", "oddaią",
        "lasocki", "lasockiemu", "wieźć", "obozą", "obozem", "przenosię",
    ]
    for w in curated:
        nw = norm_18c(w)
        if len(nw) >= 3 and nw not in STOP_NORM:
            lex.add(nw)
            if "ia" in nw:
                alt = nw.replace("ia", "io")
                if alt not in STOP_NORM:
                    lex.add(alt)

    nie_forms = {"nie" + w for w in list(lex) if len(w) >= 5 and not w.startswith("nie")}
    lex.update(nie_forms)
    lex -= STOP_NORM
    _VALID_CACHE.clear()
    return lex


class SyntaxScorer:
    """Spaced character 5-gram (m5_spaced) + 6-gram (m6_spaced) + word-bigram LM."""

    def __init__(self, repo_root: Path, lm_mod) -> None:
        t0 = time.time()
        self.lm = lm_mod
        self.m5_spaced = lm_mod.load("pl-1790", order=5, spaces=True)
        self.m6_spaced = lm_mod.load("pl-1790", order=6, spaces=True)

        corp_path = repo_root / "lang" / "corpora" / "pl-1790.txt"
        txt = read_text_lf(corp_path) if corp_path.is_file() else ""
        raw_words = re.findall(r"[A-Za-ząćęłńóśźżàáĄĆĘŁŃÓŚŹŻÀÁ]+", txt)
        words = [w for w in (norm_18c(x) for x in raw_words) if w]
        self.uni = collections.Counter(words)
        self.bi = collections.Counter(zip(words, words[1:]))
        self.tot_uni = sum(self.uni.values())
        self.vocab_sz = len(self.uni) + 1
        self.default_uni_p = 0.5 / (self.tot_uni + 0.5 * self.vocab_sz)
        print(
            f"[SYNTAX] Loaded m5_spaced, m6_spaced, and {len(self.bi):,} word bigrams in {time.time() - t0:.2f}s",
            flush=True,
        )

    def score_text_syntax(self, joined_text: str, fast: bool = False) -> tuple[float, int, float, int]:
        clean = re.sub(r"\[\?([^\]]+)\]", r"\1", joined_text)
        s_norm = " " + self.lm.norm(clean, "modern", spaces=True) + " "
        m = self.m5_spaced if fast else self.m6_spaced
        nch = max(1, len(s_norm) - m.order + 1)
        sp_lp = float(m.score(s_norm)) if len(s_norm) >= m.order else 0.0

        ws = [w for w in (norm_18c(x) for x in clean.split()) if w]
        if len(ws) < 2:
            return sp_lp, nch, -8.0, 1
        bg_lp = 0.0
        uni = self.uni
        bi = self.bi
        tot_u = self.tot_uni + 0.5 * self.vocab_sz
        def_p = self.default_uni_p
        for i in range(1, len(ws)):
            w0, w1 = ws[i - 1], ws[i]
            if w0 == w1:
                bg_lp -= 2.5
            p_uni = (uni[w1] + 0.5) / tot_u if w1 in uni else def_p
            c0 = uni.get(w0, 0)
            if c0 > 0:
                c01 = bi.get((w0, w1), 0)
                p = 0.75 * (c01 / c0) + 0.25 * p_uni
            else:
                p = 0.25 * p_uni
            bg_lp += math.log(max(p, 1e-9))
        return sp_lp, nch, bg_lp, len(ws) - 1
