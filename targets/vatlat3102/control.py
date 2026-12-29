#!/usr/bin/env python3
"""Permutation statistical control for vatlat3102 (Vat. lat. 3102, ff. 28r-28v).

Tests whether the 18-sign substitution key applied to the 35 straight-read cipher words
produces real Latin significantly better than 5,000 random permutations of the same 18-letter
value inventory. Uses only the Python standard library and the repository's Latin lexicon
(if available) or a built-in classical/medieval Latin character 3-gram distribution.
"""
import collections
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode

# Built-in fallback Latin trigram reference (disjoint classical prose; used only if repo corpus is absent)
LATIN_SAMPLE = (
    "quo usque tandem abutere catilina patientia nostra quam diu etiam furor iste tuus nos eludet "
    "quem ad finem sese effrenata iactabit audacia nihilne te nocturnum praesidium palati nihil "
    "urbis uigiliae nihil timor populi nihil concursus bonorum omnium nihil hic munitissimus "
    "habendi senatus locus nihil horum ora uoltusque mouerunt patere tua consilia non sentis "
    "constrictam iam horum omnium scientia teneri coniurationem tuam non uides quid proxima quid "
    "superiore nocte egeris ubi fueris quos conuocaueris quid consilii ceperis quem nostrum "
    "ignorare arbitraris o tempora o mores senatus haec intellegit consul uidet hic tamen uiuit "
    "uiuit immo uero etiam in senatum uenit fit publici consilii particeps notat et designat oculis "
    "ad caedem unum quemque nostrum nos autem fortes uiri satis facere rei publicae uidemur si "
    "istius furorem ac tela uitemus ad mortem te catilina duci iussu consulis iam pridem oportebat "
    "in te conferri pestem quam tu in nos omnes iam diu machinaris "
    "facturusne operae pretium sim si a primordio urbis res populi romani perscripserim nec satis "
    "scio nec si sciam dicere ausim quippe qui cum ueterem tum uolgatam esse rem uideam dum noui "
    "semper scriptores aut in rebus certius aliquid allaturos se aut scribendi arte rudem "
    "uetustatem superaturos credunt utcumque erit iuuabit tamen rerum gestarum memoriae principis "
    "terrarum populi pro uirili parte et ipsum consuluisse et si in tanta scriptorum turba mea "
    "fama in obscuro sit nobilitate ac magnitudine eorum me qui nomini officient meo consoler "
    "quamquam te marce fili annum iam audientem cratippum idque athenis abundare oportet praeceptis "
    "institutisque philosophiae propter summam et doctoris auctoritatem et urbis quorum alter te "
    "scientia augere potest altera exemplis tamen ut ipse ad meam utilitatem semper cum graecis "
    "latina coniunxi neque id in philosophia solum sed etiam in dicendi exercitatione feci idem "
    "tibi censeo faciendum ut par sis in utriusque orationis facultate quam quidem ad rem nos ut "
    "uidemur magnum attulimus adiumentum hominibus nostris ut non modo graecarum litterarum rudes "
    "sed etiam docti aliquantum se arbitrentur adeptos et ad dicendum et ad iudicandum "
    "sed omnium societatum nulla praestantior est nulla firmior quam cum uiri boni moribus similes "
    "sunt familiaritate coniuncti illud enim honestum quod saepe dicimus etiam si in alio cernimus "
    "tamen nos mouet atque illi in quo id inesse uidetur amicos facit et quamquam omnis uirtus nos "
    "ad se allicit facitque ut eos diligamus in quibus ipsa inesse uideatur tamen iustitia et "
    "liberalitas id maxime efficit nihil autem est amabilius nec copulatius quam morum similitudo "
    "bonorum in quibus enim eadem studia sunt eaedem uoluntates in iis fit ut aeque quisque altero "
    "delectetur ac se ipso efficiturque id quod pythagoras uult in amicitia ut unus fiat ex "
    "pluribus magna etiam illa communitas est quae conficitur ex beneficiis ultro et citro datis "
    "acceptisque quae et mutua et grata dum sunt inter quos ea sunt firma deuinciuntur societate "
    "mundum et hoc quodcumque nomine alio caelum appellare libuit cuius circumflexu degunt cuncta "
    "numen esse credi par est aeternum immensum neque genitum neque interiturum umquam huius extera "
    "indagare nec interest hominum nec capit humanae coniectura mentis sacer est aeternus immensus "
    "totus in toto immo uero ipse totum infinitus ac finito similis omnium rerum certus et similis "
    "incerto extra intra cuncta complexus in se idemque rerum naturae opus et rerum ipsa natura "
    "omnis homines qui sese student praestare ceteris animalibus summa ope niti decet ne uitam "
    "silentio transeant ueluti pecora quae natura prona atque uentri oboedientia finxit sed nostra "
    "omnis uis in animo et corpore sita est animi imperio corporis seruitio magis utimur alterum "
    "nobis cum dis alterum cum beluis commune est quo mihi rectius uidetur ingeni quam uirium "
    "opibus gloriam quaerere et quoniam uita ipsa qua fruimur breuis est memoriam nostri quam "
    "maxume longam efficere nam diuitiarum et formae gloria fluxa atque fragilis est uirtus clara "
    "aeternaque habetur sed diu magnum inter mortalis certamen fuit uine corporis an uirtute animi "
    "res militaris magis procederet nam et prius quam incipias consulto et ubi consulueris mature "
    "facto opus est ita utrumque per se indigens alterum alterius auxilio eget "
)


