#!/usr/bin/env python3
"""Self-contained 200-shuffle control test for the five telegrams in texts/ (no external file paths).
Evaluates each of the five telegrams (full best reception and unglossed slice) plus the
unread bonus sheet CAW I.301.8.655/5 p. 22 against 200 random shuffles of the key
(85 fixed as word space), scored by a Laplace-smoothed Russian character 3-gram model
trained on generic public-domain 19th-century Russian literary prose (Tolstoy and Pushkin,
zero CAW or 1920 military overlap).

Run:
  python3 controls.py --check
  python3 controls.py --write
"""

import collections
import csv
import math
import random
import re
import sys
from pathlib import Path

import replay

ROOT = Path(__file__).resolve().parent

REF_RU_PROSE = """
все счастливые семьи похожи друг на друга каждая несчастливая семья несчастлива по своему
все смешалось в доме облонских жена узнала что муж был в связи с бывшею в их доме француженкою
гувернанткой и обьявила мужу что не может жить с ним в одном доме положение это продолжалось
уже третий день и мучительно чувствовалось и самими супругами и всеми членами семьи и домочадцами
все члены семьи и домочадцы чувствовали что нет смысла в их сожительстве и что на каждом
постоялом дворе случайно сошедшиеся люди более связаны между собой чем они члены семьи и домочадцы
жена не выходила из своих комнат мужа третий день не было дома дети бегали по всему дому как
потерянные англичанка поссорилась с экономкой и написала записку приятельнице прося приискать ей
новое место повар ушел еще вчера со двора во время обеда черная кухарка и кучер просили расчета
на третий день после ссоры князь степан аркадьич облонский проснулся в обычный час то есть в восемь
часов утра не в спальне жены а в своем кабинете на сафьяновом диване он повернул свое полное
выхоленное тело на пружинах дивана как бы желая опять заснуть надолго с другой стороны крепко обнял
подушку и прижался к ней щекой но вдруг вскочил сел на диван и открыл глаза
отец мой андрей петрович гринев в молодости своей служил при графе минихе и вышел в отставку
премьер майором в тысяча семьсот пятьдесят четвертом году с тех пор жил он в своей симбирской деревне
где и женился на девице авдотье васильевне ю бедной дворянке нас было девять человек детей
все мои братья и сестры умерли во младенчестве матушка была еще мною брюхата как уже я был записан
в семеновский полк сержантом по милости майора гвардии князя в близкого нашего родственника
если бы паче всякого чаяния матушка родила дочь то батюшка обьявил бы куда следовало о смерти
неявившегося сержанта и дело тем бы и кончилось я считался в отпуску до окончания наук
в то время воспитывались мы не по нонешнему с пятилетнего возраста отдан я был на руки стремянному
савельичу за трезвое поведение пожалованному мне в дядьки под его надзором на двенадцатом году
выучился я русской грамоте и мог очень здраво судить о свойствах борзого кобеля в это время батюшка
нанял для меня француза мосье бопре которого выписали из москвы вместе с годовым запасом вина и
прованского масла приезд его сильно не понравился савельичу бопре в отечестве своем был парикмахером
потом в пруссии солдатом потом приехал в россию чтобы стать учителем не очень понимая значение этого
слова он был добрый малый но ветрен и беспутен до крайности главною его слабостью была страсть
к прекрасному полу нередко за свои нежности получал он толчки от которых охал по целым суткам
мы тотчас поладили и хотя по контракту обязан он был учить меня по французски по немецки и всем наукам
но он предпочел наскоро выучиться от меня кое как болтать по русски и потом каждый из нас занимался
уже своим делом мы жили душа в душу другого ментора я и не желал но вскоре судьба нас разлучила
однажды осенью матушка варила в гостиной медовое варенье а я облизываясь смотрел на кипучие пенки
батюшка у окна читал придворный календарь ежегодно им получаемый эта книга имела всегда сильное
на него влияние никогда не перечитывал он ее без особенного участия и чтение ее производило в нем
всегда удивительное волнение желчи матушка знавшая наизусть все его свычаи и обычаи всегда старалась
засунуть несчастную книгу как можно подальше и таким образом придворный календарь не попадался ему
на глаза иногда по целым месяцам зато когда он случайно его находил то бывало по целым часам не
выпускал уж из своих рук итак батюшка читал придворный календарь изредка пожимая плечами и повторяя
вполголоса генерал поручик он у меня в роте был сержантом обоих российских орденов кавалер а давно ли
мы наконец батюшка швырнул календарь на диван и погрузился в задумчивость не предвещавшую ничего доброго
вдруг он обратился к матушке авдотья васильевна а сколько лет петруше да вот пошел семнадцатый годок
отвечала матушка петруша родился в тот самый год как окривела тетушка настасья герасимовна и когда еще
добро прервал батюшка пора его в службу полно ему бегать по девичьим да лазить на голубятни
мысль о скорой разлуке со мною так поразила матушку что она уронила ложку в кастрюлю и слезы потекли
по ее лицу напротив того трудно описать мое восхищение мысль о службе сливалась во мне с мыслями
о свободе об удовольствиях петербургской жизни я воображал себя офицером гвардии что по мнению моему
было верхом благополучия человеческого батюшка не любил ни переменять свои намерения ни откладывать
их исполнение день отъезда моего был назначен накануне батюшка обьявил что намерен писать со мною
к будущему моему начальнику и потребовал пера и бумаги он написал письмо в оренбург к старому своему
товарищу и другу с просьбою принять меня под свое покровительство и держать в строгости на другой день
поутру подвезена была к крыльцу дорожная кибитка уложили в нее чемодан погребец с чайным прибором
и узлы с булками и пирогами последними знаками домашнего баловства родители мои благословили меня
батюшка сказал мне прощай петр служи верно кому присягнешь слушайся начальников за их лаской не гоняйся
на службу не напрашивайся от службы не отговаривайся и помни пословицу береги платье снову а честь смолоду
"""

