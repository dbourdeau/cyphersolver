"""Write reading.md from reading_words.tsv and transcription.txt (run from this folder after editing reading_words.tsv)."""
import subprocess, sys
lines = subprocess.run([sys.executable, 'make_reading.py'], capture_output=True, text=True, check=True).stdout
head = """# Borgundio Leoli, Rome, 16 August 1495 (copy, f. 243): reading

Read from the cipher of this page alone with `key.tsv` (no decipherment of the time exists for this page). The
decryption, the key applied sign by sign and unedited, is `decryption.txt`; every cipher word with its key output and
its reading is in `reading_words.tsv`, and `count.py` counts a word as read only where the reading below is the key's
output with nothing in [ ].

Conventions:
- Clear text of the copy in roman; «...» = a word written in cipher, spelled as the key gives it (u for v, single for
  double letters, the writer's word groups such as «dimala», «lecose»).
- [x] inside a word = a letter the key does not give (supplied or corrected toward the sense): the word is a hole.
- [..] = a code sign, not read. [?xyz] = the key's output where no word is found. [?] = an unknown sign.
- Line numbers are those of the page (L06-L39 hold cipher).

<!-- measure: cipher_markup=«» -->

## Italian, line by line

"""
open('reading.md', 'w', encoding='utf-8').write(head + lines + "\nThe English is in `translation.md`.\n")
print('ok')
