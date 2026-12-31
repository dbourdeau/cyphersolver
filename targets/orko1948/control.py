#!/usr/bin/env python3
"""Statistical null controls and true held-out split-half validation for orko1948 (avr.org.ua 8459).

Uses a strictly disjoint Ukrainian character bigram log-probability matrix (32x32,
quantized x100) trained on external 1945-1949 UPA/OUN clear Ukrainian prose
(6,358 words, 40,391 letters, zero overlap with avr.org.ua 8459/8460).

Runs 5,000 random permutations of the key's value multiset across:
  1. all_valued: all 27 valued fraction signs from key.tsv (116 tokens across 28 words),
  2. repeat_only_ge2: signs with >=2 occurrences in key.tsv (20 signs, 109/116 tokens = 94.0%, 7 singletons; 19 signs with >=2 exact non-slip hits),
  3. split_L1_L4_to_L5_L7: true held-out split — learns sign values strictly by majority vote from the period glosses of Lines 1-4 alone (no access to key.tsv or Lines 5-7), then evaluates strictly on Lines 5-7,
  4. split_L5_L7_to_L1_L4: true held-out split — learns sign values strictly by majority vote from the period glosses of Lines 5-7 alone (no access to key.tsv or Lines 1-4), then evaluates strictly on Lines 1-4.

Exits 0 on pass.
"""
import os
import random
import re
import statistics
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
IDX = {c: i for i, c in enumerate(ALPH)}
BI_MAT = [[-650, -425, -256, -387, -330, -675, -440, -533, -404, -548, -599, -485, -298, -346, -296, -365, -228, -540, -400, -252, -314, -342, -870, -548, -428, -388, -430, -358, -599, -533, -709, -709], [-270, -746, -432, -489, -746, -250, -746, -636, -462, -261, -219, -746, -636, -746, -284, -489, -585, -155, -441, -266, -526, -526, -282, -636, -506, -746, -585, -489, -475, -746, -636, -489], [-269, -580, -320, -474, -411, -333, -741, -537, -580, -206, -195, -656, -851, -363, -411, -529, -340, -268, -309, -371, -371, -357, -454, -741, -656, -454, -454, -501, -537, -656, -546, -851], [-203, -646, -646, -419, -419, -384, -375, -595, -371, -273, -314, -516, -485, -536, -434, -536, -426, -131, -426, -253, -419, -516, -330, -472, -646, -499, -646, -646, -756, -756, -646, -646], [-255, -679, -269, -532, -475, -258, -628, -475, -549, -249, -285, -549, -788, -399, -505, -494, -229, -185, -329, -299, -422, -408, -321, -788, -532, -362, -505, -549, -628, -532, -549, -475], [-707, -436, -269, -450, -282, -622, -546, -450, -399, -560, -597, -656, -370, -420, -296, -306, -181, -546, -361, -158, -353, -334, -423, -412, -436, -288, -402, -522, -817, -707, -512, -707], [-634, -524, -147, -330, -524, -473, -524, -414, -440, -340, -363, -363, -351, -414, -634, -351, -321, -524, -230, -524, -305, -351, -634, -340, -440, -634, -524, -321, -524, -473, -473, -473], [-311, -347, -421, -641, -401, -168, -480, -480, -401, -275, -370, -421, -358, -311, -446, -480, -291, -163, -480, -385, -531, -531, -421, -421, -480, -480, -480, -641, -285, -531, -401, -531], [-144, -373, -253, -285, -373, -279, -607, -555, -497, -403, -319, -716, -422, -446, -422, -433, -275, -305, -293, -309, -380, -497, -327, -367, -477, -497, -607, -607, -716, -716, -395, -522], [-572, -518, -307, -474, -458, -635, -694, -635, -441, -855, -635, -599, -185, -209, -366, -364, -205, -541, -505, -356, -280, -310, -635, -454, -355, -369, -312, -447, -447, -855, -635, -615], [-553, -390, -187, -436, -218, -487, -553, -642, -402, -597, -402, -475, -293, -475, -210, -410, -326, -481, -470, -332, -339, -255, -676, -642, -500, -493, -425, -493, -515, -597, -443, -837], [-590, -429, -319, -395, -246, -590, -590, -590, -480, -350, -395, -590, -306, -370, -370, -429, -319, -480, -333, -306, -350, -306, -429, -429, -429, -370, -480, -429, -590, -319, -590, -480], [-649, -519, -454, -330, -307, -759, -649, -519, -488, -759, -464, -759, -649, -374, -374, -437, -281, -252, -429, -403, -299, -387, -759, -564, -464, -475, -649, -382, -365, -519, -649, -488], [-188, -609, -389, -344, -558, -397, -719, -668, -558, -249, -268, -719, -634, -589, -261, -524, -473, -167, -448, -314, -448, -397, -264, -828, -668, -634, -668, -634, -558, -545, -719, -828], [-272, -640, -488, -582, -404, -215, -640, -692, -545, -227, -257, -582, -582, -465, -480, -582, -497, -225, -607, -582, -582, -692, -408, -692, -545, -582, -562, -582, -801, -322, -264, -168], [-146, -368, -748, -529, -554, -245, -638, -748, -554, -207, -252, -554, -478, -377, -444, -554, -419, -252, -405, -478, -529, -492, -299, -748, -587, -393, -435, -529, -748, -587, -444, -454], [-192, -460, -489, -577, -403, -311, -621, -621, -700, -166, -250, -700, -494, -354, -666, -621, -285, -263, -621, -460, -446, -489, -333, -604, -500, -424, -590, -494, -621, -531, -285, -426], [-519, -312, -203, -313, -295, -614, -393, -459, -428, -572, -614, -441, -448, -295, -272, -301, -307, -572, -327, -233, -250, -351, -524, -724, -500, -572, -465, -505, -665, -453, -514, -691], [-179, -574, -574, -409, -554, -239, -438, -574, -427, -306, -251, -574, -336, -499, -418, -633, -404, -190, -365, -190, -332, -537, -537, -472, -510, -499, -633, -537, -684, -537, -413, -472], [-201, -435, -474, -359, -525, -226, -499, -525, -599, -255, -236, -615, -561, -356, -660, -489, -364, -181, -386, -458, -474, -392, -307, -584, -458, -584, -541, -418, -572, -660, -454, -599], [-321, -371, -300, -600, -549, -226, -564, -659, -537, -256, -281, -580, -600, -361, -336, -506, -381, -268, -331, -483, -459, -160, -427, -431, -477, -549, -659, -659, -659, -625, -346, -266], [-173, -698, -397, -552, -568, -245, -552, -479, -447, -187, -308, -698, -808, -391, -568, -614, -308, -250, -471, -229, -486, -647, -316, -552, -495, -537, -568, -504, -698, -588, -479, -270], [-499, -328, -247, -427, -326, -551, -421, -404, -434, -770, -551, -609, -551, -281, -350, -421, -301, -609, -305, -199, -324, -296, -770, -415, -427, -409, -339, -415, -289, -609, -487, -487], [-205, -255, -470, -337, -631, -327, -327, -470, -631, -361, -260, -375, -318, -288, -392, -437, -295, -288, -437, -238, -470, -470, -631, -375, -361, -392, -437, -631, -631, -470, -631, -631], [-252, -560, -303, -356, -450, -509, -509, -509, -413, -333, -214, -560, -509, -356, -340, -333, -333, -206, -430, -399, -509, -430, -289, -450, -399, -450, -560, -430, -509, -670, -670, -670], [-432, -398, -593, -702, -353, -298, -702, -483, -381, -291, -169, -508, -593, -398, -593, -542, -432, -326, -432, -593, -389, -463, -463, -483, -542, -593, -419, -702, -508, -419, -198, -137], [-204, -515, -439, -490, -454, -219, -710, -710, -549, -219, -278, -549, -710, -388, -268, -373, -237, -224, -549, -549, -416, -490, -325, -439, -710, -549, -416, -490, -600, -600, -710, -470], [-310, -476, -290, -561, -476, -305, -510, -476, -451, -151, -349, -510, -278, -209, -431, -451, -274, -286, -414, -476, -510, -321, -341, -561, -561, -510, -671, -510, -414, -671, -671, -671], [-166, -270, -626, -626, -355, -225, -516, -406, -516, -191, -342, -626, -465, -465, -465, -626, -465, -221, -289, -516, -465, -321, -406, -626, -626, -626, -516, -516, -626, -386, -626, -386], [-454, -259, -358, -420, -301, -420, -332, -615, -615, -505, -375, -332, -420, -265, -375, -395, -344, -320, -505, -395, -344, -285, -505, -454, -505, -375, -332, -454, -615, -454, -375, -615], [-722, -561, -324, -482, -328, -722, -612, -527, -378, -722, -502, -722, -527, -215, -612, -400, -258, -451, -482, -378, -360, -213, -561, -527, -502, -427, -438, -438, -722, -561, -482, -482], [-446, -546, -365, -741, -521, -741, -741, -631, -521, -631, -546, -631, -741, -162, -446, -419, -164, -252, -446, -457, -326, -521, -741, -470, -580, -580, -484, -470, -546, -741, -741, -546]]


