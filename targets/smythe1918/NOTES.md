# Percy Smythe's diary, coded entries of 7 to 11 January 1918 (not in the catalogue)

Status: read in part. 42 of 55 cipher words (76.4%) follow from the key for the text as typed, without the doubtful ones; 229 of 240 letters agree. What is open needs the original diary.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Key and reading by Andrew Sabo with Anthropic Claude (issue #4137, 26 December 2026, text CC BY 4.0, code MIT). The issue says that the Smythe family was told first and agreed to the reading being shared.

## The document

Percy Smythe, an Australian soldier, was in January 1918 at an officer cadet battalion in Cambridge. His daughter Betty Smythe typed the diary, and the family published it: https://smythe.id.au/diary/ch11.htm. Four entries have coded sentences. The family's introduction says that nobody had deciphered them. The original was given to the Australian War Memorial by the same site; it was not seen here.

## The cipher

The alphabet a to z stands over the first 26 letters of "Hail to the Chief who in triumph advances" (Walter Scott, *The Lady of the Lake*):

    a b c d e f g h i j k l m n o p q r s t u v w x y z
    H A I L T O T H E C H I E F W H O I N T R I U M P H

Words are kept apart. Several plain letters share one cipher letter (H = a h k p z, T = e g t, I = c l r v, E = i m, O = f q), so the sense has to choose. `decryption.txt` gives all the values.

## How the key was found

By the contributor: a many-to-one table was fitted to the cipher words with an English letter model; part of it, in alphabet order, spelled the start of the line, and the line gave the rest. Ciphertext only.

## Checks

- `decode.py`: 45 of 55 words are exactly what the key gives; 42 without *H.T.* (two letters) and *Billy*. The contributor's script gives the same 229 of 240 letters.
- `control.py`: 19 of the 34 cipher words of four letters or more can be one of the 20,000 commonest English words. For 300 keys with the same letters in another order it is 2.2 on average and 7 at best.
- The cipher text was compared with the family's page in the review: same text in all four entries.
- The clear entries fit: evenings in Cambridge, "arranged to take lessons in Drawing, four nights a week ... Am to start Monday evening" (11 January).
- No earlier reading was found by the contributor or by a web search in the review. A topic of 2017 in the Great War Forum guessed Playfair (contributor; not opened here).
- No person has checked the reading.

Doubtful in sense but counted, because the key gives them and the sentence chooses: *cold* (lord, cord), *scaled* (scared), *Flo* (Fro), *Orton* (Olton).

## Transcription doubts

- `ntitft`, `hteu`, `Ctt`, `utlftulhp`, `titfefte`, `ohih`, `uith`, `uhel`, `weflhp`, `rhy` - read: street, a girl, Met, Wednesday, evening, back, with, said, Monday, up; checked: decode (no image seen, only the typed text); one or two letters off the key in each. Typing slips or the writer's own: only the original can tell.

## Remaining gaps

- Ten words with a letter off the key - blocker: needs-physical-access; the original diary at the Australian War Memorial is not online as far as found.
- `H.T.` (one of a h k p z, then one of e g t) and `Aeiip` (Billy, or bivvy) - blocker: too-short; the key allows several values and the text does not decide.

## Escalation

- [x] siblings: no other coded entry was reported in chapter 11; the other chapters were not searched here
- [x] clear-pages: the clear entries of the same days read
- [n/a] known-keys: key recovered
- [x] print: web search, 26 December 2026: nothing
- [x] key-rebuild: complete, a line of verse
- [n/a] retry: the text as typed is exhausted
