# Cipher A in full: two readings of every line, settled, and a word count (1 Jan 2027)

- `transcription_full.txt`: all 250 lines after both readings were compared and every difference looked at on the scan.
  Plain number = both readings agree. `'` = they differed, settled on the image. `"` = the image allows a few shapes and the
  sentence chose. `~` = hidden by the binding on its own scan, read on the strip of that page that shows at the left edge of
  the next scan. `?`, `#` = not read.
- `words.txt`: the same lines decoded and divided into words. `*` writer's slip, `^` no sense, `_` empty sign, `-` word runs on.
- `count.py`: rebuilds the words from the numbers with `../key.txt`, stops on any mismatch, prints the count and
  writes `word_table.tsv` (every word, its numbers, why it is or is not counted). Standard library only.
- `decryption_full.txt`: written by `count.py`: each line as letters, no word division.
- `reader1.txt` (m0265, m0267), `reader2.txt` (m0269, m0273), `reader3.txt` (m0272, line ends of m0266): the second
  readings, by AI readers who saw strips of the scans and no key, decoding or earlier transcription. SHA-256 in `SHA256SUMS`.
  Second reading of m0271: `../beling/transcription/m0271_r2.txt`; of m0266: `reader_m0266.txt` (20 Dec 2026).

`python3 full/count.py`

- `reading_as_written.txt`: every word in the writer's spelling, with each word that is not the key's own output in [ ].
  `../replay.py` compares it with the key's output; `../replay.tsv` lists the differences (`python3 docs/_replay.py sande1660`).
