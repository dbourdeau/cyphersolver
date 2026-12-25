"""Reproducible statistical and structural analysis of W. H. Conklin's 1925 C.C. cryptogram (catalogue 850).

Runs standalone using only the Python standard library on targets/conklin1925/transcription.txt:
  python analyze_conklin.py

Optionally verifies image-level grid counts, FFT localization of bar.jpg, stem-normalized
quadrant attachment density, and full-sheet similarity when given a directory containing the
three Cipherbrain photographs (not committed to git):
  python analyze_conklin.py --images <path_to_scans>
"""
import argparse
import collections
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent

# Official Stone engraving text of the Declaration of Independence + 56 signers (verbatim baseline).
DOI_TITLE1 = "IN CONGRESS, JULY 4, 1776."
DOI_TITLE2 = "The unanimous Declaration of the thirteen united States of America,"
DOI_BODY = """When in the Course of human events, it becomes necessary for one people to dissolve the political bands which have connected them with another, and to assume among the powers of the earth, the separate and equal station to which the Laws of Nature and of Nature's God entitle them, a decent respect to the opinions of mankind requires that they should declare the causes which impel them to the separation.
We hold these truths to be self-evident, that all men are created equal, that they are endowed by their Creator with certain unalienable Rights, that among these are Life, Liberty and the pursuit of Happiness.--That to secure these rights, Governments are instituted among Men, deriving their just powers from the consent of the governed, --That whenever any Form of Government becomes destructive of these ends, it is the Right of the People to alter or to abolish it, and to institute new Government, laying its foundation on such principles and organizing its powers in such form, as to them shall seem most likely to effect their Safety and Happiness. Prudence, indeed, will dictate that Governments long established should not be changed for light and transient causes; and accordingly all experience hath shewn, that mankind are more disposed to suffer, while evils are sufferable, than to right themselves by abolishing the forms to which they are accustomed. But when a long train of abuses and usurpations, pursuing invariably the same Object evinces a design to reduce them under absolute Despotism, it is their right, it is their duty, to throw off such Government, and to provide new Guards for their future security.--Such has been the patient sufferance of these Colonies; and such is now the necessity which constrains them to alter their former Systems of Government. The history of the present King of Great Britain is a history of repeated injuries and usurpations, all having in direct object the establishment of an absolute Tyranny over these States. To prove this, let Facts be submitted to a candid world.
He has refused his Assent to Laws, the most wholesome and necessary for the public good.
He has forbidden his Governors to pass Laws of immediate and pressing importance, unless suspended in their operation till his Assent should be obtained; and when so suspended, he has utterly neglected to attend to them.
He has refused to pass other Laws for the accommodation of large districts of people, unless those people would relinquish the right of Representation in the Legislature, a right inestimable to them and formidable to tyrants only.
He has called together legislative bodies at places unusual, uncomfortable, and distant from the depository of their public Records, for the sole purpose of fatiguing them into compliance with his measures.
He has dissolved Representative Houses repeatedly, for opposing with manly firmness his invasions on the rights of the people.
He has refused for a long time, after such dissolutions, to cause others to be elected; whereby the Legislative powers, incapable of Annihilation, have returned to the People at large for their exercise; the State remaining in the mean time exposed to all the dangers of invasion from without, and convulsions within.
He has endeavoured to prevent the population of these States; for that purpose obstructing the Laws for Naturalization of Foreigners; refusing to pass others to encourage their migrations hither, and raising the conditions of new Appropriations of Lands.
He has obstructed the Administration of Justice, by refusing his Assent to Laws for establishing Judiciary powers.
He has made Judges dependent on his Will alone, for the tenure of their offices, and the amount and payment of their salaries.
He has erected a multitude of New Offices, and sent hither swarms of Officers to harrass our people, and eat out their substance.
He has kept among us, in times of peace, Standing Armies without the Consent of our legislatures.
He has affected to render the Military independent of and superior to the Civil power.
He has combined with others to subject us to a jurisdiction foreign to our constitution, and unacknowledged by our laws; giving his Assent to their Acts of pretended Legislation:
For Quartering large bodies of armed troops among us:
For protecting them, by a mock Trial, from punishment for any Murders which they should commit on the Inhabitants of these States:
For cutting off our Trade with all parts of the world:
For imposing Taxes on us without our Consent:
For depriving us in many cases, of the benefits of Trial by Jury:
For transporting us beyond Seas to be tried for pretended offences:
For abolishing the free System of English Laws in a neighbouring Province, establishing therein an Arbitrary government, and enlarging its Boundaries so as to render it at once an example and fit instrument for introducing the same absolute rule into these Colonies:
For taking away our Charters, abolishing our most valuable Laws, and altering fundamentally the Forms of our Governments:
For suspending our own Legislatures, and declaring themselves invested with power to legislate for us in all cases whatsoever.
He has abdicated Government here, by declaring us out of his Protection and waging War against us.
He has plundered our seas, ravaged our Coasts, burnt our towns, and destroyed the lives of our people.
He has at this time transporting large Armies of foreign Mercenaries to compleat the works of death, desolation and tyranny, already begun with circumstances of Cruelty & perfidy scarcely paralleled in the most barbarous ages, and totally unworthy the Head of a civilized nation.
He has constrained our fellow Citizens taken Captive on the high Seas to bear Arms against their Country, to become the executioners of their friends and Brethren, or to fall themselves by their Hands.
He has excited domestic insurrections amongst us, and has endeavoured to bring on the inhabitants of our frontiers, the merciless Indian Savages, whose known rule of warfare, is an undistinguished destruction of all ages, sexes and conditions.
In every stage of these Oppressions We have Petitioned for Redress in the most humble terms: Our repeated Petitions have been answered only by repeated injury. A Prince, whose character is thus marked by every act which may define a Tyrant, is unfit to be the ruler of a free people.
Nor have We been wanting in attentions to our Brittish brethren. We have warned them from time to time of attempts by their legislature to extend an unwarrantable jurisdiction over us. We have reminded them of the circumstances of our emigration and settlement here. We have appealed to their native justice and magnanimity, and we have conjured them by the ties of our common kindred to disavow these usurpations, which, would inevitably interrupt our connections and correspondence. They too have been deaf to the voice of justice and of consanguinity. We must, therefore, acquiesce in the necessity, which denounces our Separation, and hold them, as we hold the rest of mankind, Enemies in War, in Peace Friends.
We, therefore, the Representatives of the united States of America, in General Congress, Assembled, appealing to the Supreme Judge of the world for the rectitude of our intentions, do, in the Name, and by Authority of the good People of these Colonies, solemnly publish and declare, That these United Colonies are, and of Right ought to be Free and Independent States; that they are Absolved from all Allegiance to the British Crown, and that all political connection between them and the State of Great Britain, is and ought to be totally dissolved; and that as Free and Independent States, they have full Power to levy War, conclude Peace, contract Alliances, establish Commerce, and to do all other Acts and Things which Independent States may of right do. And for the support of this Declaration, with a firm reliance on the protection of divine Providence, we mutually pledge to each other our Lives, our Fortunes and our sacred Honor."""
DOI_SIGNERS = """Button Gwinnett Lyman Hall Geo Walton
Wm Hooper Joseph Hewes John Penn
Edward Rutledge Thos Heyward Junr Thomas Lynch Junr Arthur Middleton
John Hancock
Samuel Chase Wm Paca Thos Stone Charles Carroll of Carrollton
George Wythe Richard Henry Lee Th Jefferson Benja Harrison Thos Nelson jr Francis Lightfoot Lee Carter Braxton
Robt Morris Benjamin Rush Benja Franklin John Morton Geo Clymer Jas Smith Geo Taylor James Wilson Geo Ross
Caesar Rodney Geo Read Tho M'Kean
Wm Floyd Phil Livingston Frans Lewis Lewis Morris
Richd Stockton Jno Witherspoon Fras Hopkinson John Hart Abra Clark
Josiah Bartlett Wm Whipple Saml Adams John Adams Robt Treat Paine Elbridge Gerry
Step Hopkins William Ellery
Roger Sherman Saml Huntington Wm Williams Oliver Wolcott Matthew Thornton"""


