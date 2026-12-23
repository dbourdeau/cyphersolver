"""Apply decode.py, unchanged. Usage: python3 decrypt.py ../transcription.txt > ../decryption.txt"""
import sys
from decode import text
print('\n\n'.join('## '+h.split(';')[0]+'\n'+text(r) for h,r in (b.split('\n',1) for b in open(sys.argv[1],encoding='utf-8').read().split('# 3.01.18 ')[1:])))
