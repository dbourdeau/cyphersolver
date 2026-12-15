"""Replay the VIOLET telegram 6714 (Kopp's Berlin traffic, repeat of no. 812, 21 December 1920).

Run from the repository root with NumPy installed:  python3 targets/violet1920/replay.py

Uses the shared engine in targets/rossia1920/replay.py: first transcription and edits used in the key search,
scan collation (6714/collation.tsv), frozen key (keys.json), saved controls (controls.json), blind sample, word
alignment and the measured cipher words and holes, which must match profile.json.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'rossia1920'))
import replay as shared


def main():
    read, words = shared.run(HERE, ['6714'])
    shared.check_share(HERE, read, words)


if __name__ == '__main__':
    main()
