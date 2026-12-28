# phill1577b: a recipe for the stone in a vowel cipher (Berlin, SBB, Ms. Phill. 1577, f. 137v)

Status: in progress. Decoded, not read: no outside reader has graded the text. By our count 13 of 13 cipher words come out, 12 sure and 1 probable.
Key state: recovered. Only five signs, all for vowels.

Staatsbibliothek zu Berlin, Ms. Phill. 1577 (gr. 173), a Greek astrological book of the 15th century, f. 137v, the last three lines. The hand and date of these lines are not settled here. The invented signs of f. 73v are another key: `targets/phill1577`.

[signs](cipher.txt) · [key](key.tsv) · [output](decrypt.txt) · [reading](reading.txt) · [English](translation.txt) · [count](controls.py) · [second copy](../phill1577/second_copy.txt)

## Earlier work

Franz Boll, *Catalogus codicum astrologorum Graecorum* VII (1908), p. 58, gives the opening words Περὶ τοῦ θρίψαι and says that the forms of the script are unknown to him ("Scripturae formae mihi ignotae"). **We found no reading and no key**, on 28 December 2026, in Gardthausen's chapter on
cryptography, Delatte's *Anecdota Atheniensia* I, the CCAG volumes we could search, or by web searches. This does not show that none exists: the scanned text often garbles Greek, and what we did not open is listed in `targets/phill1577/NOTES.md`. For this passage Touwaide's catalogues of medical manuscripts matter most; they were not opened. **DECODE was not queried.**

Lead 12892 (Daniel Bourdeau) pointed to the book and its cipher passages. It does not name f. 137v.

## Reading

> Περὶ τοῦ θρίψαι **λίθον {δυσουρίας}, ἀπαράβατον· ὑοσκυάμου ῥίζιον ὀλίγον· πλὴν σκοτίζει**, καὶ **διὰ τοῦτο ὀλίγον· ἐξουρεῖ παρευθύς.**

"On crushing **the stone of {dysuria}, unfailing: a little henbane root. But it makes one dizzy**, and **for that reason a little. He passes it in the urine at once.**" Bold = in cipher, braces = probable.

This is a historical text, not a remedy: henbane is poisonous.

- 13 words are in cipher and 4 in clear (περὶ τοῦ θρίψαι, καὶ). Sure 12, probable 1: δυσουρίας, whose first letter is written over another and which has struck-out letters.
- The writer spells by sound: δισουριας, ιοσκιαμου, πλιν, σκοτιζι, εξουρι, παρειθις. The spelling above is the normal one; `decrypt.txt` has what is written.

## The cipher

The consonants stand for themselves. Only the vowels change:

| Written | Means | Times |
|---|---|---|
| η | α | 8 |
| θι | ι, and η, υ, ει, which sound the same | 16 |
| the ligature ου with a tall stroke | ο | 10 |
| the plain ligature ου | ου | 4 |
| a sign like ζ with a foot | ε | 2 |

A plain θ is still θ (λίθον, παρευθύς).

## Count and limits

- All 120 ways of giving the five values to the five signs were scored by letters. The order used here comes out on top, **but narrowly**: -2.38, against -2.44 for the order that only swaps the two rare values ε and ου.
- **The test was not blind.** One model read the page and recognised the words while it copied the signs. The protocol (`../phill1577/verification/PREREG.md`) says so. The hashes fix only the signs and the key before the count; they are local, with no outside time stamp.
- **Second copy.** Another AI agent, a Claude Opus model, copied the lines by shape without seeing our reading. While copying it thought of "περὶ τοῦ θρίψαι" and "λίθον". It has the same forms for η, for θι, for the two ligatures and, in both places, for the sign of ε. It warns that the two ligatures may be one sign. It has the same weak places as we do.
- **No person has checked anything.**

We ask the maintainers for a reader. We have not written a `reading_review` for our own work.

## Transcription doubts

- start of δυσουρίας (line 1) - read: δ; checked: image, decode, transcription; written over another letter, and letters are struck out before the end of the word. The word is counted as probable.
- start of διὰ (line 3) - read: δ; checked: image, decode, transcription; also written over another letter. διὰ is counted as sure because of τοῦτο after it; a stricter reader may count it as probable, which gives 11 sure words.
- the two ligatures (ου with and without a tall stroke) - read: two signs; checked: image, decode, transcription; the second copy keeps them apart but finds them close.
- the sign for ε (line 3, twice) - read: one sign joined to a stroke; checked: image, decode, transcription; the second copy has the same form in both places, and takes the stroke once for ι and once for λ.

## Remaining gaps

- δυσουρίας, first letters - blocker: illegible; written over and struck out.
- the sign for ε - blocker: too-short; it occurs twice.
- a reader's grade for the text - blocker: workable; a person who reads medical Greek, with the page.

## Escalation

- [x] siblings: f. 140v, foot, may have the same cipher (η and θι come back), but the binder cut it and only the tops of about 18 letters are left. Not read.
- [x] clear-pages: the words in clear in the recipe itself; no parallel recipe was found.
- [x] known-keys: not the alphabets of ff. 84v-85r, nor the signs of f. 73v.
- [ ] print: collections of Greek recipes and Touwaide's catalogues were not opened.
- [x] key-rebuild: `key.tsv`.
- [x] retry: second copy of the signs.

## Sources

- The manuscript: [viewer of the SBB](https://digital.staatsbibliothek-berlin.de/werkansicht?PPN=PPN68424277X), PPN68424277X, scans 278 and 284. Free viewer, looked at page by page in a browser, by an AI agent, on 28 December 2026. Nothing was downloaded, and no image is in this folder.
- [Boll 1908](https://archive.org/details/cataloguscodicu00bassgoog), pp. 58 and 200.
- Letter counts: Matthew, Luke and Acts in Greek, PerseusDL canonical-greekLit, tlg0031, respelled by sound.

## Credits

Pointer to the book: Daniel Bourdeau, lead 12892. Signs, key and reading: Brice Dudout, with Claude agents.
