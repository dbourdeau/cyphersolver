# The same letter rule in a letter of Amerongen, 13 October 1672

Addition of 23 December 2026 by Brice Dudout, with Claude Opus agents. **Andrew Beling's rule for `../../crommon1672`, unchanged, reads the letters of another passage; 20 word codes are new.**

- Cipher: Nationaal Archief, NL-HaNA 1.01.02 inv. 8564, scan 0226 right. It belongs to a letter from Amerongen, envoy with the Elector of Brandenburg, to the Prince of Orange, Frankfurt, 3/13 October 1672 (heading on scan 0224 right).
- **Already known in clear:** Amerongen's draft of the passage is on scan 0225 left, with the words to be put in cipher underlined. No solution is claimed.

## Result

- 19 letter words, all read: *hoofft, bekomert, vermenckt, man, volgt, opinie, niet, ten, meynt, gevoelen, den, gewaerschout, heeft, rebellie, ongeren, rug, inclineren, verdacht, voegen*. (*hoofft* is written with one o more than the draft.)
- Test against the draft: 14 of the 19 words are found letter for letter, in order; 400 shuffled alphabets find 1 at most.
- **This is the second run.** The first script left out that the capital is itself the first letter of the word, as the rule here says; it found 9 of 18. We knew that figure when we corrected it.
- The setting holds past clear words, up to the next capital.
- `codes.tsv`: the 20 word codes come from the draft, most from one place. 126, 143 (on line 15) and 711 rest on words that are hard to read. None of the six codes of the Maastricht letter occurs here. So the letter rule is shared; whether the word list is the same is not known.

## Not checked

The numbers were copied by two agents apart; `v226_B.txt` is used, and its one doubtful number (43, line 16, written over) fits the word. The draft was copied by two other agents. No person has checked them. Prior art: see `targets/fagel1673/NOTES.md`; the same searches cover this letter.

`python3 -I -B decode.py` gives `decryption.tsv`; with `--test`, `test_output.txt`.
