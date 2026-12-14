"""Lexicon for the word-share metric: hermitdave FrequencyWords pt + pt_br 50k (modern), normalised to the cipher's
alphabet (accents stripped, c-cedilla -> s, z -> s), plus mechanical period-spelling variants (-am -> -ao) and a fixed
list of standard early-19th-century spellings. Fixed before the test; nothing taken from the target texts."""
import unicodedata, os
RAW = os.path.join(os.path.dirname(__file__), '../../../sources/raw/brazil1825_2026-12-09/lexicon')
def norm(w):
    w = w.lower().replace('ç','s')
    w = ''.join(ch for ch in unicodedata.normalize('NFD', w) if unicodedata.category(ch) != 'Mn')
    return w.replace('z','s')
PERIOD = ['he','hum','huma','humas','huns','mui','ahi','elrei']
def load():
    words = set()
    for f in ('pt_50k.txt','pt_br_50k.txt'):
        for line in open(os.path.join(RAW,f), encoding='utf-8'):
            w = line.split()[0] if line.split() else ''
            if w.isalpha():
                n = norm(w); words.add(n)
                if n.endswith('am'): words.add(n[:-2]+'ao')
    words.update(PERIOD)
    return words
