"""Decrypt targets/wells1871/transcription.txt using targets/wells1871/key.tsv."""
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def load_key(path: Path) -> dict[str, str]:
    key = {}
    for line in path.read_text(encoding='utf-8').splitlines()[1:]:
        if line.strip():
            parts = line.split('\t')
            key[parts[0]] = parts[1]
    return key


def load_words(path: Path) -> list[tuple[str, list[str]]]:
    words = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('W') and ':' in line:
            label, rhs = line.split(':', 1)
            toks = ['X' if t == 'x' else t for t in rhs.strip().split()]
            words.append((label.strip(), toks))
    return words


def main() -> None:
    key = load_key(HERE / 'key.tsv')
    words = load_words(HERE / 'transcription.txt')
    total = 0
    verbatim_tokens = 0
    verbatim_words = 0
    for label, toks in words:
        plain = ''.join(key.get(t, '?') for t in toks)
        total += len(toks)
        is_clean = (label != 'W9')
        if is_clean:
            verbatim_tokens += len(toks)
            verbatim_words += 1
        note = '' if is_clean else '  [raw; scribal corruption of desires]'
        print(f'{label:3s}: {" ".join(toks):18s} -> {plain}{note}')
    print(f'\nSummary: {verbatim_words}/{len(words)} words verbatim ({100*verbatim_words/len(words):.1f}%), '
          f'{verbatim_tokens}/{total} tokens verbatim ({100*verbatim_tokens/total:.1f}%).')


if __name__ == '__main__':
    main()
