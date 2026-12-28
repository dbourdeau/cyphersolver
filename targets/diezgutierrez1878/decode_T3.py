"""Apply key.tsv to texts/T3_transcription.txt and compare with texts/T3_decryption.txt (telegram of 31 July 1878, issue #4623)."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
R = [m.split() for m in re.findall(r'\[([0-9 ]+)\]', (H / 'texts/T3_transcription.txt').read_text(encoding='utf-8'))]
out = ''.join(f"T3 R{i:02d} ({len(r)}): {''.join(K.get(x, '?') for x in r)}\n" for i, r in enumerate(R, 1))
assert out == (H / 'texts/T3_decryption.txt').read_text(encoding='utf-8'), 'texts/T3_decryption.txt differs'
print(out + f"{sum(map(len, R))} groups, {sum(x not in K for r in R for x in r)} without a value")
