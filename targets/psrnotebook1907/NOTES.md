# psrnotebook1907: the enciphered address notebook "Б. О." of the Socialist Revolutionary Party, images 24-28, c. 1907

Status: in progress. Five of the notebook's pages (images 24-28) are deciphered: 96 of 112 enciphered words (85.7%) come out of the numbers with no letter corrected, supplied or doubtful. The other pages use other key pages and are to follow from the contributor.
Method: key recovered from ciphertext-only.
Catalogue: 11847 (stays open for images 21-23 and 29-87).

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 743](https://hdl.handle.net/10622/ARCH01038.743), images 21-87. The scans are linked, not copied. The year is inferred from dated papers of the folder.

[Transcription](transcription.txt) · [key page A](key.tsv) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [check](verify.py)

## What it is

A list of army officers with their units and a few addresses, by military district: Radom (В.), Grodno, Vilna, Kovno and Minsk (Вн.), Vladivostok, Chita, Khabarovsk, Novonikolaevsk and Omsk (С.), New Margelan and Tashkent (Т.). One entry warns against Captain Fenin and Kornilov. "Б. О." may stand for the Combat Organisation; not confirmed.

## Cipher and key

A book cipher: line/letter on a page of a book that is not identified. Images 24-28 share one page, "key page A", of which 75 places are known. Regiment numbers and "от" stand in clear. The writer omits the final ъ. Each page opens with 10 to 13 fractions that are not text; one of them adds up to 272 (images 24-26) or 274 (images 27-28), unexplained.

The contributor's solver (simulated annealing over the letter of each number, with a Russian character model) gave a key that reads in part. Two runs missed the tests set for them. The key was then read by hand from images 24-27, frozen at 57 places, and put unchanged on image 28, where it gave новомаргелан, батарея, александр, николаевич, остерегаться and фенина.

## Checked in the review of issue #3611 (24 Dec 2026, an AI agent)

- `verify.py`: 774 numbers looked up in the 75 places; 7 have no letter. The output is what the contributor prints under every number.
- 135 of the 151 numbers of image 28 use a place that also occurs on images 24-27.
- Words: 112, of which 16 are holes. Five have a place with no letter ([?]льцен, Бу[?]инскому, [?]авчинскому, [?]илій, [?]ь[?]). Five have a wrong letter (арт. in Вн. IV, Печенкин, дивизіон in С. V, Конногорная, бат. in Т. II). Five lack a letter (Потемкин, Восточно, телеграфная, Штабскапитан, Корнилова). Соинул is doubtful. The contributor counts 107 of 112, with slips and omitted letters taken as read.
- 38 of the 112 words are surnames and names (the contributor's count); the sense cannot confirm them.
- Not checked: the scans (the institute's image server refused us), the seals and timestamps, the solver runs, and the names against army lists.

## Prior art

None found: the contributor's web search of 24 December 2026 and the catalogue's vetting.

## Transcription doubts

- 3 against 8, 12, 13 and 18 against each other, 7 against 2 or 4 - read: as given; checked: image (contributor), decode
- 45 text numbers of images 24-28 were changed after the key was known; listed in issue #3611 - read: as given; checked: image (contributor), decode

## Remaining gaps

- images 21-23 and 29-87 - blocker: not-attempted; the contributor has rebuilt other key pages and is checking them
- places 14/1, 18/8, 1/1, 16/9 and 22/4 of key page A - blocker: workable; the book or more text on the same page would give them

## Escalation

- [ ] siblings: the other pages of the notebook, and catalogue 11846, 11848, 11850-11852 of the same folder
- [n/a] clear-pages: none in the notebook
- [ ] known-keys: the two books of catalogue 11853 (same archive); no trial reported
- [ ] print: the book, from the rebuilt lines of key page A ("Платформ...", "Общество..."?)
- [x] key-rebuild: key page A, 75 places
- [x] retry: every number looked up again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.5 and Claude Opus 5.6: transcription, key, reading and translation, issue #3611, CC BY 4.0. No person has compared the numbers with the scans. Catalogue entry: the maintainers' sweep of December 2026.
