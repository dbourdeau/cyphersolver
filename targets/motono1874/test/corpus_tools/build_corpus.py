"""Build the kana training corpus (two files: telegram plaintexts, and Fukuzawa's Gakumon no susume converted to katakana).
Normalised to the 1874 grid alphabet: small kana -> full size, オ->ヲ, ヰ->イ, ヱ->エ, ヴ->ブ, long-vowel mark dropped;
voicing kept as combining marks are decomposed later by the scorer.
usage: python3 -I build_corpus.py <upstream_targets_dir> <gakumon_kana_raw.txt> <outdir>"""
import sys, re, pathlib, unicodedata
root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[3])
SMALL = str.maketrans('ァィゥェォッャュョヮヵヶオヰヱヴ', 'アイウエヲツヤユヨワカケヲイエブ')
def norm(s):
    s = unicodedata.normalize('NFC', s.replace('゛', '゙').replace('゜', '゚'))
    s = s.translate(SMALL).replace('ー', '')
    return re.sub(r'[^ァ-ヺ]', '', s)
tele = []
t = root/'meiji1874'
for p in sorted(t.glob('decryption*.txt')):
    for l in p.read_text(encoding='utf-8').splitlines():
        if l.startswith('# continuous:'): tele.append(norm(l.split(':', 1)[1]))
for l in (root/'kagoshima1879/dudout/decryption.txt').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith('#') and not l.startswith('=='): tele.append(norm(l))
for p in sorted(root.glob('ito1894/*/decryption.tsv')):
    for l in p.read_text(encoding='utf-8').splitlines()[1:]:
        f = l.split('\t')
        if len(f) >= 3: tele.append(norm(f[2]))
for t in ('army1901', 'army1901in', 'army1902'):
    for p in sorted((root/t/'texts').glob('*_reading.md')):
        for l in p.read_text(encoding='utf-8').splitlines():
            m = re.match(r'- `[^`]*` ([^|]+)\|', l)
            if m: tele.append(norm(m.group(1)))
tele = [x for x in tele if len(x) >= 3]
(out/'corpus_telegram.txt').write_text('\n'.join(tele) + '\n', encoding='utf-8')
gak = [norm(l) for l in open(sys.argv[2], encoding='utf-8')]
gak = [x for x in gak if len(x) >= 3]
(out/'corpus_gakumon.txt').write_text('\n'.join(gak) + '\n', encoding='utf-8')
print('telegram lines', len(tele), 'signs', sum(map(len, tele)), '| gakumon lines', len(gak), 'signs', sum(map(len, gak)))