def build_trigram_model():
    # Try to use the repository's Latin corpus if running inside the DB repo
    candidates = [
        HERE.parent.parent / "lang" / "corpora" / "la-latlib-letters.txt",
    ]
    text = None
    for p in candidates:
        if p.exists():
            text = p.read_text(encoding="utf-8", errors="ignore")[:500000]
            source = str(p.name)
            break
    if text is None:
        text = LATIN_SAMPLE
        source = "built-in Latin sample"

    clean = []
    for ch in text.lower():
        if "a" <= ch <= "z":
            clean.append("u" if ch == "v" else "i" if ch == "j" else ch)
        elif clean and clean[-1] != " ":
            clean.append(" ")
    words = "".join(clean).split()

    c3 = collections.Counter()
    c2 = collections.Counter()
    for w in words:
        s = "^" + w + "$"
        for i in range(len(s) - 2):
            c3[s[i:i + 3]] += 1
            c2[s[i:i + 2]] += 1
    vocab = 26
    return c3, c2, vocab, source


def score_words(word_list, c3, c2, vocab):
    total = 0.0
    n = 0
    for w in word_list:
        s = "^" + w.replace("v", "u").replace("j", "i") + "$"
        for i in range(len(s) - 2):
            tri = s[i:i + 3]
            bi = s[i:i + 2]
            p = (c3[tri] + 0.5) / (c2[bi] + 0.5 * vocab)
            total += math.log(p)
            n += 1
    return total / n if n else float("-inf")


def main():
    key, _ = decode.load_key()
    words = decode.load_words()
    exact_sign_words = [w["signs"] for w in words if w["status"] == "exact"]

    c3, c2, vocab, source = build_trigram_model()
    real_words = ["".join(key[s] for s in sw) for sw in exact_sign_words]
    real_score = score_words(real_words, c3, c2, vocab)

    signs = sorted(key.keys())
    vals = [key[s] for s in signs]
    rng = random.Random(20261229)
    n_trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(n_trials):
        perm = vals[:]
        rng.shuffle(perm)
        pmap = dict(zip(signs, perm))
        pwords = ["".join(pmap[s] for s in sw) for sw in exact_sign_words]
        sc = score_words(pwords, c3, c2, vocab)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = sum(null_scores) / n_trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / n_trials)
    z = (real_score - mean) / sd if sd else 0.0
    p_val = (exceed + 1) / (n_trials + 1)
    print(f"Control ({source}, {len(exact_sign_words)} exact words, {n_trials} random key permutations):")
    print(f"  real   = {real_score:.6f}")
    print(f"  null   = {mean:.6f} (sd {sd:.6f}, max {max(null_scores):.6f})")
    print(f"  z      = {z:.2f}, exceedances = {exceed}/{n_trials}, p = {p_val:.6f}")
    if z < 5.0 or exceed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