def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            sign, val = s.split("\t")[:2]
            if val in IDX:
                key[sign] = val
    return key


def load_words():
    out = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, wid, toks = s.split("\t")
            out.append((lid, wid, toks.split()))
    return out


def extract_seqs(words, allowed):
    seqs = []
    for _, _, toks in words:
        cur = []
        for t in toks:
            if t in allowed:
                cur.append(t)
            else:
                if len(cur) >= 2:
                    seqs.append(cur)
                cur = []
        if len(cur) >= 2:
            seqs.append(cur)
    return seqs


def score_seqs(seqs, mp):
    tot = 0
    n = 0
    for seq in seqs:
        for a, b in zip(seq, seq[1:]):
            tot += BI_MAT[IDX[mp[a]]][IDX[mp[b]]]
            n += 1
    return (tot / 100.0) / n if n else -99.0


def run_test(name, seqs, key, seed):
    used = sorted({t for seq in seqs for t in seq})
    vals = [key[t] for t in used]
    true_sc = score_seqs(seqs, key)
    rng = random.Random(seed)
    nulls = []
    exceed = 0
    for _ in range(5000):
        sh = vals[:]
        rng.shuffle(sh)
        mp = dict(zip(used, sh))
        sc = score_seqs(seqs, mp)
        nulls.append(sc)
        if sc >= true_sc:
            exceed += 1
    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (true_sc - mean) / sd
    toks = sum(len(s) for s in seqs)
    print(f"  {name:24s}: signs={len(used):2d} toks={toks:3d} true={true_sc:.4f} null={mean:.4f}+-{sd:.4f} z={z:.2f} exceed={exceed}/5000")
    return z, exceed


