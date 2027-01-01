# kalle and the Prophet Jonah: two enciphered personal notices in the weekly Karlshamn, 23 April 1881 and 29 April 1882

Status: read in part (28 Dec 2026). 154 of 165 cipher words (93.3%) are read: 151 exactly as the key gives them, 2 with
the second value of printed ö (the writers leave ö unshifted, see "The key") and 1 where a doubtful sign on the scan is read
in context. From the scan alone, without that word: 153 of 165 (92.7%). The other 11 words are holes: 8 have a clear slip
of the print and are read only after a marked correction, 3 are left open. Key state: recovered from the ciphertext alone.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notices

| Issue | Place | Signed | Words | As the key gives them | With ö = ö | With a doubtful sign in context | Holes |
|---|---|---|---|---|---|---|---|
| 23 April 1881 | part 1, p. 4, column 5, foot | kalle | 128 | 118 | 120 (93.8%) | 121 (94.5%) | 7 |
| 29 April 1882 | p. 3, column 5, foot | Profeten Jona | 37 | 33 | 33 (89.2%) | 33 (89.2%) | 4 |
| Both | | | 165 | 151 | 153 (92.7%) | 154 (93.3%) | 11 |

The notice of 1882 has 37 words and 4 holes, two more than the short-text floor allows, so it is "read in part". The
heading of 1882 ("K. D—n, S—g!", initials cut short with dashes) is not counted: it cannot be told whether it is in clear
or in cipher. The heading "C D K!" of 1881 is counted as one word (BCJ, presumably initials). The number 9 is not counted.
`docs/_replay.py` counts 164 words, because it leaves out the lone *a*, which has no value in the key; we count it as a hole.

## The key

Each letter is printed one place on in the Swedish alphabet with w: a b c ... z å ä ö. To read, go one place back: b = a,
c = b, ... å = z, ä = å, ö = ä. `key.tsv` has the table. Examples: *Kbh* = Jag, *csfg* = bref, *Tläm* = Skål. Word
division, stops, capitals, quotation marks and the hyphen at a line end are kept.

**Printed ö.** The writers did not wrap round: a plain ö is printed as ö itself, not as a. So printed ö is ä (as in
*Iömtb* = Hälsa, *möohf* = länge, *Oös* = När) or ö. Two words of 1881 need the second value: *uötfo* = tösen (the girl)
and *iömm* = höll ("han höll på", he kept at it). Each is the evidence for the other; by the first value alone they
give *täsen* and *häll*, which are not words. The 1882 notice has the same habit in *gö’suf* (fö...), a word that is a
hole for another reason. The two words are counted as read with the declared double value (`POLYPHONY` in `replay.py`);
without it the count is 151 of 165 (91.5%).

**The letter a.** Plain a is b throughout. Printed *a* stands twice in 1881, both times where the sense needs b: the
lone word *a* and the end of *näoha* (*mång-a*, "många" needs *näohb*). The key gives a no value, so both words are holes.

**Precedent.** The same family of shift was found by Luca Di Santo (GitHub: Zelozzzz) in a notice in *Aftonbladet*,
4 December 1873 (`targets/aftonbladet1873`), one step on in the Swedish alphabet without w and with ö printed a. The
Karlshamn writers keep w and do not wrap ö. Our search was built on his find (see "How it was found").

## Slips of the print

Every slip is what the paper prints; whether the writer or the compositor made it cannot be told. All are in `slips.tsv`.

| Notice | Printed | Key gives | Reading | What is wrong |
|---|---|---|---|---|
| 1881 | Xöi | Wäh | open | no Swedish word; the first word of the letter, perhaps a slip (Wäl? Wän?) |
| 1881 | a | a | open | a has no value; "skall du få weta _ många nyheter" |
| 1881 | näoha | mång + a | mång[a] | a printed for b |
| 1881 | unh | tmg | t[o]g | n printed for p |
| 1881 | i | h | [i] | i printed for j |
| 1881 | qå | pz | p[å] | å printed for ä; a doubtful sign (below) |
| 1881 | Tlöou | Skänt | Skä[m]t | o printed for n |
| 1881 | hspoo | gronn | gr[u]n[d] | "klippans grund" needs *hsvoe*; gronn may be the writer's own form |
| 1882 | tljdllbs | skickkar | skic[k]ar | l printed twice |
| 1882 | Omf | Nle | open | no word or known name; perhaps Ole, which needs *Pmf* |
| 1882 | hmbd | glac | gla[d] | d printed for e |
| 1882 | gö’suf | fä’rte | f[ö]r[s]te | an apostrophe and s where förste needs *gö(s)tuf*: s for t, t missing |

