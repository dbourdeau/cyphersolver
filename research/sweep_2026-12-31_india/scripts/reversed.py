"""Find Sanskrit colophon words written backwards by syllables, in OCR text files.

python reversed.py <folder of .txt>            lists hits
python reversed.py --loose <folder>             the same, allowing for OCR misreadings of likhitam and pustakam
python reversed.py --turn "<Devanagari>"       turns a line round, syllable by syllable
"""
import os, re, sys

SYL = re.compile(r'[\u0904-\u0914\u0915-\u0939](?:\u094d[\u0915-\u0939])*[\u093e-\u094c\u0902\u0903]*')


def turn(s):
    return ''.join(reversed(SYL.findall(s)))


WORDS = ['लिखितं', 'लिखितमिदं', 'पुस्तकं', 'पुस्तक', 'समाप्तं', 'समाप्तः', 'नारायण', 'रामचंद्र', 'गोविंद',
         'विश्वनाथ', 'गणेशाय', 'लेखकपाठकयो', 'शुभंभवतु', 'संवत्सरे', 'दीक्षित', 'जोशी', 'भट्टेन', 'शर्मणा', 'पठनार्थं', 'लेखि', 'श्रीगणेश']

LOOSE = r'(?<![\u0900-\u097f])[तनल][ंम]?\s?[खस]ि\s?[लछद]ि(?!\s?त)|क[ंम]?\s?स्त\s?[पष]ु'

if __name__ == '__main__':
    if sys.argv[1] == '--turn':
        print(turn(sys.argv[2]))
        sys.exit()
    loose = sys.argv[1] == '--loose'
    back = {turn(w): w for w in WORDS}
    pat = re.compile(LOOSE if loose else '|'.join(map(re.escape, back)))
    files = 0
    for d, _, fs in os.walk(sys.argv[-1]):
        for f in sorted(fs):
            if not f.endswith('.txt'):
                continue
            s = open(os.path.join(d, f), encoding='utf-8', errors='ignore').read()
            files += 1
            for m in pat.finditer(s):
                print(d[-30:], f, back.get(m.group(), m.group()), '|', re.sub(r'\s+', ' ', s[max(0, m.start() - 50):m.end() + 60]))
    print(files, 'files')
