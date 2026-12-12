"""Compare two local candidates for vous before en in Matignon f. 24r."""
from pathlib import Path
import sys

from check_roy import HERE, KV, lines, load_key


def contexts():
    # Read the first-pass labels without the transcriber's trailing comments.
    raw = (HERE / "test_D/f24_pass1.txt").read_text(encoding="utf8")
    first = {r[:3]: r.split("#")[0].split()[1:] for r in raw.splitlines() if r.startswith("L")}
    filed = lines(HERE / "transcription.txt", "L")
    later = lines(KV / "transcription.txt", "f24_L")
    key, _ = load_key(KV / "key.tsv")
    sites = [(line, i+1) for line, row in first.items() for i, s in enumerate(row) if s == "Sz"]
    print("pass 1 Sz", sites)
    print("before e", [(line, i) for line, i in sites if first[line][i:i+1] == ["e"]])
    # Look at every key-derived en in the later stream. Require one sign per letter.
    starts = []
    for line, row in later.items():
        for i in range(len(row)-2):
            if [key.get(t) for t in row[i+1:i+3]] == ["e", "n"]:
                starts.append((line, i+1, row[i]))
    print("preceding en", starts)
    for line, start in [("L05", 32), ("L08", 4)]:
        print(line, start, "Dudout", filed[line][start-1:start+2])
        row = later[line]
        print("Kvant", row[start-1:start+2])
        # Apply one local expansion. Preserve the later transcription's c in userec.
        a, b = (30, 36) if line == "L05" else (1, 12)
        print("trial", " ".join("uous" if i == start else key.get(row[i-1], "?")
                                for i in range(a, b+1)))


def compare(folder):
    import cv2 as cv
    import numpy as np

    a = cv.imread(str(folder / "mat.jpg"), 0)
    clear = cv.imread(str(folder / "plain.jpg"), 0)
    assert a.shape == (1400, 2100) and clear.shape == (905, 1714)
    sites = [(1456, 702), (537, 887), (1476, 581), (1735, 700),
             (1215, 894), (445, 1019), (880, 769)]
    crops = [a[y-52:y+52, x-45:x+45] for x, y in sites]
    sheet = np.vstack((np.hstack(crops), clear[384:495, 100:730], clear[571:682, 100:730]))
    cv.imwrite(str(folder / "vous.png"), sheet)
    for threshold in (90, 95, 100, 110, 115):
        _, labels, stats, centers = cv.connectedComponentsWithStats(
            np.uint8(255-a > threshold))
        candidates = np.flatnonzero(stats[:, cv.CC_STAT_AREA] > 125)
        candidates = candidates[candidates != 0]
        values = []
        chosen = []
        for center in sites:
            i = candidates[np.linalg.norm(centers[candidates]-center, axis=1).argmin()]
            chosen.append(i)
            x, y, w, h, _ = stats[i]
            r, c = np.where(labels[y:y+h, x:x+w] == i)
            values.append(f"{w}x{h} {c[r >= .8*h].mean()/w:.3f}")
        print(threshold, *values)
        if threshold == 95:
            ids, shapes = [], []
            for j, (x, y, w, h, area) in enumerate(stats):
                if not (355 < x < 1850 and 375 < y < 1210 and
                        15 < h < 100 and 6 < w < 100 and area > 60):
                    continue
                patch = np.uint8(labels[y:y+h, x:x+w] == j) * 255
                resized = cv.resize(patch, (40, 60))
                v = cv.GaussianBlur(resized, (7, 7), 1.7).astype("float32").ravel()
                v -= v.mean()
                ids.append(j)
                shapes.append(v / np.linalg.norm(v))
            matrix = np.stack(shapes)
            for src, dst in (chosen[:2], chosen[1::-1]):
                scores = matrix @ matrix[ids.index(src)]
                scores[ids.index(src)] = -np.inf
                rank = 1 + np.count_nonzero(scores > scores[ids.index(dst)])
                print("rank", rank, "among", len(ids)-1, "other components")


if __name__ == "__main__":
    contexts()
    if len(sys.argv) == 2:
        compare(Path(sys.argv[1]))