**The doubtful sign.** In *qå* the accent is a small blob on a poor scan: the blind copy saw a ring (å), the first copy
also å. Both shapes are possible on the image. ä gives *på*, the only word that makes sense in "tog han mäster i hand
på" (gave the master his hand on it); the key was fixed on other words. Under the rule of 26 Dec 2026 it counts as read
in the context count and as a hole in the count from the scan alone.

## What the notices say

Swedish with the corrections marked: `reading_<date>.md`. English: `translation_<date>.md`.

- **23 April 1881.** To "BCJ, Hederspascha" (honorary pasha). The writer asks why the addressee has not written as
  promised and asks for a long letter. On Easter morning they were out and "saw the sun dance" (the old belief that the
  sun dances on Easter morning). A journeyman Olsson was drunk all Easter Day and made such a scene at the workshop that
  the girl told the master and his sister, back from church, that Mr Olsson must be mad; called in to the master, he
  promised by handshake to drink no more, and on Easter Monday was blind drunk again. Signed "din sanne wän kalle"
  (your true friend kalle), "faste, som klippans grund" (firm as the rock's ground); "Hälsa Hammer!" (greet Hammer).
  Easter Day 1881 was 17 April, and the notice appeared on the Saturday after.
- **29 April 1882.** To "K. D—n, S—g" (or, if the heading is in cipher, "J. C—m, R—f"). "When will they be ready? When are
  you sending them? When do I get a sample?" News about someone ("Nle") is promised; "I am not becoming a good-pimplare",
  a pun on *goodtemplare* (Good Templar, the temperance order) and *pimpla* (to tipple), which is our reading; good luck
  for a happy First of May; "Skål!" Signed "Profeten Jona" (the Prophet Jonah).

Nobody is identified. Whether the two notices are by one writer is not known: the signatures differ, the key and the
unwrapped ö are the same.

## How it was found

1. An AI agent of ours searched the full text of the Swedish newspapers at tidningar.kb.se (Kungliga biblioteket) for
   the cipher forms of 26 common Swedish words under shifts of one to three places either way, ROT13, atbash and two
   other rules (260 queries, 27-28 Dec 2026). The Aftonbladet notice of 1873 came top, as a check. The two Karlshamn pages
   were the only others with several hits. The agent typed both notices from the page images, saved a hash of the
   transcriptions, and then applied the shift; it had read part of the 1881 text from the library's machine text first.
2. A second AI agent copied both notices from the page images without the key, the sense or the first copy, and listed
   every letter it was unsure of with the shapes the image allows.
3. The two copies were compared and every difference was settled on enlarged crops of the scans: *lbo* (kan), not *ibo*,
   twice (the second copy was right); *Qätlebhtnpshpo* (Påskdagsmorgon), where the first copy had left out the n and the
   second had read an extra b; *Omf*, where the second copy saw faint dots (Ömf) that the scan does not show clearly. The
   letter-spaced words were closed up. No other letter differed. The counts were then made again by a separate script
   (`decode.py --check`).

## Checks

- `decode.py --check`: the decryptions and counts are made again from the transcriptions and `key.tsv`; every difference
  between the key's output and the readings is marked and listed in `slips.tsv`.
- `docs/_replay.py karlshamn1881 --check`: reproduces, every difference marked.
- `docs/_validate.py karlshamn1881` (model sv-modern, 688 letters, key output with the slips left in): reading -2.903 per
  letter; random keys -7.143 (z 8.9); keys fitted to shuffled text -4.645 (z 29.1); verdict pass.
- `docs/_check_reading.py karlshamn1881`: clean share 0.44 (1881) and 0.60 (1882). Its Swedish word list is modern and does not know the spellings of the time (wara, skrifwer, bref, til, ej, helsningar), and the [ ] marks split the corrected words; with w written v and the marks removed, 0.69 and 0.60. We take this as a limit of the word list, not of the sense; the translations show the sense.
- The key is one rule for the whole alphabet and leaves no free choices.

## Transcription doubts

- b and h, ä and å throughout (1881) - read: as printed; checked: image, two copies, decode; the 1881 scan is poor (about 19 px a line). The blind reader listed every b/h and ä/å pair as doubtful but chose the same letter as the first copy each time, and the key gives a word with each choice.
- lbo, twice (1881, lines 3 and 10) - read: l; checked: image, two copies, decode; no dot over the stem on the enlarged scan; ibo (han) was the first copy's reading.
- Qätlebhtnpshpo (1881) - read: as given; checked: image, two copies, decode; on a nearest-pixel enlargement the letters after e are b, h, t, n, one of each.
- qå (1881) - read: å; checked: image, two copies, decode; a ring or two dots cannot be told apart for certain; ä gives på (counted in context only).
- tlvmmf, lbmmf (1881), qjnqmbsf (1882), last letter - read: f; checked: image, two copies, decode; the crossbar is faint; long s is not used elsewhere in the notices.
- Omf (1882) - read: O; checked: image, two copies, decode; the descender of the g above runs into the space over the O; dots cannot be excluded. Ö gives Äle or Öle, no better.
- Xöi, Tlöou, unh, i, a, hmbd (both) - read: as printed; checked: image, two copies, decode; the letters are clear; they are slips, not misreadings.

## Remaining gaps

- Xöi, a, näoha, unh, i, Tlöou, hspoo (7 words, 23 April 1881) - blocker: needs-physical-access; slips of the print, each clear on the scan (qå is read only in context and counted here as read). Only the slip handed in at the newspaper office could show what was written, and none is known. A better scan would settle qå (å or ä) on the image; the library serves the page only at 2206 x 3150 px.
- tljdllbs, Omf, hmbd, gö’suf (4 words, 29 April 1882) - blocker: needs-physical-access; the same. For Omf a better scan would show whether there are dots over the O; neither value gives a known word.

## Escalation

- [x] siblings: the full text of all Swedish papers at tidningar.kb.se was searched for this cipher and its neighbours (260 queries, 27-28 Dec 2026); no third Karlshamn notice was found. The library's machine text is poor, so short notices may be missed. Karlshamn issues around the two dates were not read page by page.
- [n/a] clear-pages: could not be done at write-up (28 Dec 2026). The library's image service gives a placeholder for pp. 3 and 4 of 23 April 1881, its word search inside that issue answers 403, and its list of the paper's issues (526) has none from April or May of 1881 or 1882. Only the notices next to the two were seen (on the crops), so a reply or a clear copy in these or the neighbouring issues is not excluded.
- [n/a] known-keys: no key needed; the rule was found from the letters.
- [x] print: web searches in Swedish and English for the notices and for cipher notices in Karlshamn found nothing (see Prior art; local histories not seen). Only the one scan of each issue was seen; another copy of the issue would not differ in the setting, but a sharper scan would settle qå and Omf.
- [x] key-rebuild: complete; 24 of the 28 key letters occur in the words read. Cipher r, w and y never occur (the clear text has no q, v or x; v is written w), and cipher å only in *qå*; their values follow from the rule.
- [x] retry: each slip was looked at again on enlarged crops; none is our misreading.

## Prior art

Searches of 28 Dec 2026: this repository's code, issues and pull requests for Karlshamn, Hederspascha, Profeten Jona and
words of the cipher (no hit before this folder; Luca Di Santo's issue #3456 on coded notices in other papers does not
include these); web searches in Swedish and English for the notices and for cipher notices in Karlshamn (nothing). Not
exhaustive; local histories of Karlshamn were not seen.

## Sources and licence

`sources.tsv` lists the two pages, the image service and the SHA-256 of the scans used. Kungliga biblioteket shows both
pages openly at tidningar.kb.se without an account. The papers are from 1881 and 1882 and their text is out of copyright
by age. The library's page states no licence for the scans that we could find; its data.kb.se record of the 1881 issue
answered "403: Materialet du söker är upphovsrättsskyddat" (the material is protected by copyright) on 28 Dec 2026, and
requests for full-resolution regions returned a placeholder. No image is stored here; the links in `sources.tsv` open
the pages.

## Files

For each notice (`<date>` = 1881-04-23, 1882-04-29): `transcription_<date>.txt`, `decryption_<date>.txt` (the key's output,
not corrected), `reading_<date>.md`, `translation_<date>.md`. For both: `key.tsv`, `slips.tsv`, `sources.tsv`, `decode.py`,
`replay.py` with `replay.tsv` and `replay.json`, `validation.tsv`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents: finding, transcription, key, reading, translation and notes, 27 and 28 December 2026. The
first copy, the search and the first reading are by Claude Opus 5.5; the blind second copy and the recount by Claude Opus
5.5 agents that had not seen it. No person has compared the letters with the scans. The method of search and the cipher
family follow Luca Di Santo's Aftonbladet notice of 1873.
