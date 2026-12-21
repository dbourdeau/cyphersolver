"""Deterministic replay decoder for targets/bianco1466 (v4).

Replays verification/v4/key_v4.tsv over transcription_f348.txt using the exact
greedy longest-match rules frozen in verification/freeze/decode.py.

Usage:
    python targets/bianco1466/verification/v4/decode_v4.py
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent.parent
FREEZE = TARGET / 'verification' / 'freeze'
sys.path.insert(0, str(FREEZE))
import decode as frozen_decode  # noqa: E402


def main():
    key_path = HERE / 'key_v4.tsv'
    trans_path = TARGET / 'transcription_f348.txt'
    key = frozen_decode.load_key(str(key_path))
    toks = frozen_decode.load_text(str(trans_path))
    out = frozen_decode.render(frozen_decode.decode(toks, key))
    (HERE / 'decoded_v4.txt').write_text(out + '\n', encoding='utf-8')
    (TARGET / 'decryption_f348_v4.txt').write_text(out + '\n', encoding='utf-8')
    print(f'wrote {len(out)} chars to decoded_v4.txt and decryption_f348_v4.txt')


if __name__ == '__main__':
    main()
