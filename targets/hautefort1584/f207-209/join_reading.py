"""Print the six folios as a continuous reading, retaining each shared boundary word once."""
import argparse
from pathlib import Path

folios = ('f207r', 'f207v', 'f208r', 'f208v', 'f209r', 'f209v')
overlaps = {
    'fr': ('l’ébat', '[?entendre]', 'avés', 'ci-devant', 'plus'),
    'en': ('recreation', '[?consider it]', 'have', 'previously', 'more'),
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('language', choices=overlaps)
language = parser.parse_args().language
target = Path(__file__).resolve().parent.parent
filename = f'reading_{language}.txt'
text = (target / folios[0] / filename).read_text().strip()

for folio, overlap in zip(folios[1:], overlaps[language], strict=True):
    page = (target / folio / filename).read_text().strip().removeprefix('… ')
    if not text.endswith(overlap + '…') or not page.startswith(overlap):
        raise ValueError(f'Check the {language} join before {folio}: expected {overlap!r}')
    text = text.removesuffix('…') + page[len(overlap):]

print(text)