def load_transcription(path: pathlib.Path):
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        label, code = s.split(None, 1)
        quads = code.split(".")
        assert len(quads) == 4, f"Expected 4 quadrants on {label}: {code}"
        entries.append((label, code, quads))
    return entries


def shannon_entropy(counter: collections.Counter) -> float:
    n = sum(counter.values())
    if n == 0:
        return 0.0
    return -sum((c / n) * math.log2(c / n) for c in counter.values())


def repeat_pairs(seq) -> int:
    c = collections.Counter(seq)
    return sum(v * (v - 1) // 2 for v in c.values())


def index_of_coincidence(seq) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    return 2.0 * repeat_pairs(seq) / (n * (n - 1))


def analyze_transcription():
    entries = load_transcription(HERE / "transcription.txt")
    codes = [e[1] for e in entries]
    # Also test stripping '?' uncertainty flags (conservative repeat check)
    codes_no_q = [c.replace("?", "") for c in codes]

    print("=== 1. TRANSCRIPTION SUMMARY (56 HIGH-RES UNCLIPPED C.C. GLYPHS) ===")
    print(f"Total transcribed glyphs:        {len(entries)}")
    print(f"  Title lines (5+5+12):          {sum(1 for l,_,_ in entries if l.startswith('T'))}")
    print(f"  Row 39 HD footer (F02-F11):    {sum(1 for l,_,_ in entries if l.startswith('R39.'))}")
    print(f"  bar.jpg HD rows 1-2 (B01-B02): {sum(1 for l,_,_ in entries if l.startswith('B'))}")
    print(f"Distinct full codes (exact):     {len(set(codes))}/{len(codes)} (repeat pairs={repeat_pairs(codes)}, IC={index_of_coincidence(codes):.5f})")
    print(f"Distinct full codes (? stripped):{len(set(codes_no_q))}/{len(codes_no_q)} (repeat pairs={repeat_pairs(codes_no_q)}, IC={index_of_coincidence(codes_no_q):.5f})")

    quad_names = ["UL", "UR", "LL", "LR"]
    quad_cols = [[e[2][q].replace("?", "") for e in entries] for q in range(4)]
    print("\n=== 2. QUADRANT-LEVEL INVENTORY & ENTROPY (? STRIPPED) ===")
    total_h = 0.0
    for name, col in zip(quad_names, quad_cols):
        c = collections.Counter(col)
        h = shannon_entropy(c)
        total_h += h
        bare = c.get("0", 0)
        top = ", ".join(f"{k}:{v}" for k, v in c.most_common(5))
        print(f"  {name}: distinct={len(c):2d}, bare={bare:2d}/{len(col)}, H={h:.2f} bits | top: {top}")
    print(f"  Sum of marginal quadrant entropies: {total_h:.2f} bits/glyph (upper bound under independence)")

    # Shuffled-quadrant permutation control (10,000 trials): expected repeats if quadrants combine independently
    rng = random.Random(1925)
    sim_repeats = []
    for _ in range(10000):
        shuf = [col[:] for col in quad_cols]
        for col in shuf:
            rng.shuffle(col)
        combos = list(zip(*shuf))
        sim_repeats.append(repeat_pairs(combos))
    p_zero = sum(r == 0 for r in sim_repeats) / len(sim_repeats)
    print(f"  Independent-quadrant permutation control (10,000 trials, N=56): mean repeat pairs={sum(sim_repeats)/len(sim_repeats):.3f}, P(0 repeats)={p_zero:.4f}")

    # Declaration of Independence baseline & matched window controls
    full_no_signers = f"{DOI_TITLE1} {DOI_TITLE2} {DOI_BODY}"
    full_with_signers = f"{full_no_signers} {DOI_SIGNERS}"
    words_ns = re.findall(r"[A-Za-z0-9']+|[&]", full_no_signers)
    words_ws = re.findall(r"[A-Za-z0-9']+|[&]", full_with_signers)
    clean_chars = re.sub(r"\s+", " ", full_with_signers).strip()
    letters_only = re.sub(r"[^A-Za-z]", "", full_with_signers).upper()

    print("\n=== 3. DECLARATION OF INDEPENDENCE BASELINE & MATCHED CONTROLS ===")
    print(f"Declaration words (title+body, no signers): {len(words_ns)} (Conklin footer: '1339 words')")
    print(f"Declaration words (with 56 signers):        {len(words_ws)}")
    print(f"Letters only (with signers):                {len(letters_only)}")
    print(f"All characters incl. spaces/punct:          {len(clean_chars)}")
    cw = collections.Counter(words_ws)
    print(f"Unkeyed word-for-word full text: distinct={len(cw)}/{len(words_ws)}, repeat_pairs={repeat_pairs(words_ws)}, IC={index_of_coincidence(words_ws):.5f}")
    print(f"  Top 6 words: {cw.most_common(6)}")

    for win_n, label in [(24, "24-glyph bar.jpg slice"), (56, "56-glyph transcribed set"), (128, "128-glyph full bar.jpg block")]:
        w_pairs = []
        w_uniq = []
        w_maxf = []
        for i in range(len(words_ws) - win_n + 1):
            w = words_ws[i : i + win_n]
            c = collections.Counter(w)
            w_pairs.append(repeat_pairs(w))
            w_uniq.append(len(c))
            w_maxf.append(c.most_common(1)[0][1])
        zero_frac = sum(p == 0 for p in w_pairs) / len(w_pairs)
        w_pairs_sorted = sorted(w_pairs)
        med = w_pairs_sorted[len(w_pairs_sorted) // 2]
        print(f"  Contiguous {win_n:3d}-word windows ({label}, N={len(w_pairs)} windows):")
        print(f"    unique={min(w_uniq)}..{max(w_uniq)}, repeat_pairs min={min(w_pairs)} med={med} max={max(w_pairs)}, max_freq={min(w_maxf)}..{max(w_maxf)}, windows_with_0_repeats={sum(p==0 for p in w_pairs)}/{len(w_pairs)} ({zero_frac:.4f})")

    # Title Line 3 specific test ("The unanimous Declaration of the thirteen united States of America,")
    t3_words = re.findall(r"[A-Za-z]+", DOI_TITLE2)
    t3_lower = [w.lower() for w in t3_words]
    t3_codes = [c.replace("?", "") for l, c, _ in entries if l.startswith("T3.")]
    print(f"  Title Line 3 check: '{DOI_TITLE2}' -> {len(t3_words)} words (case-insensitive repeats: of x2, the x2 -> {repeat_pairs(t3_lower)} pairs); observed T3 glyphs: {len(set(t3_codes))}/{len(t3_codes)} unique (0 repeats)")

    # Fixed 4-letter and 5-character block controls
    blocks5 = [clean_chars[i : i + 5] for i in range(0, len(clean_chars) - 4, 5)]
    blocks4 = [letters_only[i : i + 4] for i in range(0, len(letters_only) - 3, 4)]
    print(f"  Unkeyed 5-char blocks (all chars): total={len(blocks5)}, unique={len(set(blocks5))}, repeat_pairs={repeat_pairs(blocks5)}, top3={collections.Counter(blocks5).most_common(3)}")
    print(f"  Unkeyed 4-letter blocks (A-Z):     total={len(blocks4)}, unique={len(set(blocks4))}, repeat_pairs={repeat_pairs(blocks4)}, top3={collections.Counter(blocks4).most_common(3)}")


def analyze_images(img_dir: pathlib.Path):
    import numpy as np
    from PIL import Image
    from scipy import ndimage, signal

    full_path = img_dir / "Declaration-of-Independence-encrypted.jpg"
    bar_path = img_dir / "Declaration-of-Independence-encrypted-bar.jpg"
    if not full_path.exists() or not bar_path.exists():
        print(f"Missing expected scans in {img_dir}", file=sys.stderr)
        sys.exit(1)

    print("\n=== 4. IMAGE-LEVEL VERIFICATION (OPTIONAL --images MODE) ===")
    # A. High-res bar.jpg segmentation, vertical attachment profile, and stem-masked repeat test
    bar = np.array(Image.open(bar_path).convert("L"))
    blur = ndimage.uniform_filter(bar.astype(float), size=35)
    ink = (blur - bar) > 25
    labeled, _ = ndimage.label(ink)
    objs = ndimage.find_objects(labeled)

    stack, left_p, right_p = [], [], []
    for i, sl in enumerate(objs):
        if sl is None:
            continue
        ys, xs = sl
        if ys.start <= 2 or ys.stop >= bar.shape[0] - 2 or xs.start <= 2 or xs.stop >= bar.shape[1] - 2:
            continue
        h, w = ys.stop - ys.start, xs.stop - xs.start
        if h < 24 or h > 48 or w < 6 or w > 35:
            continue
        comp = (labeled[ys, xs] == (i + 1)).astype(float)
        stem_x = int(np.argmax(comp.sum(axis=0)))
        if comp[:, max(0, stem_x - 1) : min(w, stem_x + 2)].max(axis=1).mean() < 0.65:
            continue
        canvas = np.zeros((h, 25), dtype=float)
        for x in range(w):
            dx = x - stem_x + 12
            if 0 <= dx < 25:
                canvas[:, dx] = comp[:, x]
        win_rs = np.array(Image.fromarray((canvas * 255).astype(np.uint8)).resize((25, 40), Image.BILINEAR), dtype=float) / 255.0
        stack.append(win_rs)
        left_p.append(win_rs[:, 5:11].mean(axis=1))
        right_p.append(win_rs[:, 14:20].mean(axis=1))

    stack = np.array(stack)
    L = np.mean(left_p, axis=0)
    R = np.mean(right_p, axis=0)
    P = stack.copy()
    P[:, :, 10:15] = 0
    Pf = P.reshape(len(P), -1)
    Pn = Pf / (np.linalg.norm(Pf, axis=1, keepdims=True) + 1e-6)
    S = Pn @ Pn.T
    np.fill_diagonal(S, 0.0)
    print(f"bar.jpg cleanly segmented interior glyphs: {len(stack)}")
    print(f"  Left-side density:  top(02-05)={L[2:6].mean():.3f}, mid(18-21)={L[18:22].mean():.3f}, bot(34-37)={L[34:38].mean():.3f} (mid-left gap ratio={max(L[2:6].mean(), L[34:38].mean())/L[18:22].mean():.1f}x)")
    print(f"  Right-side density: top(02-05)={R[2:6].mean():.3f}, mid(18-21)={R[18:22].mean():.3f}, bot(34-37)={R[34:38].mean():.3f}")
    print(f"  Stem-masked cosine across {len(P)*(len(P)-1)//2} pairs: max={S.max():.3f}, pairs>=0.80: {int((S>=0.80).sum()//2)}")

    # B. Full-sheet row-by-row exact stem count
    full = np.array(Image.open(full_path).convert("L"))
    f_ink = (ndimage.uniform_filter(full.astype(float), size=35) - full) > 25

    def track_rows(x0, x1, y_start, n_rows):
        ys, y = [], float(y_start)
        for _ in range(n_rows):
            w = f_ink[int(y) - 8 : int(y) + 9, x0:x1].mean(axis=1)
            y += int(np.argmax(w)) - 8
            ys.append(y)
            y += 29.5
        return ys

    yl = track_rows(25, 220, 236, 40)
    yr = track_rows(760, 965, 241, 39)
    yr.append(yr[-1] + 29.5)
    counts = []
    for r in range(40):
        x_max = 325 if r == 39 else 975
        strip = np.zeros((26, x_max - 15), dtype=float)
        for x in range(15, x_max):
            u = (x - 30.0) / (960.0 - 30.0)
            yc = int(round(yl[r] * (1 - u) + yr[r] * u))
            strip[:, x - 15] = f_ink[max(0, yc - 13) : min(full.shape[0], yc + 13), x]
        proj = np.convolve(strip.sum(axis=0), [0.25, 0.5, 0.25], mode="same")
        pks, _ = signal.find_peaks(proj, distance=15, height=6.5)
        counts.append(len(pks))
    print(f"Full-sheet grid count: rows 1-39={counts[:39]} (all 41? {all(c==41 for c in counts[:39])}), row 40={counts[39]}, body_sum={sum(counts)}, + 22 title = {sum(counts)+22}")


def main():
    ap = argparse.ArgumentParser(description="Statistical and structural analysis of Conklin 1925 (cat. 850).")
    ap.add_argument("--images", type=pathlib.Path, default=None, help="Optional directory containing local Cipherbrain JPG scans.")
    args = ap.parse_args()
    analyze_transcription()
    if args.images is not None:
        analyze_images(args.images)


if __name__ == "__main__":
    main()
