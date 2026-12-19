"""Count cipher words and marked holes in reading_cc13-14_1630-02-22.md.
Run from targets/testi1630: python scripts/count_cc13_14.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
text = (ROOT / 'reading_cc13-14_1630-02-22.md').read_text(encoding='utf-8')
text = text.split('## Italian', 1)[1].split('## Editorial notes', 1)[0]
text = re.sub(r'\*[^*]*\*', ' ', text)
words = []
for token in re.findall(r"\[\?[^\]]+\]|[^\s,.;:()]+", text):
    if token.startswith('[?'):
        words.append(token)
    else:
        words.extend(p for p in re.split(r"(?<=[a-zàèéìòù\]])'", token) if p)
holes = [token for token in words if '[' in token or ']' in token]
read = len(words) - len(holes)
print(f'cipher_words: {len(words)}')
print(f'holes: {len(holes)} ({", ".join(holes)})')
print(f'read: {read}')
print(f'read_share: {read/len(words):.6f}')
