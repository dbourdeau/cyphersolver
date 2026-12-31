"""Replay for docs/_replay.py: the thirty-nine letters of 1581, by mendoza1581/replay.py (key.tsv and key-additions.tsv over the transcriptions,
against the readings). The letter of 1580 has its own count: scripts/build.py, COUNTS.txt."""
import importlib.util
from pathlib import Path

SUB = Path(__file__).resolve().parent / 'mendoza1581'
_s = importlib.util.spec_from_file_location('replay_mendoza1581', SUB / 'replay.py')
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
DIVIDED, POLYPHONY = _m.DIVIDED, _m.POLYPHONY
SOURCES = {'key': 'mendoza1581/key.tsv, mendoza1581/key-additions.tsv', 'transcription': 'mendoza1581/transcription_NNN.txt', 'reading': 'mendoza1581/reading_NNN.md'}
mechanical, reading = _m.mechanical, _m.reading
