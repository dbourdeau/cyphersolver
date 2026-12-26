"""Which Greek verbs fit the open first word, ? eta X iota S alpha men (X and S look alike)? Lists every form in the word files given as arguments
whose stem is [e-] ? eta ? iota/eta/ypsilon sigma, accents dropped. Run 26 Dec 2026 on MorphGNT (New Testament), lang/corpora/el-gutenberg-demotic.txt and OCR text
of the Vatican catalogues: 113,510 forms. Usage: python first_word.py file ..."""
import re, sys, unicodedata, pathlib
sys.stdout.reconfigure(encoding='utf-8')
flat = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'α' <= c <= 'ω').replace('ς', 'σ')
W = {flat(x) for f in sys.argv[1:] for x in re.findall(r'[Ͱ-Ͽἀ-῿]+', pathlib.Path(f).read_text(encoding='utf8', errors='ignore'))}
S = {}
for x in W:
    m = re.fullmatch(r'ε?([βγδζθκλμνξπρστφχψ]η[βγδζθκλμνξπρστφχψ][ιηυ]σ)(α|ασ|αμεν|ατε|αν|ε|εν|ω|ησ|η|ωμεν|ητε|ωσι|ωσιν|αι|ον|ατω)', x)
    if m: S.setdefault(m[1], []).append(x)
print(len(W), 'forms'); [print(k, sorted(v)) for k, v in sorted(S.items())]
