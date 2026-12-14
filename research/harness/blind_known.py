"""known.py for blind tests of the harness: the same corpus minus every file that records a lead's vetting verdict.

    python research/harness/blind_known.py "<term>" ["<term>" ...]

A blind test (research/harness/gold/) runs stages 4-7 on leads whose verdict is already known, so the agents must not
read that verdict back out of the repository. Left out: research/leads.json, catalogue.json, CATALOGUE.md,
decode_updates/queue.json, and every file under research/ (sweep and vetting notes, candidates.json). Kept: the
targets' NOTES.md, the solved ledgers, the README, and the DECODE / Cryptoole / HCPortal dumps, which a real sweep
would legitimately find.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'archive_sweep_2026-10'))
import known  # noqa: E402

_all_texts = known.texts

KEEP_UNDER_RESEARCH = ('research/cryptoole/', 'research/catalogue_harvest/')
DROP = {'research/leads.json', 'catalogue.json', 'CATALOGUE.md', 'decode_updates/queue.json'}


def texts():
    for name, txt in _all_texts():
        n = name.replace('\\', '/')
        if n in DROP or (n.startswith('research/') and not n.startswith(KEEP_UNDER_RESEARCH)):
            continue
        yield name, txt


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    known.texts = texts
    known.main(sys.argv[1:])
