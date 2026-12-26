# Einsiedeln, Stiftsbibliothek, Codex 27(1195), f. 49r-v, 9th century (not in the catalogue): three short passages with dots for the vowels

Status: read in part. 6 of 9 cipher words come whole from the plain count of the dots (66.7%); the other three (two names and *martir*) have a slip of the writer. The sense of all three passages is clear. All gaps are places where the leaf itself has a wrong or missing sign.

Found, copied and read by warrofua with Anthropic Claude (issue #4081; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

[f. 49r](https://www.e-codices.unifr.ch/en/sbe/0027/49r), lines 17-18, and [f. 49v](https://www.e-codices.unifr.ch/en/sbe/0027/49v), lines 5 and 10, near the end of a run of questions and answers on the faith (ff. 33v-50r). The library dates this part of the book to the second third of the 9th century (by issue #4081). The library's description says that some words on the two pages are in secret writing, with dots for the vowels, and gives no reading.

## The key

Consonants stay; one to five dots stand for a, e, i, o, u. This is a well-known medieval system, often tied to the name of Boniface. It was not fitted to these lines.

| document | words whole / all | share | state |
|---|---|---|---|
| einsiedeln27 | 6/9 | 66.7% | read in part |

## Support

The text around the passages is Jerome on Matthew 1,18: why Christ was born of a betrothed virgin. Jerome gives three reasons and then a fourth, that the birth should be hidden from the devil, under the name of the martyr Ignatius. On f. 49v the three reasons come in clear, then the second passage, then "etiam quartam addit causam" and the reason itself. So the names of the two authorities are the words in dots. The third passage has no such support: *gira* (turn) is probable, *si opus est* is a set phrase.

## Checks

- All signs compared with the e-codices images in the review: no difference from issue #4081.
- The clear text around the passages read on the images: it is as described.
- `replay.py` gives the raw words: item hiironimis dixit / gnatius martin / gira si opus est.
- Too short for a statistical test. No person has checked the reading.

## Transcription doubts

- second vowel of the name (f. 49r) - read: 3 dots (i), the third a little apart; checked: image, decode; it could be 2 dots (e) and a divider.
- last letter of *martir* (f. 49v, line 5) - read: n; checked: image, decode; it has the shape of n, where the sense wants r.

## Remaining gaps

- r49.02 `h 3 3 r 4 n 3 m 3 s` (hi[e]ronim[u]s) - blocker: too-short: 3 dots for 2 and 3 for 5; slips of the writer, or a pair of dots left out
- v49a.01 `g n 1 t 3 5 s` ([i]gnatius) - blocker: too-short: the dots of the first i are not there
- v49a.02 `m 1 r t 3 n` (marti[r]) - blocker: too-short: n written for r

## Escalation

- [x] siblings: by issue #4081 no other line of this kind in the book (all pages looked at in small size).
- [x] clear-pages: the text around the passages.
- [x] known-keys: the dots for vowels.
- [x] print: see PRIOR_ART.md; Bischoff 1954 and four other works not seen.
- [x] key-rebuild: not needed.
- [x] retry: the three words with a slip looked at again on the images.

## Who

warrofua, with Anthropic Claude: the reading. The library's description (P. Odo Lang) names the secret writing and its system. Reviewed for the maintainers by an AI agent.
