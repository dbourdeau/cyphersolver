"""Test bounded extraction and word-division hypotheses against the OSHB WLC ZIP."""
from collections import Counter
from pathlib import PurePosixPath
import re
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

target = "תרהונתר"
normalize = str.maketrans("ךםןףץ", "כמנפצ")
vocabulary = Counter()
verses = {}
selected = {"Gen.11.9", "Deut.29.27", "Exod.15.16"}
with ZipFile(sys.argv[1]) as archive:
    for path in archive.namelist():
        if PurePosixPath(path).parent.name != "wlc" or not path.endswith(".xml"):
            continue
        root = ET.fromstring(archive.read(path))
        for verse in root.iterfind(".//{*}verse"):
            words = [re.sub("[^א-ת]", "", w.text or "").translate(normalize)
                     for w in verse.findall("{*}w")]
            vocabulary.update(w for w in words if w)
            ref = verse.get("osisID")
            if ref in selected:
                verses[ref] = words
assert verses.keys() == selected
sys.stdout.reconfigure(encoding="utf-8")
for ref, words in sorted(verses.items()):
    letters = "".join(words)
    checked = 0
    hits = []
    for seq in (letters, letters[::-1]):
        for step in range(1, (len(seq)-1)//6 + 1):
            for start in range(len(seq)-6*step):
                checked += 1
                if seq[start:start+7*step:step] == target:
                    hits.append((start,step))
    print(ref, words, checked, hits)
print("whole", vocabulary[target], "two-word counts")
for i in range(1,len(target)):
    print(target[:i], vocabulary[target[:i]], target[i:], vocabulary[target[i:]])

alphabet = "אבגדהוזחטיכלמנסעפצקרשת"
for label, seq in (
    ("reverse", target[::-1]),
    ("atbash", target.translate(str.maketrans(alphabet, alphabet[::-1]))),
    ("albam", target.translate(str.maketrans(alphabet, alphabet[11:] + alphabet[:11]))),
):
    splits = [(seq[:i],seq[i:]) for i in range(1,len(seq)) if vocabulary[seq[:i]] and vocabulary[seq[i:]]]
    print(label,seq,"whole count",vocabulary[seq],"splits",splits)
print("alternating", [(part,vocabulary[part]) for part in (target[::2],target[1::2])])
for edge in (0,-1):
    for a,b in (("Gen.11.9","Deut.29.27"), ("Deut.29.27","Gen.11.9")):
        for off_a in range(len(verses[a])-3):
            for off_b in range(len(verses[b])-2):
                left = verses[a][off_a:off_a+4]
                right = verses[b][off_b:off_b+3]
                s = "".join(left[i][edge]+right[i][edge] for i in range(3))+left[-1][edge]
                if s == target or s[::-1] == target:
                    print("interleave hit",a,b,off_a,off_b,edge)

# Could the seven signs be an encoded excerpt of the nearby Babel verse?
# Compare exact consonants, lettering under an unknown one-to-one key,
# anagram windows, alternating ends of words and the second letter of each word.
def shape(seq):
    return [seq.index(c) for c in seq]

for edition, words in (
    ("Hebrew", verses["Gen.11.9"]),
    ("Onkelos consonantal sample", "על כן קרא שמה בבל ארי תמן בלביל יהוה לישן כל ארעא ומתמן בדרנון יהוה על אפי כל ארעא".translate(normalize).split()),
):
    letters = "".join(words)
    runs = [letters[i:i+7] for i in range(len(letters)-6)]
    windows = [words[i:i+7] for i in range(len(words)-6)]
    ends = ["".join(word[(j+offset)%2*-1] for j,word in enumerate(window))
            for window in windows for offset in (0,1)]
    seconds = ["".join(w[1] for w in window) for window in windows if all(len(w)>1 for w in window)]
    for label, hits in (
        ("literal",[s for s in runs if target in (s,s[::-1])]),
        ("substitution",[s for s in runs if shape(target) in (shape(s),shape(s[::-1]))]),
        ("permutation",[s for s in runs if sorted(s)==sorted(target)]),
        ("alternating ends",[s for s in ends if target in (s,s[::-1])]),
        ("second letters",[s for s in seconds if target in (s,s[::-1])]),
    ):
        print(edition,label,hits)
