"""Check dependence on individual printed volumes. Same 40 sites and tied signs as vocab.py."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import sys
import vocab


def run(folder):
    # Each run starts with the same digests. Skip only the requested volume.
    for omit in ('014502','014602','014702','014703','014901','014902','015202'):
        output = StringIO()
        with redirect_stdout(output):
            counts, pairs = vocab.vocabulary(folder, omit=omit)
            vocab.joint(counts, pairs, 1, True)
        print('Leaving out', omit)
        for line in output.getvalue().splitlines():
            if line.startswith(('Best ', 'Scores ', 'Total ')):
                print(line)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
