"""Frozen shape tokeniser for the LJS 51 correspondent test (Brice Dudout, 29 Nov 2026).

A shape description of keys_eye/<chain>.json is mapped to ONE coarse token, using the description text only
(never the key). Steps: (1) drop the '[mnemonic ...]' tag (its initials can echo the plaintext letter);
(2) if an Arabic-Indic digit glyph occurs, token = 'A<digit>' (first one);
(3) otherwise the LEFTMOST match among the patterns below gives the token. Patterns of kind 'L' name an Arabic letter
(letter-like shapes): such tokens are used only in the secondary variant 'with letter tokens'.
"""
import re

ARABIC_DIGITS = {c: str(i) for i, c in enumerate('٠١٢٣٤٥٦٧٨٩')}
ARABIC_DIGITS.update({c: str(i) for i, c in enumerate('۰۱۲۳۴۵۶۷۸۹')})

GEOM = [
    ('CHEVRON', r'chevron|Λ|\^|caret'),
    ('V', r'\bv\b|\bvee\b|√'),
    ('ANGLE', r'\bangle|<|>'),
    ('RING', r'\bring|circle|\bo\b|○'),
    ('LOOP', r'loop|\bball|\bbead|\beye\b|knot'),
    ('HOOK', r'hook'),
    ('ARCH', r'\barch|Π|\bpi\b|ㄇ|⊓|∩'),
    ('CUP', r'\bu\b|\bcup|\bbowl|⊔'),
    ('TRI', r'triang|Δ|∇|wedge'),
    ('BOX', r'\bbox|square|rectangle|□'),
    ('DIAMOND', r'diamond|lozenge'),
    ('CROSS', r'cross|\+|\bx\b|×|†|Ŧ|\bt\b'),
    ('COMB', r'\bcomb|ш|\bteeth|tooth|prong|\bfork|ψ|trident'),
    ('CROWN', r'crown'),
    ('ZIG', r'zig|≶|\bz\b|\bn\b'),
    ('WAVE', r'\bwave|~|s-curve|\bs\b|s-shape'),
    ('LADDER', r'ladder'),
    ('DOT', r'\bdot'),
    ('CRESCENT', r'crescent|\bc\b'),
    ('EPS', r'\be\b|ε|ʒ|ɛ|reversed 3'),
    ('M', r'\bm\b|m-shape|m-arch'),
    ('HEART', r'heart'),
    ('FLAG', r'\bflag'),
    ('ARROW', r'arrow'),
    ('LATIN', r'\b[b-df-hj-lp-ry]\b'),
    ('LDIGIT', r'\b[0-9]\b|\b[0-9]-'),
    ('CURL', r'\bcurl|\bcurve|\bsweep|\bcurving'),
    ('STROKE', r'stroke|\bstem|upright|\bstaff|\bbar\b|\bbars\b|\bline\b|alif|vertical|slash|//|\bpole'),
]
LETTER_NAMES = r'\b(?:ba|tha|jim|kha|dal|dhal|zay|sin|shin|sad|dad|ayn|ghayn|fa|qaf|kaf|lam|mim|nun|waw|ya|ha|ta|ra|za|lam-alif|hamza)\b'
LETTER_GLYPHS = r'[ء-غف-يٱ-ۓﭐ-ﻼ]'
LETTER = [('LET', LETTER_NAMES + '|' + LETTER_GLYPHS)]


def clean(desc):
    return re.sub(r'\[mnemonic[^\]]*\]', ' ', desc or '')


def token(desc):
    d = clean(desc)
    for ch in d:
        if ch in ARABIC_DIGITS:
            return 'A' + ARABIC_DIGITS[ch], 'G'
    low = d.lower()
    best = None
    for kind, pats in (('G', GEOM), ('L', LETTER)):
        for name, pat in pats:
            m = re.search(pat, low if kind == 'G' else d, flags=re.I)
            if m and (best is None or m.start() < best[0]):
                tok = name
                if kind == 'L':
                    tok = 'LET:' + m.group(0).lower()
                elif name in ('LATIN', 'LDIGIT'):
                    tok = name + ':' + m.group(0).lower().rstrip('-')
                best = (m.start(), tok, kind)
    if best is None:
        return None, None
    return best[1], best[2]
