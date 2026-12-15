"""BENCHMARK.md part 3, edge overlap: how well do the model render's edges line up with the reference's?

usage: python -I tools/likeness_score.py        (after node tools/likeness_shots.mjs)

Both images are brought to the model render's size and turned into edge maps (Canny on a blurred grey image). An edge pixel
counts as matched when the other image has an edge within TOL of the image width. The score is the F-measure of the two
directions (precision: model edges near reference edges; recall: reference edges near model edges). Sky, people and other
clutter add unmatched edges, and the cameras are matched by eye, so this is a coarse number; the reviewer's scores in
likeness/pairs/review.json carry the judgement. Writes likeness/pairs/score.json.
"""
import json
import cv2
import numpy as np

TOL = 0.02


def edges(im):
    g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (5, 5), 1.4)
    t, _ = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)      # Otsu: works for line plates (mostly white) and photographs alike
    return cv2.Canny(g, int(.5 * t), int(t)) > 0


def main():
    V = json.load(open('tools/likeness_views.json'))['views']
    out = []
    for v in V:
        m = cv2.imread(f"likeness/pairs/{v['id']}_model.png"); r = cv2.imread(f"likeness/pairs/{v['id']}_ref.png")
        r = cv2.resize(r, (m.shape[1], m.shape[0]), interpolation=cv2.INTER_AREA)
        em, er = edges(m), edges(r)
        k = max(1, int(TOL * m.shape[1])); ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))
        dm, dr = cv2.dilate(em.astype(np.uint8), ker) > 0, cv2.dilate(er.astype(np.uint8), ker) > 0
        p = (em & dr).sum() / max(1, em.sum()); rc = (er & dm).sum() / max(1, er.sum()); f = 2 * p * rc / max(1e-9, p + rc)
        out.append(dict(id=v['id'], precision=round(float(p), 3), recall=round(float(rc), 3), f=round(float(f), 3)))
        print(f"{v['id']:<20} edge F {f:.2f}  (precision {p:.2f}, recall {rc:.2f})")
    print(f"mean edge F {np.mean([o['f'] for o in out]):.2f}; views at or above 0.6: {sum(o['f'] >= .6 for o in out)}/{len(out)}")
    json.dump(out, open('likeness/pairs/score.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
