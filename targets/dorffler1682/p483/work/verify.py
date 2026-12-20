#!/usr/bin/env python3
"""Decode the frozen transcription with the surviving key and check the reading against it.

    python3 work/verify.py            # exits non-zero if anything is stale

The checks are in keyread.py beside this file. probable=True: a word that reads only with a reader's
second reading of a digit (^ in words.txt) is counted as a hole.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from keyread import main

if __name__ == "__main__":
    main(Path(__file__).parent, "2985766b143d5deed72593f6809a36d613e78a415435af15926edea2608e6bcb", probable=True)
