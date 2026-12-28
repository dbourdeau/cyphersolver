# -*- coding: utf-8 -*-
"""Is the Alphen inscription a garbled copy of Psalm 143:1 (Vulgate numbering)?

Usage: python psalm_test.py <VulgClementine.txt>
The Vulgate text is scrollmapper/bible_databases, formats/txt/VulgClementine.txt (not stored here).
Needs rapidfuzz.

Score: excess = LCS(text, verse) - mean LCS(shuffled text, verse), so only letter ORDER counts.
Null: every Vulgate verse start, cut to the length of the psalm verse (windows with 'docet manus' left out).
p = (1 + null windows scoring at least as high) / (1 + windows). Three seeds.

CAUTION. The hypothesis was formed after looking at the text, and one of the five blades used as negative
controls (Karlstad, 18 letters) also scores p < 0.01. Read the p-values as suggestive, not as proof.
"""
import random
import re
import sys
import unicodedata

from rapidfuzz.distance import LCSseq

PSALM = "Benedictus Dominus Deus meus qui docet manus meas ad prelium et digitos meos ad bellum"

TEXTS = {
    # this blade: re-read on the Provincial Depot photographs (inscription.txt), and van Hasselt's 2014 text
    "alphen_reread": "BENEDOXOEFISSCSDRRISCDICECMTINIUSCSDNI" "DIOXMTINIUSESDIOMTINIUSCSDICCCMTDICNIUSI",
    "alphen_2014": "BENEDOXOFTISSCSDRRISCDICECMTINIUSCSDNI" "DIOXMTINIUSESDIOMTINIUSCSDICCCMTDICIIZISI",
    "alphen_reread_without_BENED": "OXOEFISSCSDRRISCDICECMTINIUSCSDNI" "DIOXMTINIUSESDIOMTINIUSCSDICCCMTDICNIUSI",
    # face B with its three damaged signs (N I read by spacing only) left out
    "alphen_face_B_sure_letters": "DIOXMTINIUSESDIOMTINIUSCSDICCCMTDICUSI",
    "alphen_face_A": "BENEDOXOEFISSCSDRRISCDICECMTINIUSCSDNI",
    "alphen_face_B": "DIOXMTINIUSESDIOMTINIUSCSDICCCMTDICNIUSI",
    # blades already linked to the psalm in print; lacunae dropped (schwertfechten.ch, after Glosek & Kajzer 1977)
    "pos_paczkow": "BENECTUSINUSDEUSMEUSUIDADPRELIOSETDIGITOSMEOS",
    "pos_seewen": "BENEDICATINTUSRICIUSRANUSMUSADPRELIUSMEUSRU",
    "pos_levetzow": "BENEDICATINIUSDICITRAIUCNIUIOMUENIENIUSUSDICNIUSDICITRAIUXNIEITRAI",
    "pos_liuksiala": "BENEDICATNISDOCATRAAONELUMINIEBEISMIEDOCACIUSN",
    # blades with no known link to the psalm (Wagner et al. 2009; Witham re-read 2026)
    "neg_fyris74": "SCSDXCEROXMATRCIIISSCSDXCERNISSCSDXMTOERISC",
    "neg_marburg": "NEHDXOEHRNISSDXOEHRNISS",
    "neg_karlstad": "ERTISSDXCNERTISSDX",
    "neg_witham": "NDXOXCHWDNCHDXORVI",
    "neg_stomer": "NEDRINFISSDRNFISCCDXMAISSDRIFISSDRIN" "NEDRIATNGDRINFISRCCDRINCDRINFISSDRINEN",
}
TEXTS["ctrl_face_B_reversed"] = TEXTS["alphen_face_B"][::-1]
TEXTS["ctrl_alphen_reversed"] = TEXTS["alphen_reread"][::-1]


def norm(s):
    s = s.lower().replace("æ", "e").replace("œ", "e")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if "a" <= c <= "z")
    return s.replace("v", "u").replace("j", "i")


def words(s):
    s = unicodedata.normalize("NFD", s.lower().replace("æ", "e").replace("œ", "e"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.findall("[a-z]+", s.replace("v", "u").replace("j", "i"))


def embedded(word, text):
    it = iter(text)
    return all(c in it for c in word)


def main(path):
    raw = [l.split("]", 1)[1] for l in open(path, encoding="utf8") if l.startswith("[")]
    psalm = norm(PSALM)
    n = len(psalm)
    verses = [norm(v) for v in raw]
    stream = "".join(verses)
    null, p = [], 0
    for v in verses:
        w = stream[p:p + n]
        p += len(v)
        if len(w) == n and "docetmanus" not in w:
            null.append(w)
    bened = [w for w in null if w.startswith("benedi")]
    print("psalm letters", n, "| null windows", len(null), "| of which begin benedi-", len(bened))
    for seed in (1, 2, 3):
        rng = random.Random(seed)
        print("\nseed", seed)
        for name, t in TEXTS.items():
            t = norm(t)
            sh = ["".join(rng.sample(t, len(t))) for _ in range(40)]

            def excess(w):
                return LCSseq.similarity(t, w) - sum(LCSseq.similarity(s, w) for s in sh) / len(sh)

            obs = excess(psalm)
            ge = sum(excess(w) >= obs for w in null)
            gb = sum(excess(w) >= obs for w in bened)
            print(f"  {name:30s} excess {obs:6.2f}  p = {(ge + 1) / (len(null) + 1):.4f}  benedi- {gb}/{len(bened)}")

    print("\nVulgate word types of 7+ letters contained, in order, in each group:")
    vocab = {}
    for v in raw:
        for w in words(v):
            if len(w) >= 7:
                vocab[w] = vocab.get(w, 0) + 1
    for g in ("diomtinius", "dioxmtinius", "mtinius", "dicecmtinius", "dicnius"):
        hits = sorted((w for w in vocab if embedded(w, g)), key=lambda w: -vocab[w])
        print(f"  {g:14s} {len(hits)} of {len(vocab)}: {', '.join(f'{w} ({vocab[w]})' for w in hits) or '-'}")


if __name__ == "__main__":
    main(sys.argv[1])
