# armfelt1791 / dudout: Brice Dudout's working files (Europe chiffrée)

- `frozen/`: the 11 files frozen before the single measurement, byte for byte, with `MANIFEST_v1.sha256`
  (SHA-256 of the manifest `049fa937df11c7091816bdfd9ba4d72171d8f2a3e26bf88e08cf229e8f242cb4`, frozen
  2026-11-30T08:15:55Z, posted on the freeze registry, issue #1023:
  https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7272703580).
  Check: `cd frozen && shasum -a 256 -c MANIFEST_v1.sha256` (11 OK).
  Files: `PREREG.md` (French), `PROTOCOL_v1.json`, `gel/KEY-v1.tsv` (frozen partial key, 161 values),
  `gel/TRAIN-v823.txt` (training: view 823 with its contemporary decipherment), `gel/CT-test.txt` (held-out
  ciphertext, consensus of two blind passes), `tools/segment.py`, `tools/decode.py`, `transcription/passA|passB/`
  (two blind passes of the held-out runs, `CT-v834-835-pass*.txt`, and of the fully enciphered letter v836-840,
  `CT-pass*.txt`). The comments in these files are in French and kept verbatim for the hashes.
- Re-run: `cd frozen && python3 -I tools/decode.py gel/KEY-v1.tsv gel/CT-test.txt` gives `measure/mesure-decode-v1.txt`
  exactly.
- `measure/`: the raw decode (`mesure-decode-v1.txt`), the frozen-notation reading (`LECTURE-v1.txt`: sure word bare,
  `{probable}`, `[restored]`, `‹unresolved›`) and the measurement sheet (`FICHE-v1.md`, French), with the
  justification of every probable and unresolved word.
- `reading_29jul1791.md`: the reading in the repository's notation, with an English translation.

Protocol deviation (declared): the decode was run once just after the manifest was sent to the registry and before
its posting was confirmed (manifest frozen 08:15:55Z; registry comment posted 08:16:40Z UTC).

No image or derivative of the Uppsala images is in this folder.
