# Gideon S. Lang to Garibaldi, London, 9 June 1860: four words spelled in numbers (not in the catalogue)

Status: attempted, open. All 22 numbers have a letter. 2 of 4 cipher words come out complete; the other two lack an A each time.
By the counting rule that is 50%, so the text is recorded as "decoded, not read", although the sense is clear.

## What it is

Lang, an Australian landowner (his life as given in issue #3719, not checked here), saw the Foreign Secretary Lord John Russell in London in June 1860 and reported to
Garibaldi, then in Sicily. A letter of 6 June (Curàtulo p. 264) had carried the key. G. E. Curàtulo printed both letters in his own Italian translation in 1911 and wrote that the key was
missing, so that he could not decipher some names. Persons are code numbers, which he explains from the context: 0.1 Lord Russell, 38 Napoleon, 90 Garibaldi, 25
Council of Ministers (?), 17 Palmerston (?), 9 Gladstone (?), 50 not known. Two passages are spelled letter by letter and marked "(?)" by him; the signature is spelled too.

## The key and how it was found

One number for one letter; eleven are known (key.tsv). warrofua, with Claude, took the signature `21-26-19-15-20-21` as G S LANG, the sender's name: six numbers, the first and last the same.
Then `19-16-15-1` is L?A? and `21-1-16-10-19-28-16` is G???L??, which give LIAR and G[A]RIB[A]LDI, and with them `28-4-20-6-28` is D[A]MNED.

| word | page | key gives | reading |
|---|---|---|---|
| 28-4-20-6-28 | 266 | dmned | d[a]mned |
| 19-16-15-1 | 266 | liar | liar |
| 21-1-16-10-19-28-16 | 268 | gribldi | g[a]rib[a]ldi |
| 21-26-19-15-20-21 | 268 | gslang | G. S. Lang |

## Checks

- Page images of pp. 266-268: the four groups are exactly as in the issue.
- control.py: with the words given, 22 numbers agree on every repeat. This tests consistency, not uniqueness.
- The words fit the sentences: "calls Napoleon a ... ", and "tell ... to beware of meddling in the States of the Church".

## Transcription doubts

- lang1860.g01 `28-4-20-6-28` - read: d[a]mned; checked: image, decode, transcription; the A (15) is not there. Counted as a hole.
- lang1860.g03 `21-1-16-10-19-28-16` - read: g[a]rib[a]ldi; checked: image, decode, transcription; both A's are not there. Counted as a hole. B (10) is known from this word only.
- none other.

## Doubts

- A is written in LIAR and LANG but missing three times in the other two words. Lang or Curàtulo may have dropped it; the autograph was not seen.
- Garibaldi has a code number of his own (90, p. 266), yet here the name is spelled. Russell's words are quoted, which may be the reason. It is a guess.
- "9" is Gladstone only by Curàtulo's guess.

## Remaining gaps

- g01 and g03, the missing A's - blocker: needs-physical-access (the autograph)
- the persons 9, 17, 25 and 50 - blocker: open-codes (Curàtulo's guesses; the key of 6 June is lost)

## Escalation

- [x] siblings: the letter of 6 June 1860 (p. 264) sent the key; Curàtulo does not have it.
- [x] clear-pages: the Italian translation around the groups was used.
- [x] print: Curàtulo prints no reading.
- [n/a] known-keys: no key of Lang is known.
- [x] key-rebuild: from the signature.
- [ ] physical: the autograph not seen.

## Who

Found, deciphered and translated by warrofua, with Anthropic Claude (issue #3719). Reviewed for the maintainers by an AI agent.
Licence: CC BY 4.0, stated by warrofua for all their issues in #3719 and #3726 (25 December 2026).
