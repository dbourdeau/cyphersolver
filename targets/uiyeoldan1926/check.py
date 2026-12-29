"""Applies key.json to transcription.txt and compares with decryption.txt. python check.py [--write]"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))


CHO, JUNG = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ', 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
JONG = ' ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ'


def syllable(t):
    head, *mult = t.split('×')
    v, c = head.split('/') if '/' in head else ('1', head)
    v, c, b = K['vowels'][v], K['consonants'][c], ' '
    for m in mult:
        if m == '9':
            v = K['with 9'][v]
        else:
            b = K['consonants'][m]
    return chr(0xAC00 + (CHO.index(c) * 21 + JUNG.index(v)) * 28 + JONG.index(b))


def decode(s):
    return ' '.join(''.join(syllable(t) for t in w.split('+')) for w in s.split(' '))


rows = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
out = '# Straight output of key.json over transcription.txt, nothing corrected.\n' + ''.join(f'{a}\t{decode(b)}\n' for a, b in rows)
f = H / 'decryption.txt'
if '--write' in sys.argv:
    f.write_text(out, encoding='utf-8', newline='\n')
print(out + 'decryption.txt', 'agrees' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
