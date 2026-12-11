"""Scores two independent blind readings of HHStA RK Maximiliana 42-1-9-3 (fol. 452) against the
clear-text slip fol. 451, lines 7-12, which neither blind run was shown.

Blind run 1: 07.12.2026, prompt ../../2026-12-07_oesterreich-ki-projekte/2-chiffre-maximilian/blind/prompt.txt
Blind run 2: 07.12.2026, same prompt and images, fresh session, frozen in ../blindtest2/FREEZE.sha256

Scoring (identical to run 1's original script code/01_blindvergleich.py of the earlier folder):
lower case, u=v, abbreviations Ces. M.ta / S. M.ta as single tokens, unsolved code words kept as
{word}; words matched in order with difflib.SequenceMatcher (no junk heuristic).
Three counts are reported:
  exact      = identical word in the aligned position
  spelling   = aligned word that differs only by a spelling variant of the period
               (ch/c, h, single/double consonant, final vowel lost at a torn edge, a la/ala, aiuto/adiuto)
  codeword   = slip word whose cipher equivalent is a cover word not attested in lines 1-6
Usage: python3 -I 02_blindvergleich_zwei_laeufe.py
"""
import difflib
import re

SLIP_7_12 = """sapendo che et noi et il stato siamo et sempre saremo
dispositione et mi pare gli offeriati qualche adiuto d
in termini honesti per dare ala Ces. M.ta in loco de
gli daria il Duca de Ferrara Per hauere Modena e
da S. M.ta et questa pratica stringetela molto et aduisati
subito"""

BLIND_1 = """sapendo ch et noi et {nc} stato siamo et sempre sarem
a sua dispositione {nequaq} et ni pare gli offeriati
qualche aiuto de {cesar} {prin} {mag} term
honesti per dare a la Ces. M.ta {abonde} in locho
li gli daria {nc} {multum} {Gayfas} hauere Modena gio {petrus} {pastor} et questa praticha stringe
tela molto et auisatene su"""

# Blind run 2, file ../blindtest2/lesung_z8-15.txt, text after the known part (from "sapendo"),
# unknown signs [?] removed, line-end splits kept as in the file.
BLIND_2 = """sapendo che
et noi et {nc} stato siamo et sempre sare
a sua dispositione {nequaq} et ni pare gli o
riati qualche aiuto de {cesar} {prin} {mag} te
honesti per dare alla Ces. M.ta {abonde} in loch
lli gli daria {nc} {multum} {bayfas} hauere Modena
Regio {petrus} {pastor} et questa praticha stringe
tela molto et auisatene su"""


def toks(s):
    s = s.lower().replace("v", "u")
    s = re.sub(r"ces\. m\.ta", "CESMTA", s)
    s = re.sub(r"s\. m\.ta", "SMTA", s)
    return re.findall(r"\{?[a-zA-Z]+\}?", s)


def norm(w):
    w = w.replace("ch", "c").replace("h", "")
    w = re.sub(r"(.)\1", r"\1", w)
    return w


def score(name, blind):
    z, b = toks(SLIP_7_12), toks(blind)
    sm = difflib.SequenceMatcher(a=z, b=b, autojunk=False)
    exact = sum(bl.size for bl in sm.get_matching_blocks())
    print(f"== {name}: slip words {len(z)}, blind words {len(b)}, "
          f"unsolved code words {sum(t.startswith('{') for t in b)}")
    print(f"   exact words in order: {exact}/{len(z)}")
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            print("   ", op, z[i1:i2], "<->", b[j1:j2])
    return exact, len(z)


# Classification of the 50 slip words of lines 7-12 for blind run 2 (decided by the owner after
# reading run 2 against the images and the edition, tokens.tsv). Every slip word gets one class.
# exact       read exactly as on the slip
# spelling    read in full, differs only in spelling or word division (aiuto/adiuto, de/d', alla/ala,
#             praticha/pratica, stringe|tela, auisatene/aduisati[..])
# codeword    the cipher has a cover word that does not occur in the known part (lines 1-6 of the slip)
# damage      the cipher word is partly or wholly lost at the torn edge or in the stain; the run read
#             what survives (sare[mo], o[ffe]riati, te[rmini], su[bito]) or nothing (de, e)
# onesign     one sign misread: loch[o] for loco (q instead of qo)
# textdiff    the cipher itself differs from the slip: ni pare / mi pare (cipher n-i twice)
CLASSES_RUN2 = (
    ["exact"] * 27
    + ["codeword"] * 9      # il, il, in (prin), Duca de Ferrara (3 words), per, da, S. M.ta
    + ["spelling"] * 6      # adiuto, d, ala, pratica, stringetela, aduisati[..] (cipher: auisatene)
    + ["damage"] * 6        # saremo, offeriati, termini, de, e, subito
    + ["onesign"] * 1       # loco
    + ["textdiff"] * 1      # mi
)


if __name__ == "__main__":
    r1 = score("blind run 1", BLIND_1)
    r2 = score("blind run 2", BLIND_2)
    # agreement between the two blind runs on the text after the known part
    b1, b2 = toks(BLIND_1), toks(BLIND_2)
    sm = difflib.SequenceMatcher(a=b1, b=b2, autojunk=False)
    same = sum(bl.size for bl in sm.get_matching_blocks())
    print(f"== run 1 vs run 2: {same} identical words in order (run 1 has {len(b1)}, run 2 has {len(b2)})")
    codes1 = sorted(t for t in b1 if t.startswith("{"))
    codes2 = sorted(t for t in b2 if t.startswith("{"))
    print("   unsolved code words run 1:", codes1)
    print("   unsolved code words run 2:", codes2)
    from collections import Counter
    c = Counter(CLASSES_RUN2)
    assert sum(c.values()) == 50, sum(c.values())
    assert c["exact"] == r2[0], (c["exact"], r2[0])
    print("== run 2, every slip word classified:", dict(c))
    spelled = c["exact"] + c["spelling"] + c["onesign"] + c["textdiff"]
    right = c["exact"] + c["spelling"] + c["textdiff"]
    print(f"   slip words spelled in legible letter signs: {spelled}; read correctly (exact, spelling "
          f"variant, or ni where the earlier slip transcription has mi): {right} ({right / spelled:.1%})")
    print(f"   exact against the slip as read in this edition (ni in l. 8): {c['exact'] + c['textdiff']}/50")
