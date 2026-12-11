"""Letter counts of the contributor's transcript v3.4 per section, for the check in NOTES.md (own code).
Sections end at the underlined letters named in NOTATION.md: after lines 5, 9, 13, 17, 22 and 25."""
import re, pathlib
L = [l for l in pathlib.Path(__file__).with_name('transcript_v3.4.txt').read_text(encoding='utf-8').split('\n') if l.strip()]
DOT = r"(?:\b[a-zäöü]'?\.){2,}"
prev = 0
print('lines', len(L))
for end in (5, 9, 13, 17, 22, 25):
    seg = ' '.join(L[prev:end]); prev = end
    plain = re.sub(DOT, '', seg)
    print(end, 'letters outside dotted groups', len(re.findall(r"[A-Za-zäöüê]", plain)),
          'with dotted groups', len(re.findall(r"[A-Za-zäöüê]", seg)), re.findall(DOT, seg))