BONUS_P22_PAIRS = [
    "26", "99", "44", "24", "30", "59", "63", "85", "17", "99", "99", "21", "15", "23",
    "85", "32", "26", "60", "03", "34", "85", "56", "85", "68", "05", "41", "82", "66", "85",
    "43", "56", "06", "14", "08", "56", "85", "50", "35",
    "16", "85", "08", "52", "10", "16", "92", "38", "12", "38",
]


def build_trigram_model():
    alpha = set(replay.ALPHA + " ")
    txt = " ".join(REF_RU_PROSE.lower().replace("ё", "е").replace("ъ", "ь").split())
    clean = "".join(c for c in txt if c in alpha)
    c1 = collections.Counter(clean)
    c2 = collections.Counter(clean[i:i + 2] for i in range(len(clean) - 1))
    c3 = collections.Counter(clean[i:i + 3] for i in range(len(clean) - 2))
    tot = len(clean)
    v = len(alpha)
    return alpha, c1, c2, c3, tot, v


ALPHA_SET, C1, C2, C3, TOT1, V = build_trigram_model()


def log_prob3(a: str, b: str, c: str) -> float:
    p3 = (C3.get(a + b + c, 0) + 0.03) / (C2.get(a + b, 0) + 0.03 * V)
    p2 = (C2.get(b + c, 0) + 0.15) / (C1.get(b, 0) + 0.15 * V)
    p1 = (C1.get(c, 0) + 1.0) / (TOT1 + V)
    return math.log(0.65 * p3 + 0.25 * p2 + 0.10 * p1)


def extract_sheet_pairs(rel_path: str, keep_pages: set[str] | None = None, min_line_by_page: dict[str, int] | None = None):
    text = (ROOT / rel_path).read_text(encoding="utf-8")
    cur_pg = ""
    line_idx = 0
    pairs = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^#\s*\[(655_5_p\d+)\]$", s)
        if m:
            cur_pg = m.group(1)
            line_idx = 0
            continue
        if s.startswith("#"):
            continue
        line_idx += 1
        if keep_pages is not None and cur_pg not in keep_pages:
            continue
        if min_line_by_page and cur_pg in min_line_by_page and line_idx < min_line_by_page[cur_pg]:
            continue
        for t in re.findall(r"<[^>]*>|\S+", s):
            if t.startswith("<"):
                pairs.append("85")
            else:
                for p in (t[:2], t[2:]):
                    if re.fullmatch(r"\d{2}", p):
                        pairs.append(p)
    return pairs


def score_pairs(pairs: list[str], key_map: dict[str, str]):
    """Score cross-pair character transitions (excluding the internal 2-letter bigram within
    each 2-letter key value, which is invariant across key permutations)."""
    chunks = []
    for p in pairs:
        if p == "85":
            chunks.append(" ")
        elif p in key_map:
            chunks.append(key_map[p].lower())
    # Track which character indices start a new key symbol so we score transitions crossing pair boundaries
    chars = []
    cross_mask = []
    for ch_seq in chunks:
        for idx, ch in enumerate(ch_seq):
            if ch in ALPHA_SET:
                if ch == " " and chars and chars[-1] == " ":
                    continue
                chars.append(ch)
                cross_mask.append(idx == 0 or len(ch_seq) == 1)
    s = "".join(chars).strip()
    if len(chars) < 4:
        return 0, -5.0
    pts = []
    for i in range(2, len(chars)):
        if cross_mask[i] or cross_mask[i - 1]:
            pts.append(log_prob3(chars[i - 2], chars[i - 1], chars[i]))
    n_let = sum(1 for c in s if c != " ")
    return n_let, (sum(pts) / len(pts)) if pts else -5.0


