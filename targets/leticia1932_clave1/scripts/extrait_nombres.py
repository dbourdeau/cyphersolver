#!/usr/bin/env python3
# EN: strips the clear words (in « ») from a mixed transcription, keeps the numbers.
"""C02 — extrait les nombres d'une transcription mixte (mots en clair entre « », ponctuation ; .) vers le format
de decode_num.py (une ligne de nombres séparés par -). Usage : extrait_nombres.py MIXTE.txt > NOMBRES.txt"""
import re, sys
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    line = re.sub(r'«[^»]*»', '', line)
    nums = re.findall(r'\d+', line)
    if nums:
        print('-'.join(nums))
