"""Decode the six-digit line of transcription.txt with the published Series G grid (targets/seriesg1922), unchanged:
each number 001-900 is a letter pair, row by row, in a 30 x 30 square."""
import os
A = 'абвгдежзиклмнопрстуфхцчшщьыюяэ'
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = [l for l in open(os.path.join(D, 'transcription.txt'), encoding='utf-8') if not l.startswith('#')][1].split()
s = ''.join(g)
print(' '.join(A[(int(s[i:i+3]) - 1) // 30] + A[(int(s[i:i+3]) - 1) % 30] for i in range(0, len(s), 3)))
