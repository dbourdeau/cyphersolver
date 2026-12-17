# stgall1334: a proverb in two vowel ciphers, added in 1334 to a St Gall manuscript · catalogue 3811

Status: **read** (short-text floor). Below a later musical entry on f. 91v of a tenth-century St Gall manuscript, now in Wolfenbüttel, a hand of the fourteenth century wrote *Anno domini 1334* and then the same Latin saying twice, in two different vowel ciphers. Both read *Omnia dat Dominus, non habet ergo minus*: "the Lord gives everything and has no less for it." 14 of 14 cipher words read (7 in each line). A fourth line between the date and the cipher (line 2) is not read and not counted.

## Document

- Herzog August Bibliothek Wolfenbüttel, Cod. Guelf. 17.5 Aug. 4°, f. 91v (scan 00186; the folio numbers on scans 00185 and 00187 fix it as 91v). The manuscript holds Walahfrid Strabo's lives of Gallus and Otmar; f. 91v carries a later musical entry (Alleluia, *Pro rege …*), and below it four added lines.
- Image: [max scan](https://diglib.hab.de/mss/17-5-aug-4f/max/00186.jpg) (4950 × 6229 px). Linked, not committed.
- Line 1: *Anno d(omi)ni 1334*, clear. Line 2: about four words, not read (see Remaining gaps). Line 3: the saying in a letter cipher. Line 4: the saying in a dot cipher. Below, a dark band with *omnia dat* reversed out in white, the opening words in clear.

## Keys

Line 3 (the vowels written as the next letter of the alphabet, the other letters as themselves):

| plain | a | e | i | o | u |
|---|---|---|---|---|---|
| cipher | b | f | k | p | x |

This is the cipher that medieval manuscripts ascribe to St Boniface and Hrabanus Maurus. In a Latin alphabet without j, v and w, x follows u. The b of the cipher also stands for the letter b: *hbbft* = *habet* (`POLYPHONY` in replay.py).

Line 4 (the vowels written as groups of dots, 1 to 5 in the order a e i o u):

| plain | a | e | i | o | u |
|---|---|---|---|---|---|
| dots | 1 | 2 | 3 | 4 | 5 |

Key file: [key.tsv](key.tsv).

## Reading

> L3 *pmnkb dbt dpmknxs npn hbbft frgp mknxs* = **omnia dat dominus non habet ergo minus**
> L4 *•4mn•3•1 d•1t d•4m•3n•5s n•4n h•1b•2t •2rg•4 m•3n•5s* = **omnia dat dominus non habet ergo minus**

*Omnia dat Dominus, non habet ergo minus*: "The Lord gives everything; he does not, for that, have any less." The two lines are independent witnesses: each was read with its own key, and they agree in every word. Files: [transcription.txt](transcription.txt), [decryption.txt](decryption.txt), [reading.md](reading.md), [translation.md](translation.md).

The first AI reading (Google Gemini) took the last word as *manus*, "hands", and argued for a pun. The blind check below settled it as *minus*, the ordinary proverb, in both lines.

## How it was read

Method: key recovered from adjacent plaintext (the words *omnia dat* stand in clear on the dark band below the four lines; the two systems are the documented vowel-to-next-letter cipher and a five-dot vowel system). Line 3 shows no vowels at all, and its consonant clusters (*pmnkb*, *dpmknxs*) are the mark of the vowel-to-next-consonant cipher, which reads it at once. In line 4 the vowels are dots; counting them gives a, e, i, o, u in alphabetical order, and the line reads the same saying. Google Gemini read both lines first; Anthropic Claude checked them on the max scan, found the deciding letter of the last word in doubt in both lines, and built the blind sheet.

## Checks

- `python targets/stgall1334/replay.py`: 14 cipher words, 0 holes; every unit agrees with its key (b in *habet* as declared polyphony). `--write` regenerates decryption.txt and validation.tsv.
- `python docs/_replay.py stgall1334 --check`: reproduces, every difference marked (13 of 14 words exact; *habet* with declared polyphony).
- `python docs/_validate.py stgall1334`: too short (64 units).
- `python docs/_check_reading.py stgall1334`: readable, clean share 0.875. `python docs/_check_profile.py stgall1334`: valid, 0 unknown fields. `python docs/_check_terms.py targets/stgall1334`: 0 hits.
- `python targets/stgall1334/control.py`: the 120 ways of giving the five dot counts to the five vowels, tried on line 4 against lang/lexicons/la: only a-e-i-o-u in order gives seven Latin words of seven; the next best orders give four (the same result as Google Gemini's own test).

## Blind human check (sheet SG, 16 Dec 2026)

Five boxed places shown to reader 1 (William L. L. Williams V) with no letters, words or expected answers; key hashed and stored before the sheet was built (`williams_blindcheck_20261216/`). Both controls right. The first word of line 4 has four dots (o). The deciding letter of line 3 is like the k-form (k = i) and the deciding group of line 4 has three dots (i): both give *minus*.

## Remaining gaps

- Line 2, between the date and the cipher, about four words. Provisional readings: *hvnd(e/a)nſon qpde(r/ſ)ſon (z)(d) …* (Duet) and *h(v/u)nd(e/a)nſ(o/a)n (q/g)pde(x/r)(ſ/f)(o/a)n zd …* (Gemini). It writes vowels, so it is not the line-3 cipher; Caesar shifts, vowel-only and consonant-only shifts, pair swaps, reversals and annealed substitution gave no Latin or German words (both agents' reports). It may be names in clear (two words in *-son*, then *ze*, "at"), but *qpd-* does not suit clear text. Blocker: illegible (needs a reader of fourteenth-century German hands; doubtful letters listed below).
- Whether the date, line 2 and the cipher are one hand: both agents judged them alike; not checked by a palaeographer.

## Escalation

- [n/a] siblings - no sibling or neighbouring cipher record is known for this folio; the other lines on f. 91v were tested (line 2 matches no tested family); other HAB manuscripts not searched.
- [x] clear-pages - the clear line 1 (date) and the clear words omnia dat below the cipher lines checked; omnia dat is the saying's opening and was used as adjacent plaintext.
- [x] known-keys - both systems are documented medieval vowel ciphers (vowel to next letter; five-dot vowel order); both applied.
- [x] print - Heinemann (1900) names the lines without a reading; Walther proverb collections not checked (PRIOR_ART.md).
- [n/a] key-rebuild - both keys are complete and each reads its line without gaps.
- [n/a] retry - no unread cipher group remains in lines 3 and 4; line 2 is illegible (see Remaining gaps).

## Transcription doubts

- dots of *dominus* and *non* (L4, words 3 and 4) - read: 4 and 4; checked: image (max scan 00186, enlarged without overlay, 17 Dec 2026), decode (o in *dominus* and *non*, agreeing with L3 *dpmknxs*, *npn*); settled.
- dots between m and n (L4, last word) - read: 3; checked: image (max scan, enlarged, 17 Dec 2026), decode (*minus*, as L3), blind sheet SG item 1 (three dots); settled.
- second letter (L3, last word) - read: k; checked: image (max scan, enlarged, 17 Dec 2026), decode (*minus*, as L4), blind sheet SG item 4 (k-form); settled.
- dots before *mn* (L4, first word) - read: 4; checked: image (max scan, enlarged, 17 Dec 2026), decode (*omnia*, as L3 *pmnkb*), blind sheet SG item 3; settled.
- letters of line 2 (L2, listed under Remaining gaps) - read: provisional; checked: image (max scan, by two AI readers, not by a person), decode (no tested cipher family gives words); open, not counted.

## Credits and tools

William L. L. Williams V (williamsv), with Google Gemini (first reading of both lines, permutation control) and Anthropic Claude (checks on the scan, blind sheet, packaging; Duet agent: line 2 transcription and tests); the blind reader of sheet SG. Python only.