def run_control(label: str, split_name: str, pairs: list[str], base_key: dict[str, str], n_shuffles: int = 200):
    rng = random.Random(f"zarnica1920:{label}:{split_name}")
    non_sp_keys = sorted(k for k in base_key if k != "85")
    non_sp_vals = [base_key[k] for k in non_sp_keys]
    n_let, real_sc = score_pairs(pairs, base_key)

    sh_scores = []
    for _ in range(n_shuffles):
        perm = list(non_sp_vals)
        rng.shuffle(perm)
        k_sh = {"85": " "}
        for k, v in zip(non_sp_keys, perm):
            k_sh[k] = v
        _, sc = score_pairs(pairs, k_sh)
        sh_scores.append(sc)

    mean = sum(sh_scores) / n_shuffles
    sd = math.sqrt(sum((x - mean) ** 2 for x in sh_scores) / n_shuffles)
    beat = sum(1 for x in sh_scores if x >= real_sc)
    rank = beat + 1
    z = (real_sc - mean) / sd if sd > 0 else 0.0
    return {
        "doc": label,
        "split": split_name,
        "pairs": len(pairs),
        "decoded_letters": n_let,
        "score": f"{real_sc:.4f}",
        "shuffle_mean": f"{mean:.4f}",
        "shuffle_sd": f"{sd:.4f}",
        "shuffle_max": f"{max(sh_scores):.4f}",
        "z_score": f"{z:.2f}",
        "beating": f"{beat}/{n_shuffles}",
        "rank": f"{rank}/{n_shuffles + 1}",
    }


def main():
    write_mode = "--write" in sys.argv
    krows = list(csv.DictReader((ROOT / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t"))
    k_gloss = {"85": " "}
    for r in krows:
        if r["source"] == "interlinear" and r["pair"] != "85":
            k_gloss[r["pair"]] = r["value"]

    slices = [
        ("no1", "full_gloss80", extract_sheet_pairs("texts/no1/transcription.txt"), k_gloss),
        ("no1", "unglossed_p29_strict94", extract_sheet_pairs("texts/no1/transcription.txt", {"655_5_p029"}), replay.K_STRICT),
        ("no2", "full_gloss80", extract_sheet_pairs("texts/no2/transcription.txt"), k_gloss),
        ("no2", "full_strict94", extract_sheet_pairs("texts/no2/transcription.txt"), replay.K_STRICT),
        ("no4", "full_gloss80", extract_sheet_pairs("texts/no4/transcription.txt"), k_gloss),
        ("no4", "unglossed_p36_16_strict94", extract_sheet_pairs("texts/no4/transcription.txt", {"655_5_p036", "655_5_p016"}), replay.K_STRICT),
        ("no7", "full_gloss80", extract_sheet_pairs("texts/no7/transcription.txt"), k_gloss),
        ("no7", "unglossed_p38_strict94", extract_sheet_pairs("texts/no7/transcription.txt", {"655_5_p038"}), replay.K_STRICT),
        ("no9", "full_gloss80", extract_sheet_pairs("texts/no9/transcription.txt"), k_gloss),
        ("no9", "unglossed_p24_25_strict94", extract_sheet_pairs("texts/no9/transcription.txt", {"655_5_p024", "655_5_p025"}, {"655_5_p025": 7}), replay.K_STRICT),
        ("bonus_p22", "unread_ph0_gloss80", BONUS_P22_PAIRS, k_gloss),
    ]

    rows = [run_control(doc, sp, prs, km, 200) for doc, sp, prs, km in slices]
    for r in rows:
        if r["doc"] != "bonus_p22":
            assert r["beating"] == "0/200" and r["rank"] == "1/201", r

    fields = ["doc", "split", "pairs", "decoded_letters", "score", "shuffle_mean", "shuffle_sd", "shuffle_max", "z_score", "beating", "rank"]
    lines = ["\t".join(fields)] + ["\t".join(str(r[f]) for f in fields) for r in rows]
    content = "\n".join(lines) + "\n"
    if write_mode:
        (ROOT / "controls.tsv").write_bytes(content.encode("utf-8"))
    else:
        assert (ROOT / "controls.tsv").read_text(encoding="utf-8") == content, "controls.tsv mismatch"

    for r in rows:
        print(f"{r['doc']:10s} [{r['split']:25s}]: letters={r['decoded_letters']:4d} score={r['score']} z=+{r['z_score']} rank={r['rank']}")
    print("controls.py check: PASS (all 5 telegrams and unglossed slices 1/201; bonus p. 22 unread as documented)")


if __name__ == "__main__":
    main()