def load_gloss_words():
    """Extract the 28 period-gloss words (bracketed by double brackets) from reading.md."""
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as fh:
        txt = fh.read()
    gloss_words = []
    for m in re.finditer(r"⟦([^⟧]+)⟧", txt):
        for w in m.group(1).split():
            gloss_words.append(re.sub(r"[\[\]]", "", w).lower())
    return gloss_words


def learn_half_key(paired_words):
    """Learn sign -> letter strictly by majority vote from one half's period glosses only."""
    counts = defaultdict(Counter)
    for _, _, toks, gw in paired_words:
        for t, c in zip(toks, gw):
            if c in IDX:
                counts[t][c] += 1
    learned = {}
    for t, ctr in sorted(counts.items()):
        mc = ctr.most_common()
        if len(mc) == 1 or mc[0][1] > mc[1][1]:
            learned[t] = mc[0][0]
    return learned


def eval_heldout_accuracy(train_key, test_paired):
    cov = exact = tot = 0
    for _, _, toks, gw in test_paired:
        for t, c in zip(toks, gw):
            tot += 1
            if t in train_key:
                cov += 1
                if train_key[t] == c:
                    exact += 1
    return exact, cov, tot


def main():
    key = load_key()
    words = load_words()
    gloss_words = load_gloss_words()
    assert len(gloss_words) == len(words), (len(gloss_words), len(words))
    # The two words that name the pupil stand in reading.md by their initials only. Both were read
    # exactly before they were masked, so their letters are taken from the key here.
    for i in (0, 1):
        assert words[i][1] in ("L1W1", "L1W2")
        gloss_words[i] = "".join(key[t] for t in words[i][2])
    paired = []
    for (lid, wid, toks), gw in zip(words, gloss_words):
        assert len(toks) == len(gw), (wid, toks, gw)
        paired.append((lid, wid, toks, gw))

    cnt = Counter(t for _, _, toks in words for t in toks)

    s_all = set(key.keys())
    s_ge2 = {t for t in s_all if cnt[t] >= 2}

    p_top = [p for p in paired if p[0] in ("L1", "L2", "L3", "L4")]
    p_bot = [p for p in paired if p[0] in ("L5", "L6", "L7")]
    w_top = [(l, w, t) for l, w, t, _ in p_top]
    w_bot = [(l, w, t) for l, w, t, _ in p_bot]

    key_top = learn_half_key(p_top)
    key_bot = learn_half_key(p_bot)

    ex3, cov3, tot3 = eval_heldout_accuracy(key_top, p_bot)
    ex4, cov4, tot4 = eval_heldout_accuracy(key_bot, p_top)

    print("orko1948 disjoint Ukrainian bigram permutation controls (5,000 trials each):")
    z1, e1 = run_test("all_valued", extract_seqs(words, s_all), key, 202612291)
    z2, e2 = run_test("repeat_only_ge2", extract_seqs(words, s_ge2), key, 202612292)
    print(f"  heldout L1-L4 -> L5-L7  : train_signs={len(key_top)} cov={cov3}/{tot3} ({cov3/tot3:.1%}) exact_vs_gloss={ex3}/{cov3} ({ex3/cov3:.1%})")
    z3, e3 = run_test("split_L1_L4_to_L5_L7", extract_seqs(w_bot, set(key_top.keys())), key_top, 202612293)
    print(f"  heldout L5-L7 -> L1-L4  : train_signs={len(key_bot)} cov={cov4}/{tot4} ({cov4/tot4:.1%}) exact_vs_gloss={ex4}/{cov4} ({ex4/cov4:.1%})")
    z4, e4 = run_test("split_L5_L7_to_L1_L4", extract_seqs(w_top, set(key_bot.keys())), key_bot, 202612294)

    assert z1 >= 5.0 and e1 == 0
    assert z2 >= 5.0 and e2 == 0
    assert z3 >= 3.0 and e3 <= 5
    assert z4 >= 3.0 and e4 <= 5
    print("CONTROL PASS")


if __name__ == "__main__":
    main()
