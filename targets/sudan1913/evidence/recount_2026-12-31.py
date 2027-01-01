#!/usr/bin/env python3
"""Repeat the 499 test of verification/key_test.py with the corrected transcription. Prints only."""
import re
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[1]
old = run_path(str(ROOT / 'verification/key_test.py'))
text = re.sub(r'(?m)^#.*\n?', '', (ROOT / 'ciphers/499.txt').read_text(encoding='utf-8')).strip()
runs = [old['norm'](b) for b in re.split(r'\n\s*\n', text)]
clear = [plain for _, plain in old['pairs'][:3]]
key = old['fit_reciprocal'](runs[2][1:], clear[2][1:])
print(old['calibration'](key, list(zip(runs[:2], clear[:2]))))
