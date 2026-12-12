"""Aozora Bunko ruby text (Shift_JIS) -> plain lines with ruby readings substituted for their base kanji.
usage: python3 -I aozora_clean.py in.txt out.txt"""
import sys, re
t = open(sys.argv[1], 'rb').read().decode('cp932', errors='ignore')
parts = re.split(r'-{20,}', t)
body = parts[2] if len(parts) >= 3 else t
body = body.split('底本：')[0]
body = re.sub(r'［＃[^］]*］', '', body)
body = re.sub(r'｜([^《｜]+)《([^》]+)》', r'\2', body)
body = re.sub(r'([一-鿿々〆ヶ]+)《([^》]+)》', r'\2', body)
body = re.sub(r'《[^》]*》', '', body)
open(sys.argv[2], 'w', encoding='utf-8').write(body)
print(len(body))
