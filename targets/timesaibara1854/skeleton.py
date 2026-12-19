"""Consonant-skeleton check of the readings of Clay 1881 Nos. 553, 557 and 560 (The Times, Nov-Dec 1854,
AIBARA; issue #1404, Anton Zaytsev; 14 Dec 2026 visual-verification update, William L. L. Williams V with
Google Gemini and Claude).   python skeleton.py > skeleton.out

Claim: no substitution; the English is written with most vowels dropped and the word breaks moved. Test: take the
cipher letters of each advertisement without the heading, drop a e i o u in both the cipher and the reading (all
unmarked words read, [?...] holes left out), and measure how much of the two consonant strings agree (difflib ratio).
Chance: the same for each reading against the other advertisements' ciphers and against the cipher letters shuffled 200 times."""
import difflib, random, re, pathlib
CIPHER = {}
cur = None
for line in pathlib.Path(__file__).with_name('clay1881_ads.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('# No.'): cur = int(re.match(r'# No. (\d+)', line).group(1)); continue
    if cur and line.strip(): CIPHER[cur] = line.split('--', 1)[1] if '--' in line else line
READING = {
 553: "They tell me you are changed or changing, can't be true? I live but for you, wretched and ill? I am and expect to be. I implore you to send under cover to my neighbours a line to assure me I may yet hope. What spell has made you so fearful, or so unlike yourself? My only treasure, my life depends on your compliance.",
 557: "They tell you wrong. I am not changed, but have made every effort to know where you are; you are more to me than ever! I did hope and have every confidence in your constancy. of my heart, fear not! Love for me and such devotion must have its reward.",
 560: "Two words puzzle me. Can it be a trick of that base fellow, and not your own doing in today's paper? If genuine, rest assured I live for you only, and hope and faith in time sustain me in my present loneliness. But dearest darling treasure, surely honour is not involved in sending me one line directed in your dearly loved hand. If thus you reply, put one word in; none but yourself need know.",
}
def skel(s): return re.sub(r'[aeiou]', '', re.sub(r'[^a-z]', '', s.lower()))
def ratio(a, b): return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
random.seed(20)
for n in (553, 557, 560):
    c, r = skel(CIPHER[n]), skel(READING[n])
    others = [ratio(c, skel(READING[m])) for m in READING if m != n]
    sh = []
    for _ in range(200):
        x = list(c); random.shuffle(x); sh.append(ratio(''.join(x), r))
    print(f"No. {n}: cipher consonants {len(c)}, reading consonants {len(r)}, ratio {ratio(c, r):.3f}; other readings {max(others):.3f}; best of 200 shuffles {max(sh):.3f}")
