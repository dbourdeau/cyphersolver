"""Build side-by-side likeness images: model screenshot (likeness/model_*.png) | matching Coste plate crop. usage: python tools/compare.py"""
import cv2, numpy as np, os
H = 800
def fit(im, h=H):
    return cv2.resize(im, (int(im.shape[1] * h / im.shape[0]), h), interpolation=cv2.INTER_AREA)
def label(im, text):
    out = im.copy(); cv2.rectangle(out, (0, 0), (out.shape[1], 34), (255, 255, 255), -1)
    cv2.putText(out, text, (10, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (20, 20, 20), 2, cv2.LINE_AA); return out
def pair(model, coste, name, left, right, mirror=False):
    m = cv2.imread(f'likeness/{model}.png'); c = cv2.imread(coste)
    if m is None or c is None: print('missing', model, coste); return
    x0, y0, x1, y1 = right; c = c[y0:y1, x0:x1]
    if mirror: c = c[:, ::-1]
    a, b = label(fit(m), left), label(fit(c), right_label[name])
    cv2.imwrite(f'likeness/compare_{name}.png', np.hstack([a, np.full((H, 8, 3), 90, np.uint8), b])); print('wrote compare_' + name)
right_label = {'portal': 'Coste Plate XXIV, main portal (1818-26)', 'section': 'Coste Plate XXI, long section (mirrored left-right)',
               'tomb': 'Coste Plate XXII, tomb chamber, east (qibla) wall'}
pair('model_portal_front', 'source/coste_XXIV_portal_elevation_62642.jpg', 'portal', 'model', (262, 340, 1808, 2540))
pair('model_section', 'source/coste_XXI_plan_and_section_62648.jpg', 'section', 'model, cutaway', (206, 193, 1832, 1210), mirror=True)
pair('model_tomb_east_wall', 'source/coste_XXII_tomb_chamber_section_62644.jpg', 'tomb', 'model', (208, 260, 1860, 2690))
