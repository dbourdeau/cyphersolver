# coahuila1906: rule for moving a word from probable to sure (written and hashed on 27 Dec 2026, before the test was run)

Scope: the 82 coded words of `reading.md`. The rule works both ways: it is applied to the 34 probable words and to the
43 sure ones. The 3 restored and 2 unresolved words stay holes, whatever comes out.

## What is not blind

The writer of this rule (an AI agent) had read `reading.md`, `transcription.txt`, `key.tsv` and the strict recount first,
and so knew which words would be candidates. The rule was not written blind to the words; it was written before the
uniqueness test and its controls (R2, C1, C2) were run. The threshold for the lexicon (count of 3 or more, one-letter
words a, y, o, e in Spanish and a, i in English) is the one already fixed in `frozen/validate.py` on 28 Oct 2026.

## R1. Groups

Every coded group of the word is the same in `transcription.txt` and in at least one independent reader: Apple Vision text
recognition run on the NARA frame, the Senate print (another typesetting), or the blind AI reading of issue #1921 (T35, T36).
A disagreement is looked at on the frame and stated.

## R2. Values

Every coded letter of the word comes from
- the frozen key K1 with its pairing rule (as in `frozen/`), or
- a value read after the freeze that the *other* words fix without the word being judged (leave one out): for the same
  group number, taken as unknown, exactly one letter of a-z and ñ turns every other word that contains it into a lexicon
  word (accents ignored). At least two other different words are needed, one of them in another telegram.
  Words with any other defect (a letter missing, doubled or contradicted, a piece supplied from English) are not used as
  evidence. "Bentley" is allowed as a word, because the name stands in clear in the same telegrams (T104).
  The pairing of the tens is *not* used for these late values, because 93 (q) already breaks it against 13 (a).

## R3. Nothing supplied

The coded letters, with the clear letters that stand in the telegram as sent, spell the whole word. Clear letters as sent are:
the Spanish "le", which the translator left as it was, and the clear pieces of T99, a telegram written in English, so not translated.
A piece that exists only as the translator's English (the, is, in, if, to, hand work, known, principal, They hide, feels, them)
is *not* a clear letter: turning it back into Spanish supplies letters. Such a word stays a hole, however good the sense.

## R4. One group, one word

A group belongs to one word only. A word left with no group of its own is a hole.

## R5. One-letter words

A one-letter word is sure only when the words next to it in the same coded run are sure, since nothing else fixes where it
begins and ends.

## R6. Sense

The word fits its sentence. Sense can only refuse a word; it never makes one sure.

## Controls, fixed now

- C1 (does the leave-one-out test tell the truth?): it is run on every K1 group as if its value were unknown, using the
  sure words only. Whenever it returns a single letter, that letter must be the K1 value. One wrong answer and R2 is
  dropped: no word gains through a late value.
- C2 (how often does chance pass?): for each late group used, its other words are replaced 10,000 times by random words of
  the same telegram language with the same length and the group at the same place; we report how often a single letter
  fits them all. Above 5%, that group gives no gain.

The result is reported as it falls, gain or loss. The count is sure words over 82; the denominator is not changed.
