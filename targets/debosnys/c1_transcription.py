"""Transcription of the self-portrait slip (c1.png, 6 lines beside the portrait), verso lower third of passage No. 9 (c2b.png).

Read 15 Dec 2026 from c1.png and 3x-4x line crops (c1_line1.png..c1_line6.png). Same descriptive code conventions
as verse_transcription.py and n9_transcription.py. Inline pictograms are PIC_*; the line-3 Roman numeral heading 'IX.'
(cross-referencing passage No. 9 on the recto) is CLEAR_IX; the line-4 double-underlined '66' is NUM_66_EQ; punctuation
is its own token ('.' or ','). On line 5 (3rd token from right), zoomed inspection confirms a single composite sign
O_CHEV_R_DOT (small ring, right-pointing chevron and mid-height dot) rather than punctuation plus a chevron.
The clear signature '. H. D. Debosnys .' centered below line 6 is not included.
"""

C1 = [
    "N_O SL(t,d) UPS_BAR_O XD CARET_DOT TCURL CC_BAR_O GAM II_EQ N_OX SL(t,x) ALPHA CC_BAR_X EQ_SLO N_XX N_O PIC_HORSE_MAN XD ALPHA N_IOX",
    "CC_BAR_O PIC_SUN . VENUS SL(o,o) Q_DOTS DSMALL C_BAR CARET_DD BSL(x,x) N_OO OX N_X SL(t,d) CC_BAR_O GAM_DOT PIC_SNAKE X SL(o,o) VENUS PIC_MOON II_BAR_O",
    "CLEAR_IX . OPLUS TCURL OSLASH CHEV_O X_O EQ_CC SL(t,d) UPS_RING HX CARET_DOT_EQ STAFF_S BAR_O N_OX SL(o,o) TCURL ARCH_DOT_EQ PIC_CLIMBER XS2 O_STEM HOOK_O_X SL(y,o) N_XX",
    "NUM_66_EQ SL2_BAR_SL2 OPLUS , O_EQ I Q V_DOT PIC_TREE CHEV_DASH O_EQ_DOT SL(o,o) TCURL OMEGA_DOT XD N_X BSL(o,o) UPS_BAR_O ARCH_X CARET_Z CARET_RING_DOT N_III",
    "Y_DOT BAR_II EIGHT CARET_DD BOX_XO XD PLUS_BAR BX COLON_CUP_R BOX_O OSLASH Q_SMALL SL(x,x) T_SERIF STAFF_S COLON_LOW ARCH_BAR_II II_BAR_OII O_CHEV_R_DOT XD OPLUS",
    "SL(t,d) Q_SLASH N_X N_DASH_O X_O CARET_RING CC_BAR_O SL(o,x) V_OO XS2 EQ_O SL(y,o) DSMALL_REV EQ_I PHI EQ_I",
]

PUNCT = {',', '.', '-'}


def lines(drop_pictograms=False, drop_clear=False):
    out = []
    for l in C1:
        row = []
        for t in l.split():
            if t in PUNCT:
                continue
            if drop_pictograms and (t.startswith('PIC') or t.startswith('NUM')):
                continue
            if drop_clear and t.startswith('CLEAR'):
                continue
            row.append(t)
        out.append(row)
    return out


def tokens(drop_pictograms=True, drop_clear=True):
    return [t for row in lines(drop_pictograms=drop_pictograms, drop_clear=drop_clear) for t in row]


if __name__ == '__main__':
    import collections
    all_t = tokens(False, False)
    cip_t = tokens()
    c = collections.Counter(cip_t)
    print(len(all_t), 'tokens incl. pictograms/clear;', len(cip_t), 'cipher glyphs;', len(c), 'types;',
          sum(1 for v in c.values() if v == 1), 'hapax')
    print(c.most_common(20))
