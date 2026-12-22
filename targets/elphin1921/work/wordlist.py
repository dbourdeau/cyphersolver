"""Rebuild the 261,640-word candidate list used for the keyword search (22 Dec 2026): the words of /usr/share/dict/words
(macOS, 235,976 lines), the names in gaz_memory.txt (about 960 Irish places, regiments and persons typed from memory by an AI
agent) and every word of 4-15 letters in ocr_words.txt (our machine reading of 21 Collins Papers files and three Bureau of
Military History witness statements). Upper case, one per line. usage: python3 wordlist.py > wordlist_all.txt"""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__)); U = set()
for f in ('/usr/share/dict/words', os.path.join(HERE, 'gaz_memory.txt'), os.path.join(HERE, 'ocr_words.txt')):
    for l in open(f, errors='ignore'):
        if not l.startswith('#'): U |= {x.upper() for x in re.findall(r'[A-Za-z]+', l)}
import sys; sys.stdout.write('\n'.join(sorted(U)))
