# Trinity College Cambridge R.14.56: a secret alphabet in an alchemical book, 16th century (f. 3v, ff. 86r-87v)

Status: read in part, open avenues. 93 of 100 cipher words (93%) by the key alone.
Key state: recovered, 20 letters (k, y and z do not occur).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Signs, word by word](signs.tsv) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [all notes as posted](contributor_reading.md) · [reading and English](reading.md)

Key and words contributed by Joshua Farrow with Claude, the word-by-word copy of the signs with Gemini (issue #4233, CC BY 4.0). No person has checked the reading.

## Document

Cambridge, Trinity College, MS R.14.56 (James no. 925), an alchemical collection in Latin, Italian and English, given by Thomas Whalley in 1637. Page and images: https://mss-cat.trin.cam.ac.uk/Manuscript/R.14.56 (images CC BY-NC 4.0, The Master and Fellows of Trinity College, Cambridge; none is kept here).

- F. 3v: five words in a title.
- Ff. 86r-87v: notes between and beside the lines of "Take earthe of earth, earthes brother" (Verses upon the Elixir).

## Prior work

- M. R. James's catalogue: "The title in cypher". No reading.
- Anke Timmermann, *Verse and Transmutation* (Brill 2013), pp. 166, 170 and n. 71: some of the notes are in cipher, **and Peter Forshaw deciphered it**. By the contributor's account the book prints no key and no words, and does not mention the title.
- Not seen by anyone here: Timmermann's article of 2006 on this manuscript, and her "Alchemy in Cambridge", *Nuncius* 30 (2015), p. 450. Either may print a key.

So Forshaw read the script first. New, as far as is known, are the printed key, the words and the title.

## Key

[key.tsv](key.tsv): one sign for each letter, 20 letters, Latin text. The five words of f. 3v were read first, from the recipe under them; they fix 13 letters. The other seven come from the notes.

| | cipher words |
|---|---|
| all | 100 (665 signs) |
| every letter given by the signs | 93 |
| with a wrong sign, a slip of the writer | 3: aq[u]a and p[e]rle (f. 3v), s[u]blimatus (foot of f. 86r) |
| with a lost sign | 4: t[e]rra and s[ub]limata under a stain (f. 86v), Saturn[o] cut at the edge (f. 87r), ant[i]monii in the fold (f. 87v) |

Counted by `python decode.py --check`: 93.0%. Four more rows of signs.tsv are not among the 100: a small struck scrap, a "De" with a clear D, the unread sign after NON AD, and a struck false start (et for est). *Precipitat.* (f. 86v), counted as open on the first day, is whole: the word is cut short with a stop.

## Checked at review (26 Dec 2026, AI agent for the maintainers)

- F. 3v compared with the image: all five words of the title come out with the key. The u of the first "aqua" has no bow, and "perle" is written pirle.
- F. 86v: marchasita, vitriolum nigrum, terra fixa et terra volans, senis, fumo albo, Saturno and arsenico compared; they come out.
- Ff. 86r, 87r and 87v compared by sample with the images after the copy of the signs had come: Saturnus tenet terram, antimonium, sublimatus (its first u has no bow), non ad ? album (86r); Saturn[o], rubificato (87r); in fumo albo, Saturni, antimonii, aurum, terra lunarie, terra terrarum (87v). They agree with signs.tsv.
- Every row of signs.tsv gives the letters stated there.
- Shuffled keys (`python decode.py --check` with `lang/lexicons/la.json.gz`): 33 of 61 different longer words are in the Latin list, 3 at best with 2,000 shuffled keys. The contributor's own test with a larger list: 41 of 60, best of 20,000 shuffles 6.

## Verification, 29 December 2026
Brice Dudout, with a Claude agent, copied the cipher of f. 86r (margins and notes between the lines) blind from the image and then applied `key.tsv` ([issue #4988](https://github.com/dbourdeau/cyphersolver/issues/4988)): 323 of 326 signs and 46 of 47 counted words agree. Two of the three differences were settled for `signs.tsv`; the third is the sign after NON AD, still open. Ff. 3v, 86v, 87r and 87v were not checked. No key value and no count changes. Also open: the clear word before PICE SECUNDA, read *ex* here, may be the sign for the Sun.

## Transcription doubts

- f. 3v, aqua - read: aq[u]a; checked: image, decode; the u has no bow and so is an n
- f. 3v, pirle - read: p[e]rle; checked: image, decode; the sign is i
- f. 86r, one sign after NON AD - read: open; checked: image (contributor), decode; it occurs once and has no value
- f. 86r foot, snblimatus - read: s[u]blimatus; checked: image, decode, blind copy (#4988); a small bow stands above the first u, joined to the tail of the p of the clear word *Bapt.*; Brice Dudout and our review of 29 December 2026 (both AI agents) take it as probably the bow of the u. If so there is no slip, and the count would be 94 of 100. Open; counted as a hole
- f. 87v, subta and Mo - read: sublimata, Mercurio; checked: image (contributor), decode; short forms, not in the count

## Remaining gaps

- four words with a lost sign - blocker: illegible (stain, trimmed edge, fold)
- three words with a wrong sign, and the unread sign after NON AD - blocker: illegible (clear on the page; slips of the writer, and a sign used once)
- the other leaves were not all searched for the script - blocker: workable
- Timmermann 2006 and 2015 not read - blocker: needs-physical-access (not online for us)

## Open avenues

- Go through all images of the volume for more words in this script.
- Timmermann's article of 2006 and her catalogue "Alchemy in Cambridge" (*Nuncius* 30, 2015, p. 450) may print a key or words.

## Escalation

- [x] siblings: James and Timmermann (2013) name only the title and the notes on the poem; ff. 4r-5r and 90v looked at (contributor); the other leaves are an open avenue
- [x] clear-pages: "si chiama Camphora" (f. 4r) and "Mercurii Aqua sicca et viscosa" (f. 5r) stand in clear (contributor)
- [x] known-keys: none printed that is known
- [x] print: James and Timmermann 2013 give no key; Timmermann 2006 and 2015 could not be seen
- [x] key-rebuild: 20 letters
- [x] retry: all 104 rows decoded with the key
