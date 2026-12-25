"""Apply decode.py, unchanged, to transcription.txt.
Usage: python3 decrypt.py ../transcription.txt > ../decryption.txt"""
import sys
from decode import toks, decode
print(' '.join(decode(toks(sys.argv[1]))))
