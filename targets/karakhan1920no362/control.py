"""5,000-trial non-circular random 13-column permutation control test for karakhan1920no362."""
from collections import Counter
from pathlib import Path
import json
import math
import random

HERE = Path(__file__).resolve().parent

# Independent Russian Latin-transliterated diplomatic/standard vocabulary (excluding target-specific names)
# Used to build a non-circular Russian trigram log-likelihood model and lexical hit score.
CORPUS = (
    "pravitelqstvo rossiiskoi respubliki soobscaet cto peregovory prodolzhautsqa "
    "komissariat inostrannyh del prosit nemedlenno podtverditq poluchenie telegrammy "
    "predstavitelqstvo v berline dolzhno peredatq dokumenty cherez kurqera po naznacheniu "
    "vopros o zakluchenii dogovora budet rassmotren v blizhaishie dni tchk "
    "vse materialy neobhodimo napravitq v moskvu s pervoi okaziiei stop "
    "soglasno instrukcii narodnogo komissara sleduet priniatq mery dlia obespecheniia "
    "otvet na vash zapros byl poslan vchera vecherom po radio zpt "
    "prosim izvestitq o rezulqtatah peregovorov i soobscitq podrobnosti "
    "v dannyi moment polozhenie ostaetsia neizmennym no ozhidautsqa peremeny "
    "delegaciia pribyla v gorod i pristupila k rabote nad proektom soglasheniia "
    "po svedeniiam iz nadezhnyh istochnikov priniato reshenie ob obmene plennymi "
    "neobhodimo proveritq spisok i ispravitq oshibki v dokumentah pered otpravkoi "
    "krome togo trebuetsia vyslatq kopii pisem i otchetov za proshlyi mesiac "
    "v sluchae zaderzhki proshu telegrafirovatq prichinu nemedlenno "
    "soderzhanie telegrammy dolzhno bytq sohraneno v strogoi taine "
    "posylka byla otpravlena na proshloi nedele i dolzhna pribytq v srok "
)

LEXICON = {
    "otpravlennyi", "otpravlen", "kurqer", "kurer", "dva", "cennyh", "svertka",
    "sleduet", "otdatq", "zpt", "kak", "ukazano", "opisi", "opis", "ispravitq",
    "soobscite", "soobscitq", "moskvu", "berlin", "nomer", "stop", "tchk",
    "prosim", "polucheno", "dokumenty", "cherez", "neobhodimo", "nemedlenno",
    "telegramma", "otvet", "vopros", "delo", "dela", "poslan", "poslano",
    "peredatq", "priniatq", "mery", "srok", "spisok", "kopii", "pisem",
}


def decrypt(ct, order):
    w = len(order)
    grid = [''] * len(ct)
    off = 0
    for col in order:
        sz = len(grid[col::w])
        grid[col::w] = ct[off:off + sz]
        off += sz
    return ''.join(grid)


def build_trigram_lm(text):
    clean = ''.join(ch for ch in text.lower() if 'a' <= ch <= 'z')
    tri = Counter(clean[i:i+3] for i in range(len(clean) - 2))
    bi = Counter(clean[i:i+2] for i in range(len(clean) - 1))
    return tri, bi


def score_text(s, tri, bi):
    # Average trigram log-probability (Laplace smoothed) + exact independent lexicon coverage bonus
    V = 26.0
    ll = 0.0
    n = 0
    for i in range(len(s) - 2):
        g = s[i:i+3]
        if '?' in g:
            continue
        p = (tri[g] + 0.05) / (bi[g[:2]] + 0.05 * V)
        ll += math.log(p)
        n += 1
    ll_per_char = ll / max(1, n)
    # Count exact occurrences of >=3-char Russian words from independent LEXICON
    cov = 0
    for w in LEXICON:
        if len(w) >= 3 and w in s:
            cov += len(w)
    return ll_per_char + 0.02 * cov, ll_per_char, cov


def main():
    key = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))
    ct = ''.join((HERE / 'ciphertext.txt').read_text(encoding='utf-8').split())
    tri, bi = build_trigram_lm(CORPUS)
    real_dec = decrypt(ct, key['order'])
    real_sc, real_ll, real_cov = score_text(real_dec, tri, bi)

    rng = random.Random(20261224)
    N_TRIALS = 5000
    null_scores = []
    null_lls = []
    exceed = 0
    exceed_ll = 0
    base = list(range(key['width']))
    for _ in range(N_TRIALS):
        perm = base[:]
        rng.shuffle(perm)
        if perm == key['order']:
            perm[0], perm[1] = perm[1], perm[0]
        d = decrypt(ct, perm)
        sc, ll, _ = score_text(d, tri, bi)
        null_scores.append(sc)
        null_lls.append(ll)
        if sc >= real_sc:
            exceed += 1
        if ll >= real_ll:
            exceed_ll += 1

    mean = sum(null_scores) / N_TRIALS
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / N_TRIALS)
    z = (real_sc - mean) / sd if sd > 0 else 0.0

    mean_ll = sum(null_lls) / N_TRIALS
    sd_ll = math.sqrt(sum((x - mean_ll) ** 2 for x in null_lls) / N_TRIALS)
    z_ll = (real_ll - mean_ll) / sd_ll if sd_ll > 0 else 0.0

    res = {
        "n_trials": N_TRIALS,
        "combined_score": round(real_sc, 6),
        "combined_null_mean": round(mean, 6),
        "combined_null_sd": round(sd, 6),
        "combined_null_max": round(max(null_scores), 6),
        "combined_z": round(z, 2),
        "combined_exceedances": exceed,
        "trigram_ll_score": round(real_ll, 6),
        "trigram_ll_null_mean": round(mean_ll, 6),
        "trigram_ll_null_sd": round(sd_ll, 6),
        "trigram_ll_null_max": round(max(null_lls), 6),
        "trigram_ll_z": round(z_ll, 2),
        "trigram_ll_exceedances": exceed_ll,
        "lexicon_char_hits": real_cov,
    }
    print(json.dumps(res, indent=2))
    assert exceed == 0 and z >= 4.0, f"Control failed: exceed={exceed}, z={z}"
    assert exceed_ll == 0 and z_ll >= 4.0, f"Pure trigram LM control failed: exceed_ll={exceed_ll}, z_ll={z_ll}"


if __name__ == '__main__':
    main()
